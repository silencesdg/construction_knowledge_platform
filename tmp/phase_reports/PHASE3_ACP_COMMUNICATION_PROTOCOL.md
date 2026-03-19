# Phase 3 - ACP通信协议设计

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [ACP协议概述](#ACP协议概述)
2. [消息格式](#消息格式)
3. [通信模式](#通信模式)
4. [协议安全](#协议安全)
5. [协议实现](#协议实现)
6. [协议测试](#协议测试)

---

## ACP协议概述

### ACP定义

ACP (Agent Communication Protocol) 是建筑工程知识底座多Agent协作系统的通信协议。

### 设计目标

| 目标 | 说明 |
|------|------|
| 标准化 | 统一的消息格式和通信规范 |
| 可扩展 | 支持自定义消息类型和扩展字段 |
| 可靠性 | 确保消息可靠传输和顺序保证 |
| 安全性 | 支持消息加密和身份认证 |
| 高性能 | 低延迟、高吞吐量的消息传输 |

### 协议版本

| 版本 | 日期 | 说明 |
|------|------|------|
| v1.0 | 2026-03-15 | 初始版本，基础消息格式 |

---

## 消息格式

### 1. 消息头部

```python
from typing import TypedDict, Optional
from datetime import datetime
from enum import Enum

class MessageType(str, Enum):
    """消息类型枚举"""
    REQUEST = "request"
    RESPONSE = "response"
    NOTIFICATION = "notification"
    ERROR = "error"

class Priority(str, Enum):
    """优先级枚举"""
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"

class MessageHeader(TypedDict):
    """消息头部"""
    message_id: str  # 消息唯一ID
    message_type: MessageType  # 消息类型
    version: str  # 协议版本
    timestamp: str  # 时间戳（ISO 8601）
    sender_id: str  # 发送者ID
    receiver_id: str  # 接收者ID
    correlation_id: Optional[str]  # 关联ID（用于请求-响应匹配）
    reply_to: Optional[str]  # 回复目标ID
    priority: Priority  # 优先级
    ttl: Optional[int]  # 生存时间（秒）
    content_type: str  # 内容类型
    content_encoding: str  # 内容编码
    headers: dict  # 扩展头部
```

### 2. 消息体

```python
class MessageBody(TypedDict):
    """消息体"""
    action: str  # 动作
    data: dict  # 数据
    metadata: dict  # 元数据
```

### 3. 完整消息

```python
class ACPMessage(TypedDict):
    """ACP消息"""
    header: MessageHeader  # 消息头部
    body: MessageBody  # 消息体
    signature: Optional[str]  # 消息签名（用于验证）
```

### 4. 消息示例

#### 请求消息

```json
{
  "header": {
    "message_id": "msg_20260315_001",
    "message_type": "request",
    "version": "1.0",
    "timestamp": "2026-03-15T08:30:00Z",
    "sender_id": "ProjectAgent",
    "receiver_id": "ProcessAgent",
    "correlation_id": "corr_20260315_001",
    "reply_to": null,
    "priority": "normal",
    "ttl": 60,
    "content_type": "application/json",
    "content_encoding": "utf-8",
    "headers": {
      "project_id": "proj_001",
      "request_id": "req_001"
    }
  },
  "body": {
    "action": "create_process_plan",
    "data": {
      "project_id": "proj_001",
      "phase": "construction",
      "requirements": {
        "start_date": "2026-04-01",
        "end_date": "2026-06-30",
        "budget": 1000000
      }
    },
    "metadata": {
      "source": "user_request",
      "context": "initial_planning"
    }
  },
  "signature": null
}
```

#### 响应消息

```json
{
  "header": {
    "message_id": "msg_20260315_002",
    "message_type": "response",
    "version": "1.0",
    "timestamp": "2026-03-15T08:30:05Z",
    "sender_id": "ProcessAgent",
    "receiver_id": "ProjectAgent",
    "correlation_id": "corr_20260315_001",
    "reply_to": "msg_20260315_001",
    "priority": "normal",
    "ttl": null,
    "content_type": "application/json",
    "content_encoding": "utf-8",
    "headers": {
      "project_id": "proj_001",
      "status": "success"
    }
  },
  "body": {
    "action": "create_process_plan_response",
    "data": {
      "process_plan": {
        "plan_id": "plan_001",
        "phases": [
          {
            "name": "基础施工",
            "duration": 30,
            "tasks": ["地基开挖", "基础浇筑"]
          }
        ]
      },
      "status": "completed",
      "message": "施工流程计划已生成"
    },
    "metadata": {
      "execution_time": 5.0,
      "agent_version": "1.0"
    }
  },
  "signature": null
}
```

#### 错误消息

```json
{
  "header": {
    "message_id": "msg_20260315_003",
    "message_type": "error",
    "version": "1.0",
    "timestamp": "2026-03-15T08:30:10Z",
    "sender_id": "ProcessAgent",
    "receiver_id": "ProjectAgent",
    "correlation_id": "corr_20260315_001",
    "reply_to": "msg_20260315_001",
    "priority": "high",
    "ttl": null,
    "content_type": "application/json",
    "content_encoding": "utf-8",
    "headers": {
      "error_code": "PROC_001",
      "error_category": "validation"
    }
  },
  "body": {
    "action": "error",
    "data": {
      "error_code": "PROC_001",
      "error_message": "项目日期无效",
      "error_details": {
        "field": "start_date",
        "value": "2026-04-31",
        "reason": "4月只有30天"
      },
      "suggestions": [
        "修改开始日期为2026-04-01或更晚",
        "修改开始日期为2026-05-01"
      ]
    },
    "metadata": {
      "trace_id": "trace_001",
      "agent_version": "1.0"
    }
  },
  "signature": null
}
```

---

## 通信模式

### 1. 请求-响应模式

```python
import asyncio
from typing import Optional, Callable

class ACPClient:
    """ACP客户端"""

    def __init__(self):
        self.pending_requests: dict = {}  # 待处理的请求
        self.message_handlers: dict = {}  # 消息处理器

    async def send_request(
        self,
        receiver_id: str,
        action: str,
        data: dict,
        timeout: float = 30.0
    ) -> dict:
        """
        发送请求并等待响应

        Args:
            receiver_id: 接收者ID
            action: 动作
            data: 数据
            timeout: 超时时间（秒）

        Returns:
            响应数据
        """
        # 创建消息
        message = self._create_message(
            message_type=MessageType.REQUEST,
            receiver_id=receiver_id,
            action=action,
            data=data
        )

        # 存储待处理请求
        correlation_id = message["header"]["correlation_id"]
        self.pending_requests[correlation_id] = {
            "message": message,
            "future": asyncio.Future()
        }

        # 发送消息
        await self._send_message(message)

        # 等待响应
        try:
            response = await asyncio.wait_for(
                self.pending_requests[correlation_id]["future"],
                timeout=timeout
            )
            return response
        except asyncio.TimeoutError:
            del self.pending_requests[correlation_id]
            raise TimeoutError(f"请求超时: {correlation_id}")

    async def handle_response(self, message: ACPMessage):
        """
        处理响应消息

        Args:
            message: 响应消息
        """
        correlation_id = message["header"]["correlation_id"]

        # 查找对应的请求
        if correlation_id in self.pending_requests:
            future = self.pending_requests[correlation_id]["future"]

            # 设置响应
            if not future.done():
                if message["header"]["message_type"] == MessageType.ERROR:
                    future.set_exception(
                        Exception(message["body"]["data"]["error_message"])
                    )
                else:
                    future.set_result(message["body"]["data"])

            # 清理
            del self.pending_requests[correlation_id]
```

### 2. 发布-订阅模式

```python
class ACPBroker:
    """ACP代理服务器"""

    def __init__(self):
        self.subscribers: dict = {}  # 订阅者列表
        self.topics: dict = {}  # 主题列表

    def subscribe(self, agent_id: str, topic: str):
        """
        订阅主题

        Args:
            agent_id: Agent ID
            topic: 主题名称
        """
        if topic not in self.subscribers:
            self.subscribers[topic] = []

        if agent_id not in self.subscribers[topic]:
            self.subscribers[topic].append(agent_id)

    def unsubscribe(self, agent_id: str, topic: str):
        """
        取消订阅主题

        Args:
            agent_id: Agent ID
            topic: 主题名称
        """
        if topic in self.subscribers and agent_id in self.subscribers[topic]:
            self.subscribers[topic].remove(agent_id)

    async def publish(
        self,
        sender_id: str,
        topic: str,
        action: str,
        data: dict
    ):
        """
        发布消息到主题

        Args:
            sender_id: 发送者ID
            topic: 主题名称
            action: 动作
            data: 数据
        """
        # 获取订阅者
        subscribers = self.subscribers.get(topic, [])

        # 创建消息
        message = self._create_message(
            message_type=MessageType.NOTIFICATION,
            sender_id=sender_id,
            action=action,
            data=data
        )

        # 发送给所有订阅者
        for subscriber_id in subscribers:
            message["header"]["receiver_id"] = subscriber_id
            await self._send_message(message)
```

### 3. 广播模式

```python
async def broadcast(
    self,
    sender_id: str,
    action: str,
    data: dict,
    exclude: Optional[list] = None
):
    """
    广播消息给所有Agent

    Args:
        sender_id: 发送者ID
        action: 动作
        data: 数据
        exclude: 排除的Agent列表
    """
    exclude = exclude or []

    # 获取所有Agent
    all_agents = self._get_all_agents()

    # 发送给所有Agent（除了发送者和排除的Agent）
    for agent_id in all_agents:
        if agent_id != sender_id and agent_id not in exclude:
            message = self._create_message(
                message_type=MessageType.NOTIFICATION,
                sender_id=sender_id,
                receiver_id=agent_id,
                action=action,
                data=data
            )

            await self._send_message(message)
```

---

## 协议安全

### 1. 消息加密

```python
import json
from cryptography.fernet import Fernet

class ACPSecurity:
    """ACP安全模块"""

    def __init__(self, encryption_key: bytes):
        self.cipher = Fernet(encryption_key)

    def encrypt_message(self, message: ACPMessage) -> ACPMessage:
        """
        加密消息

        Args:
            message: 原始消息

        Returns:
            加密后的消息
        """
        # 加密消息体
        body_json = json.dumps(message["body"])
        encrypted_body = self.cipher.encrypt(body_json.encode())

        # 更新消息
        message["body"] = {
            "encrypted_data": encrypted_body.decode(),
            "encryption_method": "Fernet",
            "content_type": "application/encrypted"
        }

        return message

    def decrypt_message(self, message: ACPMessage) -> ACPMessage:
        """
        解密消息

        Args:
            message: 加密的消息

        Returns:
            解密后的消息
        """
        # 解密消息体
        encrypted_body = message["body"]["encrypted_data"]
        decrypted_body = self.cipher.decrypt(encrypted_body.encode())
        message["body"] = json.loads(decrypted_body.decode())

        return message
```

### 2. 消息签名

```python
import hashlib
import hmac
import base64

class ACPSecurity:
    """ACP安全模块"""

    def sign_message(self, message: ACPMessage, secret_key: str) -> str:
        """
        签名消息

        Args:
            message: 消息
            secret_key: 密钥

        Returns:
            签名
        """
        # 准备签名数据
        data_to_sign = {
            "message_id": message["header"]["message_id"],
            "message_type": message["header"]["message_type"],
            "timestamp": message["header"]["timestamp"],
            "sender_id": message["header"]["sender_id"],
            "action": message["body"]["action"],
            "data": message["body"]["data"]
        }

        data_json = json.dumps(data_to_sign, sort_keys=True)

        # 生成签名
        signature = hmac.new(
            secret_key.encode(),
            data_json.encode(),
            hashlib.sha256
        ).digest()

        # Base64编码
        signature_base64 = base64.b64encode(signature).decode()

        return signature_base64

    def verify_message(
        self,
        message: ACPMessage,
        signature: str,
        secret_key: str
    ) -> bool:
        """
        验证消息签名

        Args:
            message: 消息
            signature: 签名
            secret_key: 密钥

        Returns:
            是否验证通过
        """
        # 重新生成签名
        expected_signature = self.sign_message(message, secret_key)

        # 比较签名
        return hmac.compare_digest(signature, expected_signature)
```

### 3. 身份认证

```python
class ACPAuthentication:
    """ACP认证模块"""

    def __init__(self):
        self.agent_credentials: dict = {
            "ProjectAgent": {"token": "token_proj", "secret": "secret_proj"},
            "ProcessAgent": {"token": "token_proc", "secret": "secret_proc"},
            # ... 其他Agent
        }

    def authenticate(self, agent_id: str, token: str) -> bool:
        """
        认证Agent

        Args:
            agent_id: Agent ID
            token: 令牌

        Returns:
            是否认证通过
        """
        credentials = self.agent_credentials.get(agent_id)

        if not credentials:
            return False

        return credentials["token"] == token

    def generate_token(self, agent_id: str) -> str:
        """
        生成令牌

        Args:
            agent_id: Agent ID

        Returns:
            令牌
        """
        credentials = self.agent_credentials.get(agent_id)

        if not credentials:
            raise ValueError(f"Agent not found: {agent_id}")

        # 生成临时令牌
        token_data = {
            "agent_id": agent_id,
            "timestamp": datetime.now().isoformat(),
            "expire": (datetime.now() + timedelta(hours=24)).isoformat()
        }

        token_json = json.dumps(token_data)
        token_base64 = base64.b64encode(token_json.encode()).decode()

        return f"Bearer {token_base64}"
```

---

## 协议实现

### 1. ACP协议服务器

```python
import asyncio
from typing import Callable

class ACPProtocolServer:
    """ACP协议服务器"""

    def __init__(self, host: str = "0.0.0.0", port: int = 9000):
        self.host = host
        self.port = port
        self.server: Optional[asyncio.Server] = None
        self.clients: dict = {}
        self.security = ACPSecurity()
        self.authentication = ACPAuthentication()

        self.message_handlers: dict = {
            "request": self._handle_request,
            "response": self._handle_response,
            "notification": self._handle_notification,
            "error": self._handle_error
        }

    async def start(self):
        """启动服务器"""
        self.server = await asyncio.start_server(
            self._handle_connection,
            self.host,
            self.port
        )

        print(f"ACP服务器启动: {self.host}:{self.port}")

        await self.server.serve_forever()

    async def _handle_connection(
        self,
        reader: asyncio.StreamReader,
        writer: asyncio.StreamWriter
    ):
        """处理连接"""
        client_id = f"{writer.get_extra_info('peername')}"

        try:
            while True:
                # 接收消息
                data = await reader.read(4096)
                if not data:
                    break

                # 解析消息
                message = json.loads(data.decode())

                # 处理消息
                await self._handle_message(client_id, message, writer)

        except Exception as e:
            print(f"连接错误: {e}")

        finally:
            writer.close()
            await writer.wait_closed()

    async def _handle_message(
        self,
        client_id: str,
        message: ACPMessage,
        writer: asyncio.StreamWriter
    ):
        """处理消息"""
        # 验证签名
        if message.get("signature"):
            if not self.security.verify_message(
                message,
                message["signature"],
                self.authentication.agent_credentials.get(
                    message["header"]["sender_id"], {}
                ).get("secret")
            ):
                # 发送错误响应
                error_message = self._create_error_message(
                    message,
                    "AUTH_001",
                    "签名验证失败"
                )
                writer.write(json.dumps(error_message).encode())
                return

        # 根据消息类型处理
        message_type = message["header"]["message_type"]
        handler = self.message_handlers.get(message_type)

        if handler:
            await handler(client_id, message, writer)
```

### 2. ACP协议客户端

```python
class ACPProtocolClient:
    """ACP协议客户端"""

    def __init__(
        self,
        agent_id: str,
        server_host: str = "localhost",
        server_port: int = 9000
    ):
        self.agent_id = agent_id
        self.server_host = server_host
        self.server_port = server_port
        self.reader: Optional[asyncio.StreamReader] = None
        self.writer: Optional[asyncio.StreamWriter] = None
        self.security = ACPSecurity()
        self.authentication = ACPAuthentication()

        self.pending_requests: dict = {}

    async def connect(self):
        """连接到服务器"""
        self.reader, self.writer = await asyncio.open_connection(
            self.server_host,
            self.server_port
        )

        # 认证
        token = self.authentication.generate_token(self.agent_id)
        await self._authenticate(token)

        # 启动消息接收循环
        asyncio.create_task(self._receive_loop())

    async def send_request(
        self,
        receiver_id: str,
        action: str,
        data: dict,
        timeout: float = 30.0
    ) -> dict:
        """发送请求"""
        # 创建消息
        message = self._create_message(
            message_type=MessageType.REQUEST,
            receiver_id=receiver_id,
            action=action,
            data=data
        )

        # 存储待处理请求
        correlation_id = message["header"]["correlation_id"]
        self.pending_requests[correlation_id] = asyncio.Future()

        # 发送消息
        await self._send_message(message)

        # 等待响应
        try:
            response = await asyncio.wait_for(
                self.pending_requests[correlation_id],
                timeout=timeout
            )
            return response
        except asyncio.TimeoutError:
            del self.pending_requests[correlation_id]
            raise TimeoutError(f"请求超时: {correlation_id}")

    async def _receive_loop(self):
        """接收消息循环"""
        while True:
            try:
                data = await self.reader.read(4096)
                if not data:
                    break

                message = json.loads(data.decode())
                await self._handle_message(message)

            except Exception as e:
                print(f"接收消息错误: {e}")
                break
```

---

## 协议测试

### 1. 单元测试

```python
import pytest

def test_message_creation():
    """测试消息创建"""
    message = create_message(
        sender_id="ProjectAgent",
        receiver_id="ProcessAgent",
        action="test_action",
        data={"test": "data"}
    )

    assert message["header"]["message_type"] == MessageType.REQUEST
    assert message["header"]["sender_id"] == "ProjectAgent"
    assert message["header"]["receiver_id"] == "ProcessAgent"
    assert message["body"]["action"] == "test_action"

def test_message_signing():
    """测试消息签名"""
    message = create_message(
        sender_id="ProjectAgent",
        receiver_id="ProcessAgent",
        action="test_action",
        data={"test": "data"}
    )

    security = ACPSecurity()
    signature = security.sign_message(message, "test_secret")

    assert signature is not None
    assert len(signature) > 0

    # 验证签名
    is_valid = security.verify_message(message, signature, "test_secret")
    assert is_valid is True

def test_message_encryption():
    """测试消息加密"""
    message = create_message(
        sender_id="ProjectAgent",
        receiver_id="ProcessAgent",
        action="test_action",
        data={"test": "data"}
    )

    security = ACPSecurity(b"test_encryption_key_32_bytes")
    encrypted_message = security.encrypt_message(message)

    assert "encrypted_data" in encrypted_message["body"]

    # 解密消息
    decrypted_message = security.decrypt_message(encrypted_message)
    assert decrypted_message["body"]["action"] == "test_action"
```

### 2. 集成测试

```python
@pytest.mark.asyncio
async def test_request_response_flow():
    """测试请求-响应流程"""
    # 创建客户端
    client1 = ACPProtocolClient("ProjectAgent")
    client2 = ACPProtocolClient("ProcessAgent")

    # 连接到服务器
    await client1.connect()
    await client2.connect()

    # 发送请求
    response = await client1.send_request(
        receiver_id="ProcessAgent",
        action="test_action",
        data={"test": "data"}
    )

    assert response is not None
    assert response["status"] == "success"
```

---

## 附录

### A. 协议配置文件

`config/protocol/acp_protocol.yaml`:
```yaml
protocol:
  name: ACP
  version: "1.0"
  description: Agent Communication Protocol

server:
  host: "0.0.0.0"
  port: 9000
  max_connections: 100

security:
  encryption:
    method: "Fernet"
    key_length: 32

  authentication:
    method: "token"
    token_expiry: 24h

  signing:
    method: "HMAC-SHA256"

message:
  max_size: 10485760  # 10MB
  default_ttl: 60
  timeout: 30

topics:
  - name: project_updates
    description: 项目更新通知
  - name: inspection_results
    description: 审图结果通知
  - name: quality_alerts
    description: 质量问题警报
```

### B. 错误代码

| 错误代码 | 说明 | 严重级别 |
|---------|------|---------|
| AUTH_001 | 签名验证失败 | 高 |
| AUTH_002 | 令牌无效 | 高 |
| AUTH_003 | 权限不足 | 中 |
| MSG_001 | 消息格式错误 | 中 |
| MSG_002 | 消息过大 | 低 |
| MSG_003 | 消息超时 | 低 |
| PROC_001 | 请求处理失败 | 高 |
| PROC_002 | 参数验证失败 | 中 |
| PROC_003 | 资源不可用 | 中 |

### C. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
