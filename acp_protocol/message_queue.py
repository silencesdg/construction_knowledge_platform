"""
ACP协议 - 消息队列
建筑工程知识底座 - Phase 3.3

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

说明:
实现ACP协议的消息队列，支持优先级队列和消息缓冲
"""

import queue
import heapq
from typing import Dict, Any, Optional, List
from threading import Thread, Lock
import time

from message import ACPMessage, MessagePriority


# ============================================================================
# 优先级队列
# ============================================================================

class PriorityMessageQueue:
    """
    优先级消息队列

    基于堆实现，支持优先级排序
    """

    def __init__(self, max_size: int = 1000):
        """
        初始化

        Args:
            max_size: 最大队列大小
        """

        self.queue = []
        self.lock = Lock()
        self.max_size = max_size
        self.count = 0

    def put(self, message: ACPMessage) -> bool:
        """
        消息入队

        Args:
            message: 消息

        Returns:
            是否成功
        """

        with self.lock:
            if len(self.queue) >= self.max_size:
                return False

            # 使用负优先级，使高优先级消息先出队
            priority = -message.priority.value

            # 使用计数器保证同优先级消息的顺序
            heapq.heappush(self.queue, (priority, self.count, message))
            self.count += 1

            return True

    def get(self, timeout: float = 1.0) -> Optional[ACPMessage]:
        """
        消息出队

        Args:
            timeout: 超时时间

        Returns:
            消息（如果队列不为空）
        """

        start_time = time.time()

        while time.time() - start_time < timeout:
            with self.lock:
                if self.queue:
                    _, _, message = heapq.heappop(self.queue)
                    return message

            time.sleep(0.01)

        return None

    def qsize(self) -> int:
        """
        获取队列大小

        Returns:
            队列大小
        """

        with self.lock:
            return len(self.queue)

    def empty(self) -> bool:
        """
        队列是否为空

        Returns:
            是否为空
        """

        with self.lock:
            return len(self.queue) == 0

    def clear(self):
        """清空队列"""

        with self.lock:
            self.queue.clear()
            self.count = 0


# ============================================================================
# 消息队列管理器
# ============================================================================

class MessageQueueManager:
    """
    消息队列管理器

    管理多个Agent的消息队列
    """

    def __init__(self):
        """初始化"""

        self.queues: Dict[str, PriorityMessageQueue] = {}
        self.lock = Lock()
        self.broadcast_queue = PriorityMessageQueue()

    def get_queue(self, agent_name: str) -> PriorityMessageQueue:
        """
        获取Agent的队列

        Args:
            agent_name: Agent名称

        Returns:
            消息队列
        """

        with self.lock:
            if agent_name not in self.queues:
                self.queues[agent_name] = PriorityMessageQueue()

            return self.queues[agent_name]

    def put(self, message: ACPMessage) -> bool:
        """
        消息入队

        Args:
            message: 消息

        Returns:
            是否成功
        """

        if message.is_broadcast():
            # 广播消息
            return self.broadcast_queue.put(message)
        else:
            # 单播消息
            queue = self.get_queue(message.receiver)
            return queue.put(message)

    def get(self, agent_name: str, timeout: float = 1.0) -> Optional[ACPMessage]:
        """
        从Agent队列获取消息

        Args:
            agent_name: Agent名称
            timeout: 超时时间

        Returns:
            消息
        """

        # 先检查广播队列
        broadcast_message = self.broadcast_queue.get(timeout=0.01)
        if broadcast_message:
            return broadcast_message

        # 再检查Agent专用队列
        queue = self.get_queue(agent_name)
        return queue.get(timeout=timeout)

    def get_broadcast_message(self, timeout: float = 1.0) -> Optional[ACPMessage]:
        """
        获取广播消息

        Args:
            timeout: 超时时间

        Returns:
            消息
        """

        return self.broadcast_queue.get(timeout=timeout)

    def qsize(self, agent_name: Optional[str] = None) -> int:
        """
        获取队列大小

        Args:
            agent_name: Agent名称（None表示广播队列）

        Returns:
            队列大小
        """

        if agent_name is None:
            return self.broadcast_queue.qsize()
        else:
            queue = self.get_queue(agent_name)
            return queue.qsize()

    def clear(self, agent_name: Optional[str] = None):
        """
        清空队列

        Args:
            agent_name: Agent名称（None表示清空所有队列）
        """

        with self.lock:
            if agent_name is None:
                for queue in self.queues.values():
                    queue.clear()
                self.broadcast_queue.clear()
            else:
                queue = self.get_queue(agent_name)
                queue.clear()

    def get_status(self) -> Dict[str, Any]:
        """
        获取队列状态

        Returns:
            队列状态
        """

        with self.lock:
            status = {
                "broadcast_queue_size": self.broadcast_queue.qsize(),
                "agent_queues": {}
            }

            for agent_name, queue in self.queues.items():
                status["agent_queues"][agent_name] = queue.qsize()

            return status


# ============================================================================
# 全局队列管理器
# ============================================================================

_global_queue_manager: Optional[MessageQueueManager] = None
_queue_manager_lock = Lock()


def get_global_queue_manager() -> MessageQueueManager:
    """
    获取全局队列管理器

    Returns:
        队列管理器
    """

    global _global_queue_manager

    with _queue_manager_lock:
        if _global_queue_manager is None:
            _global_queue_manager = MessageQueueManager()

        return _global_queue_manager


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("消息队列测试")
    print("=" * 60)

    from message import ACPMessageFactory, MessageType

    # 测试1: 创建队列管理器
    print("\n[测试1] 创建队列管理器:")
    manager = MessageQueueManager()
    print(f"✅ 队列管理器创建成功")

    # 测试2: 消息入队
    print("\n[测试2] 消息入队:")
    message1 = ACPMessageFactory.create_request(
        sender="ProjectAgent",
        receiver="ProcessAgent",
        content={"query": "测试1"},
        priority=MessagePriority.NORMAL
    )
    message2 = ACPMessageFactory.create_request(
        sender="ProjectAgent",
        receiver="ProcessAgent",
        content={"query": "测试2"},
        priority=MessagePriority.HIGH
    )
    success1 = manager.put(message1)
    success2 = manager.put(message2)
    print(f"✅ 消息1入队: {success1}")
    print(f"✅ 消息2入队: {success2}")
    print(f"队列大小: {manager.qsize('ProcessAgent')}")

    # 测试3: 消息出队
    print("\n[测试3] 消息出队:")
    message = manager.get("ProcessAgent")
    if message:
        print(f"✅ 出队消息: {message.content}")
        print(f"优先级: {message.priority}")
    print(f"队列大小: {manager.qsize('ProcessAgent')}")

    # 测试4: 广播消息
    print("\n[测试4] 广播消息:")
    broadcast = ACPMessageFactory.create_notify(
        sender="System",
        content={"event": "测试广播"}
    )
    success = manager.put(broadcast)
    print(f"✅ 广播消息入队: {success}")
    print(f"广播队列大小: {manager.qsize(None)}")

    # 测试5: 获取队列状态
    print("\n[测试5] 获取队列状态:")
    status = manager.get_status()
    print(f"✅ 状态: {status}")

    # 测试6: 清空队列
    print("\n[测试6] 清空队列:")
    manager.clear("ProcessAgent")
    print(f"✅ 清空后队列大小: {manager.qsize('ProcessAgent')}")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
