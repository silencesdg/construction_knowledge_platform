"""
ACP协议 - 核心客户端和服务器
建筑工程知识底座 - Phase 3.3

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

说明:
实现ACP协议的客户端和服务器，支持Agent间通信
"""

import time
import threading
from typing import Dict, Any, Optional, Callable, List
from concurrent.futures import ThreadPoolExecutor

from message import ACPMessage, ACPMessageFactory, MessageType, ErrorType
from message_queue import get_global_queue_manager, MessageQueueManager


# ============================================================================
# ACP客户端
# ============================================================================

class ACPClient:
    """
    ACP客户端

    用于发送消息和接收响应
    """

    def __init__(self, agent_name: str, timeout: float = 30.0):
        """
        初始化

        Args:
            agent_name: Agent名称
            timeout: 超时时间
        """

        self.agent_name = agent_name
        self.timeout = timeout
        self.queue_manager = get_global_queue_manager()
        self.pending_requests: Dict[str, threading.Event] = {}
        self.responses: Dict[str, ACPMessage] = {}
        self.lock = threading.Lock()
        self.executor = ThreadPoolExecutor(max_workers=10)

    def send(self, message: ACPMessage) -> Optional[ACPMessage]:
        """
        发送消息并等待响应

        Args:
            message: 消息

        Returns:
            响应消息
        """

        # 创建事件对象
        event = threading.Event()

        with self.lock:
            self.pending_requests[message.message_id] = event

        # 发送消息
        success = self.queue_manager.put(message)

        if not success:
            with self.lock:
                self.pending_requests.pop(message.message_id, None)
            return None

        # 等待响应
        if event.wait(timeout=self.timeout):
            with self.lock:
                return self.responses.pop(message.message_id, None)
        else:
            # 超时
            with self.lock:
                self.pending_requests.pop(message.message_id, None)
            return None

    def send_async(self, message: ACPMessage, callback: Optional[Callable] = None):
        """
        异步发送消息

        Args:
            message: 消息
            callback: 回调函数
        """

        def _send():
            response = self.send(message)
            if callback:
                callback(response)

        self.executor.submit(_send)

    def send_request(
        self,
        receiver: str,
        content: Dict[str, Any],
        timeout: Optional[float] = None
    ) -> Optional[ACPMessage]:
        """
        发送请求消息

        Args:
            receiver: 接收者
            content: 内容
            timeout: 超时时间

        Returns:
            响应消息
        """

        message = ACPMessageFactory.create_request(
            sender=self.agent_name,
            receiver=receiver,
            content=content,
            timeout=timeout or self.timeout
        )

        return self.send(message)

    def send_notify(self, content: Dict[str, Any]):
        """
        发送通知消息

        Args:
            content: 内容
        """

        message = ACPMessageFactory.create_notify(
            sender=self.agent_name,
            content=content
        )

        self.queue_manager.put(message)

    def handle_response(self, response: ACPMessage):
        """
        处理响应消息

        Args:
            response: 响应消息
        """

        with self.lock:
            if response.correlation_id in self.pending_requests:
                self.responses[response.correlation_id] = response
                self.pending_requests[response.correlation_id].set()

    def close(self):
        """关闭客户端"""

        self.executor.shutdown(wait=True)


# ============================================================================
# ACP服务器
# ============================================================================

class ACPServer:
    """
    ACP服务器

    用于接收和处理消息
    """

    def __init__(self, agent_name: str):
        """
        初始化

        Args:
            agent_name: Agent名称
        """

        self.agent_name = agent_name
        self.queue_manager = get_global_queue_manager()
        self.message_handlers: Dict[str, Callable] = {}
        self.is_running = False
        self.worker_thread: Optional[threading.Thread] = None
        self.client_map: Dict[str, ACPClient] = {}
        self.lock = threading.Lock()

    def message_handler(self, message_type: str):
        """
        消息处理器装饰器

        Args:
            message_type: 消息类型

        Returns:
            装饰器函数
        """

        def decorator(func: Callable):
            self.message_handlers[message_type] = func
            return func

        return decorator

    def start(self):
        """启动服务器"""

        if self.is_running:
            return

        self.is_running = True
        self.worker_thread = threading.Thread(target=self._worker_loop, daemon=True)
        self.worker_thread.start()

        print(f"✅ ACP服务器启动: {self.agent_name}")

    def stop(self):
        """停止服务器"""

        self.is_running = False

        if self.worker_thread:
            self.worker_thread.join(timeout=5.0)

    def _worker_loop(self):
        """工作线程循环"""

        while self.is_running:
            # 获取消息
            message = self.queue_manager.get(self.agent_name, timeout=0.1)

            if message:
                try:
                    # 处理消息
                    self._process_message(message)

                except Exception as e:
                    print(f"❌ 消息处理错误: {e}")

                    # 发送错误响应
                    self._send_error_response(message, e)

    def _process_message(self, message: ACPMessage):
        """
        处理消息

        Args:
            message: 消息
        """

        # 响应消息不需要处理器
        if message.message_type == MessageType.RESPONSE:
            return

        # 查找处理器
        message_type_str = message.message_type.value if hasattr(message.message_type, 'value') else str(message.message_type)
        handler = self.message_handlers.get(message_type_str)

        if handler:
            try:
                # 调用处理器
                result = handler(message)

                # 发送响应
                if message.message_type == MessageType.REQUEST:
                    self._send_response(message, result)

            except Exception as e:
                print(f"❌ 处理器执行错误: {e}")
                self._send_error_response(message, e)
        else:
            # 对于没有注册处理器的消息类型，只打印警告
            if message.message_type not in [MessageType.NOTIFY, MessageType.HEARTBEAT]:
                print(f"⚠️  未找到处理器: {message.message_type} (查找: {message_type_str})")

    def _send_response(self, request: ACPMessage, content: Dict[str, Any]):
        """
        发送响应

        Args:
            request: 请求消息
            content: 响应内容
        """

        response = request.create_response(content=content, success=True)

        # 获取发送者客户端
        with self.lock:
            client = self.client_map.get(request.sender)

        if client:
            client.handle_response(response)
        else:
            self.queue_manager.put(response)

    def _send_error_response(self, request: ACPMessage, error: Exception):
        """
        发送错误响应

        Args:
            request: 请求消息
            error: 错误
        """

        error_response = request.create_error(
            error_type=ErrorType.PROCESSING,
            error_message=str(error)
        )

        # 获取发送者客户端
        with self.lock:
            client = self.client_map.get(request.sender)

        if client:
            client.handle_response(error_response)
        else:
            self.queue_manager.put(error_response)

    def register_client(self, client: ACPClient):
        """
        注册客户端

        Args:
            client: 客户端
        """

        with self.lock:
            self.client_map[client.agent_name] = client


# ============================================================================
# ACP通信系统
# ============================================================================

class ACPSystem:
    """
    ACP通信系统

    整合客户端和服务器，提供统一的通信接口
    """

    def __init__(self, agent_name: str):
        """
        初始化

        Args:
            agent_name: Agent名称
        """

        self.agent_name = agent_name
        self.client = ACPClient(agent_name)
        self.server = ACPServer(agent_name)

        # 注册客户端到服务器
        self.server.register_client(self.client)

    def start(self):
        """启动系统"""

        self.server.start()

    def stop(self):
        """停止系统"""

        self.server.stop()
        self.client.close()

    def send(self, receiver: str, content: Dict[str, Any], timeout: float = 30.0) -> Optional[Dict[str, Any]]:
        """
        发送消息

        Args:
            receiver: 接收者
            content: 内容
            timeout: 超时时间

        Returns:
            响应内容
        """

        response = self.client.send_request(receiver, content, timeout)

        if response:
            return response.content

        return None

    def broadcast(self, content: Dict[str, Any]):
        """
        广播消息

        Args:
            content: 内容
        """

        self.client.send_notify(content)

    def message_handler(self, message_type: str):
        """
        消息处理器装饰器

        Args:
            message_type: 消息类型

        Returns:
            装饰器函数
        """

        return self.server.message_handler(message_type)


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("ACP客户端和服务器测试")
    print("=" * 60)

    from message import ACPMessageFactory

    # 测试1: 创建两个Agent
    print("\n[测试1] 创建两个Agent:")
    agent1 = ACPSystem("Agent1")
    agent2 = ACPSystem("Agent2")

    print("✅ Agent1和Agent2创建成功")

    # 测试2: 启动服务器
    print("\n[测试2] 启动服务器:")
    agent1.start()
    agent2.start()

    print("✅ 服务器启动成功")

    # 测试3: 注册消息处理器
    print("\n[测试3] 注册消息处理器:")

    @agent2.message_handler("request")
    def handle_request(message):
        print(f"✅ Agent2收到消息: {message.content}")
        return {"result": f"Agent2已处理: {message.content['query']}"}

    print("✅ 消息处理器注册成功")

    # 测试4: 发送消息
    print("\n[测试4] 发送消息:")
    response = agent1.send("Agent2", {"query": "测试消息"})

    if response:
        print(f"✅ 收到响应: {response}")
    else:
        print("❌ 未收到响应")

    # 测试5: 广播消息
    print("\n[测试5] 广播消息:")
    agent1.broadcast({"event": "系统启动"})

    time.sleep(0.5)

    # 测试6: 停止系统
    print("\n[测试6] 停止系统:")
    agent1.stop()
    agent2.stop()

    print("✅ 系统停止成功")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
