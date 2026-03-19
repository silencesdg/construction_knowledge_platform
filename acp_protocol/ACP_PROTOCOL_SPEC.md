# ACP协议 - Agent Communication Protocol

**项目**: 建筑工程知识底座
**协议名称**: ACP (Agent Communication Protocol)
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 简介

ACP（Agent Communication Protocol）是建筑工程知识底座中Agent之间通信的标准协议。它支持：
- Agent间消息传递
- 错误处理和重试机制
- 消息队列和优先级
- 协作机制

---

## 🏗️ 协议架构

### 分层架构

```
┌─────────────────────────────────────────┐
│          Application Layer             │  Agent应用
├─────────────────────────────────────────┤
│         ACP Protocol Layer             │  ACP协议
├─────────────────────────────────────────┤
│          Message Queue Layer           │  消息队列
├─────────────────────────────────────────┤
│          Transport Layer               │  TCP/HTTP/WebSocket
└─────────────────────────────────────────┘
```

### 核心组件

1. **Message（消息）**: Agent间传递的数据单元
2. **MessageQueue（消息队列）**: 消息缓冲和调度
3. **MessageRouter（消息路由）**: 消息路由和分发
4. **MessageHandler（消息处理器）**: 消息处理逻辑
5. **ErrorHandler（错误处理器）**: 错误处理和重试

---

## 📊 消息格式

### 消息结构

```python
{
    "message_id": "msg_20260315_001",          # 消息ID（唯一）
    "sender": "ProjectAgent",                  # 发送者Agent
    "receiver": "ProcessAgent",                # 接收者Agent（可选，广播时为None）
    "message_type": "request",                 # 消息类型
    "content": {                                # 消息内容
        "query": "混凝土施工工艺",
        "context": {...}
    },
    "priority": 1,                             # 优先级（1-5，5最高）
    "timestamp": "2026-03-15T10:00:00Z",      # 时间戳
    "timeout": 30,                             # 超时时间（秒）
    "retry_count": 0,                          # 重试次数
    "max_retries": 3,                          # 最大重试次数
    "correlation_id": "correlation_001",       # 关联ID（用于消息关联）
    "metadata": {                              # 元数据
        "source": "user_query",
        "user_id": "user_001"
    }
}
```

### 消息类型

| 消息类型 | 说明 | 使用场景 |
|---------|------|---------|
| request | 请求消息 | Agent发送请求 |
| response | 响应消息 | Agent响应请求 |
| notify | 通知消息 | 广播通知 |
| error | 错误消息 | 错误通知 |
| heartbeat | 心跳消息 | 保活检测 |

### 优先级

| 优先级 | 数值 | 说明 |
|--------|------|------|
| low | 1 | 低优先级（日志、统计） |
| normal | 2 | 正常优先级（常规请求） |
| high | 3 | 高优先级（重要请求） |
| urgent | 4 | 紧急优先级（紧急请求） |
| critical | 5 | 关键优先级（系统关键） |

---

## 🔄 消息传递流程

### 基本流程

```
1. Sender Agent → Message Queue → Router → Receiver Agent
2. Receiver Agent → Message Queue → Router → Sender Agent (response)
```

### 详细流程

```
1. Sender Agent创建消息
2. MessageQueue消息入队
3. Router路由消息
4. Receiver Agent接收消息
5. Receiver Agent处理消息
6. Receiver Agent发送响应
7. MessageQueue响应入队
8. Router路由响应
9. Sender Agent接收响应
```

### 错误处理流程

```
1. 消息处理失败
2. ErrorHandler记录错误
3. 判断是否需要重试
4. 如果需要重试，增加retry_count
5. 如果达到max_retries，发送错误消息
6. 否则，重新入队
```

---

## 🛡️ 错误处理

### 错误类型

| 错误类型 | 说明 | 处理方式 |
|---------|------|---------|
| timeout | 超时错误 | 重试 |
| network | 网络错误 | 重试 |
| parse | 解析错误 | 不重试，发送错误 |
| processing | 处理错误 | 重试 |
| critical | 严重错误 | 不重试，发送错误 |

### 重试策略

```python
# 指数退避
retry_delay = base_delay * (2 ** retry_count)

# 示例：
# retry_count=0: delay=1s
# retry_count=1: delay=2s
# retry_count=2: delay=4s
# retry_count=3: delay=8s
```

---

## 🔒 安全机制

### 消息签名

```python
{
    "message_id": "...",
    "signature": "SHA256(...)",  # 消息签名
    "timestamp": "...",
    "content": {...}
}
```

### 认证和授权

- Token认证
- Agent白名单
- 权限控制

---

## 📊 协议性能

### 性能指标

| 指标 | 目标值 | 说明 |
|------|--------|------|
| 消息吞吐量 | >1000 msg/s | 每秒处理消息数 |
| 消息延迟 | <100ms | 端到端延迟 |
| 错误率 | <0.1% | 消息处理错误率 |
| 可用性 | >99.9% | 系统可用性 |

---

## 🎯 使用示例

### 发送消息

```python
from acp_protocol import ACPClient

# 创建客户端
client = ACPClient(agent_name="ProjectAgent")

# 发送消息
message = {
    "receiver": "ProcessAgent",
    "message_type": "request",
    "content": {"query": "混凝土施工工艺"}
}

response = client.send(message)
```

### 接收消息

```python
from acp_protocol import ACPServer

# 创建服务器
server = ACPServer(agent_name="ProcessAgent")

# 注册消息处理器
@server.message_handler("request")
def handle_request(message):
    # 处理消息
    result = process_message(message)

    # 发送响应
    return {
        "message_type": "response",
        "content": {"result": result}
    }

# 启动服务器
server.start()
```

---

## 📋 协议版本历史

### v1.0 (2026-03-15)

- ✅ 初始版本
- ✅ 支持基本消息传递
- ✅ 支持错误处理和重试
- ✅ 支持消息队列和优先级

---

## 🚀 未来计划

### v2.0 (计划)

- 📅 支持消息持久化
- 📅 支持分布式消息队列
- 📅 支持消息加密
- 📅 支持消息审计

---

**协议版本**: 1.0
**创建日期**: 2026-03-15
**状态**: 🟢 正常
**维护人**: 三德子 🐈
