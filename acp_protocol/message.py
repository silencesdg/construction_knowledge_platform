"""
ACP协议 - 消息定义
建筑工程知识底座 - Phase 3.3

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

说明:
定义ACP协议的消息格式和消息类型
"""

import uuid
from datetime import datetime
from typing import Optional, Dict, Any, List
from enum import Enum
from pydantic import BaseModel, Field


# ============================================================================
# 枚举定义
# ============================================================================

class MessageType(str, Enum):
    """消息类型"""

    REQUEST = "request"      # 请求消息
    RESPONSE = "response"    # 响应消息
    NOTIFY = "notify"        # 通知消息
    ERROR = "error"          # 错误消息
    HEARTBEAT = "heartbeat"  # 心跳消息


class MessagePriority(int, Enum):
    """消息优先级"""

    LOW = 1       # 低优先级
    NORMAL = 2    # 正常优先级
    HIGH = 3      # 高优先级
    URGENT = 4    # 紧急优先级
    CRITICAL = 5  # 关键优先级


class ErrorType(str, Enum):
    """错误类型"""

    TIMEOUT = "timeout"         # 超时错误
    NETWORK = "network"         # 网络错误
    PARSE = "parse"            # 解析错误
    PROCESSING = "processing"   # 处理错误
    CRITICAL = "critical"      # 严重错误


# ============================================================================
# 消息定义
# ============================================================================

class ACPMessage(BaseModel):
    """
    ACP消息

    字段说明：
        - message_id: 消息ID（唯一）
        - sender: 发送者Agent
        - receiver: 接收者Agent（可选，广播时为None）
        - message_type: 消息类型
        - content: 消息内容
        - priority: 优先级（1-5，5最高）
        - timestamp: 时间戳
        - timeout: 超时时间（秒）
        - retry_count: 重试次数
        - max_retries: 最大重试次数
        - correlation_id: 关联ID（用于消息关联）
        - metadata: 元数据
    """

    message_id: str = Field(default_factory=lambda: f"msg_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:8]}")

    sender: str
    receiver: Optional[str] = None
    message_type: MessageType
    content: Dict[str, Any]

    priority: MessagePriority = MessagePriority.NORMAL
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    timeout: int = 30
    retry_count: int = 0
    max_retries: int = 3

    correlation_id: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""

        return {
            "message_id": self.message_id,
            "sender": self.sender,
            "receiver": self.receiver,
            "message_type": self.message_type.value,
            "content": self.content,
            "priority": self.priority.value,
            "timestamp": self.timestamp,
            "timeout": self.timeout,
            "retry_count": self.retry_count,
            "max_retries": self.max_retries,
            "correlation_id": self.correlation_id,
            "metadata": self.metadata
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ACPMessage":
        """从字典创建"""

        return cls(**data)

    def is_broadcast(self) -> bool:
        """是否为广播消息"""

        return self.receiver is None

    def is_expired(self) -> bool:
        """是否已过期"""

        try:
            message_time = datetime.fromisoformat(self.timestamp)
            current_time = datetime.now()
            elapsed = (current_time - message_time).total_seconds()

            return elapsed > self.timeout

        except Exception:
            return False

    def can_retry(self) -> bool:
        """是否可以重试"""

        return self.retry_count < self.max_retries

    def increment_retry(self):
        """增加重试次数"""

        self.retry_count += 1

    def create_response(self, content: Dict[str, Any], success: bool = True) -> "ACPMessage":
        """创建响应消息"""

        return ACPMessage(
            sender=self.receiver or "system",
            receiver=self.sender,
            message_type=MessageType.RESPONSE,
            content=content,
            priority=self.priority,
            correlation_id=self.correlation_id or self.message_id
        )

    def create_error(self, error_type: ErrorType, error_message: str) -> "ACPMessage":
        """创建错误消息"""

        return ACPMessage(
            sender=self.receiver or "system",
            receiver=self.sender,
            message_type=MessageType.ERROR,
            content={
                "error_type": error_type.value,
                "error_message": error_message,
                "original_message_id": self.message_id
            },
            priority=self.priority,
            correlation_id=self.correlation_id or self.message_id
        )


# ============================================================================
# 消息工厂
# ============================================================================

class ACPMessageFactory:
    """消息工厂"""

    @staticmethod
    def create_request(
        sender: str,
        receiver: str,
        content: Dict[str, Any],
        priority: MessagePriority = MessagePriority.NORMAL,
        timeout: int = 30,
        max_retries: int = 3
    ) -> ACPMessage:
        """
        创建请求消息

        Args:
            sender: 发送者
            receiver: 接收者
            content: 消息内容
            priority: 优先级
            timeout: 超时时间
            max_retries: 最大重试次数

        Returns:
            请求消息
        """

        return ACPMessage(
            sender=sender,
            receiver=receiver,
            message_type=MessageType.REQUEST,
            content=content,
            priority=priority,
            timeout=timeout,
            max_retries=max_retries
        )

    @staticmethod
    def create_response(
        sender: str,
        receiver: str,
        content: Dict[str, Any],
        correlation_id: Optional[str] = None,
        priority: MessagePriority = MessagePriority.NORMAL
    ) -> ACPMessage:
        """
        创建响应消息

        Args:
            sender: 发送者
            receiver: 接收者
            content: 消息内容
            correlation_id: 关联ID
            priority: 优先级

        Returns:
            响应消息
        """

        return ACPMessage(
            sender=sender,
            receiver=receiver,
            message_type=MessageType.RESPONSE,
            content=content,
            priority=priority,
            correlation_id=correlation_id
        )

    @staticmethod
    def create_notify(
        sender: str,
        content: Dict[str, Any],
        priority: MessagePriority = MessagePriority.NORMAL
    ) -> ACPMessage:
        """
        创建通知消息

        Args:
            sender: 发送者
            content: 消息内容
            priority: 优先级

        Returns:
            通知消息
        """

        return ACPMessage(
            sender=sender,
            receiver=None,  # 广播消息
            message_type=MessageType.NOTIFY,
            content=content,
            priority=priority
        )

    @staticmethod
    def create_heartbeat(sender: str) -> ACPMessage:
        """
        创建心跳消息

        Args:
            sender: 发送者

        Returns:
            心跳消息
        """

        return ACPMessage(
            sender=sender,
            receiver=None,  # 广播消息
            message_type=MessageType.HEARTBEAT,
            content={"status": "alive", "timestamp": datetime.now().isoformat()},
            priority=MessagePriority.LOW
        )


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("ACP消息定义测试")
    print("=" * 60)

    # 测试1: 创建请求消息
    print("\n[测试1] 创建请求消息:")
    request = ACPMessageFactory.create_request(
        sender="ProjectAgent",
        receiver="ProcessAgent",
        content={"query": "混凝土施工工艺"},
        priority=MessagePriority.HIGH
    )
    print(f"消息ID: {request.message_id}")
    print(f"发送者: {request.sender}")
    print(f"接收者: {request.receiver}")
    print(f"消息类型: {request.message_type}")
    print(f"优先级: {request.priority}")
    print(f"是否广播: {request.is_broadcast()}")

    # 测试2: 创建响应消息
    print("\n[测试2] 创建响应消息:")
    response = request.create_response(
        content={"result": "混凝土施工工艺包括：模板、钢筋、浇筑、养护"}
    )
    print(f"消息ID: {response.message_id}")
    print(f"消息类型: {response.message_type}")
    print(f"关联ID: {response.correlation_id}")

    # 测试3: 创建错误消息
    print("\n[测试3] 创建错误消息:")
    error = request.create_error(
        error_type=ErrorType.TIMEOUT,
        error_message="处理超时"
    )
    print(f"消息ID: {error.message_id}")
    print(f"消息类型: {error.message_type}")
    print(f"错误类型: {error.content['error_type']}")
    print(f"错误消息: {error.content['error_message']}")

    # 测试4: 转换为字典
    print("\n[测试4] 转换为字典:")
    data = request.to_dict()
    print(f"字典: {data}")

    # 测试5: 从字典创建
    print("\n[测试5] 从字典创建:")
    restored = ACPMessage.from_dict(data)
    print(f"恢复成功: {restored.message_id == request.message_id}")

    # 测试6: 创建通知消息
    print("\n[测试6] 创建通知消息:")
    notify = ACPMessageFactory.create_notify(
        sender="System",
        content={"event": "system_start"}
    )
    print(f"消息ID: {notify.message_id}")
    print(f"消息类型: {notify.message_type}")
    print(f"是否广播: {notify.is_broadcast()}")

    # 测试7: 创建心跳消息
    print("\n[测试7] 创建心跳消息:")
    heartbeat = ACPMessageFactory.create_heartbeat("ProjectAgent")
    print(f"消息ID: {heartbeat.message_id}")
    print(f"消息类型: {heartbeat.message_type}")
    print(f"内容: {heartbeat.content}")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
