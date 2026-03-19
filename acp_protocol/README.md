# ACP协议 - 使用说明

**项目**: 建筑工程知识底座
**协议名称**: ACP (Agent Communication Protocol)
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 简介

ACP（Agent Communication Protocol）是建筑工程知识底座中Agent之间通信的标准协议。它支持：
- Agent间消息传递
- 优先级队列
- 错误处理
- 异步通信

---

## 🚀 快速开始

### 基本使用

```python
from client_server import ACPSystem
from message import ACPMessageFactory

# 创建Agent
agent1 = ACPSystem("ProjectAgent")
agent2 = ACPSystem("ProcessAgent")

# 启动服务器
agent1.start()
agent2.start()

# 注册消息处理器
@agent2.message_handler("request")
def handle_request(message):
    return {"result": f"已处理: {message.content['query']}"}

# 发送消息
response = agent1.send("ProcessAgent", {"query": "混凝土施工工艺"})
print(response)

# 停止系统
agent1.stop()
agent2.stop()
```

---

## 📋 组件说明

### 1. 消息定义（message.py）

**核心类**:
- `ACPMessage`: 消息类
- `ACPMessageFactory`: 消息工厂

**使用示例**:

```python
from message import ACPMessageFactory, MessagePriority

# 创建请求消息
request = ACPMessageFactory.create_request(
    sender="ProjectAgent",
    receiver="ProcessAgent",
    content={"query": "混凝土施工工艺"},
    priority=MessagePriority.HIGH
)

# 创建响应消息
response = request.create_response(content={"result": "已处理"})

# 创建通知消息
notify = ACPMessageFactory.create_notify(
    sender="System",
    content={"event": "系统启动"}
)
```

### 2. 消息队列（message_queue.py）

**核心类**:
- `PriorityMessageQueue`: 优先级队列
- `MessageQueueManager`: 队列管理器

**使用示例**:

```python
from message_queue import get_global_queue_manager

# 获取队列管理器
manager = get_global_queue_manager()

# 消息入队
manager.put(message)

# 消息出队
message = manager.get("ProcessAgent")

# 获取队列状态
status = manager.get_status()
```

### 3. 客户端和服务器（client_server.py）

**核心类**:
- `ACPClient`: 客户端
- `ACPServer`: 服务器
- `ACPSystem`: 通信系统

**使用示例**:

```python
from client_server import ACPSystem

# 创建系统
system = ACPSystem("ProjectAgent")

# 启动
system.start()

# 发送消息
response = system.send("ProcessAgent", {"query": "测试"})

# 广播消息
system.broadcast({"event": "系统启动"})

# 注册处理器
@system.message_handler("request")
def handle_request(message):
    return {"result": "已处理"}

# 停止
system.stop()
```

---

## 🎯 消息类型

| 消息类型 | 说明 | 使用场景 |
|---------|------|---------|
| request | 请求消息 | Agent发送请求 |
| response | 响应消息 | Agent响应请求 |
| notify | 通知消息 | 广播通知 |
| error | 错误消息 | 错误通知 |
| heartbeat | 心跳消息 | 保活检测 |

---

## 🎯 消息优先级

| 优先级 | 数值 | 说明 |
|--------|------|------|
| low | 1 | 低优先级（日志、统计） |
| normal | 2 | 正常优先级（常规请求） |
| high | 3 | 高优先级（重要请求） |
| urgent | 4 | 紧急优先级（紧急请求） |
| critical | 5 | 关键优先级（系统关键） |

---

## 🔄 完整示例

### 多Agent协作

```python
from client_server import ACPSystem

# 创建8个Agent
agents = {
    "ProjectAgent": ACPSystem("ProjectAgent"),
    "ProcessAgent": ACPSystem("ProcessAgent"),
    "MaterialAgent": ACPSystem("MaterialAgent"),
    "QualityAgent": ACPSystem("QualityAgent"),
    "SafetyAgent": ACPSystem("SafetyAgent"),
    "CostAgent": ACPSystem("CostAgent"),
    "StandardAgent": ACPSystem("StandardAgent"),
    "DocumentAgent": ACPSystem("DocumentAgent")
}

# 启动所有Agent
for agent in agents.values():
    agent.start()

# 注册ProcessAgent的处理器
@agents["ProcessAgent"].message_handler("request")
def process_handler(message):
    return {"result": f"ProcessAgent已处理: {message.content['query']}"}

# ProjectAgent发送消息到ProcessAgent
response = agents["ProjectAgent"].send(
    "ProcessAgent",
    {"query": "混凝土施工工艺"}
)

print(f"响应: {response}")

# 停止所有Agent
for agent in agents.values():
    agent.stop()
```

### 异步通信

```python
from client_server import ACPSystem

# 创建Agent
agent1 = ACPSystem("Agent1")
agent2 = ACPSystem("Agent2")

# 启动
agent1.start()
agent2.start()

# 异步发送
agent1.client.send_async(
    message,
    callback=lambda response: print(f"异步响应: {response}")
)

# 等待
import time
time.sleep(1)

# 停止
agent1.stop()
agent2.stop()
```

---

## 🧪 测试

### 运行测试

```bash
# 测试消息定义
python acp_protocol/message.py

# 测试消息队列
python acp_protocol/message_queue.py

# 测试客户端和服务器
python acp_protocol/client_server.py
```

---

## 📋 文件结构

```
acp_protocol/
├── __init__.py              # 包初始化
├── ACP_PROTOCOL_SPEC.md     # 协议规范
├── message.py               # 消息定义
├── message_queue.py         # 消息队列
├── client_server.py         # 客户端和服务器
└── README.md                # 使用说明
```

---

## 📋 API文档

### ACPMessage

```python
class ACPMessage(BaseModel):
    """消息类"""

    message_id: str          # 消息ID
    sender: str              # 发送者
    receiver: Optional[str]  # 接收者
    message_type: MessageType  # 消息类型
    content: Dict[str, Any]  # 消息内容
    priority: MessagePriority  # 优先级
    timestamp: str           # 时间戳
    timeout: int             # 超时时间
    retry_count: int         # 重试次数
    max_retries: int         # 最大重试次数
    correlation_id: Optional[str]  # 关联ID
    metadata: Dict[str, Any]  # 元数据
```

### ACPSystem

```python
class ACPSystem:
    """通信系统"""

    def __init__(self, agent_name: str):
        """初始化"""

    def start(self):
        """启动系统"""

    def stop(self):
        """停止系统"""

    def send(self, receiver: str, content: Dict[str, Any], timeout: float = 30.0) -> Optional[Dict[str, Any]]:
        """发送消息"""

    def broadcast(self, content: Dict[str, Any]):
        """广播消息"""

    def message_handler(self, message_type: str):
        """消息处理器装饰器"""
```

---

## 🎯 性能指标

| 指标 | 目标值 | 说明 |
|------|--------|------|
| 消息吞吐量 | >1000 msg/s | 每秒处理消息数 |
| 消息延迟 | <100ms | 端到端延迟 |
| 错误率 | <0.1% | 消息处理错误率 |
| 可用性 | >99.9% | 系统可用性 |

---

## 📋 参考资料

- [协议规范](ACP_PROTOCOL_SPEC.md)
- [项目规划](../PROJECT_PLAN_V2.md)
- [Phase 3进度](../PHASE3_PROGRESS.md)

---

**文档版本**: 1.0
**创建时间**: 2026-03-15
**状态**: 🟢 正常
