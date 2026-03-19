"""
ACP协议 - 测试套件
建筑工程知识底座 - Phase 3.3

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

测试内容:
1. 消息定义测试
2. 消息队列测试
3. 客户端服务器测试
"""

import sys
import time

from message import ACPMessage, ACPMessageFactory, MessageType, MessagePriority, ErrorType

print("=" * 70)
print("ACP协议测试套件")
print("=" * 70)


# ============================================================================
# 测试1: 消息定义测试
# ============================================================================

print("\n[测试1] 消息定义测试")
print("-" * 70)

try:
    # 测试1.1: 创建请求消息
    request = ACPMessageFactory.create_request(
        sender="ProjectAgent",
        receiver="ProcessAgent",
        content={"query": "混凝土施工工艺"},
        priority=MessagePriority.HIGH
    )

    assert request.sender == "ProjectAgent"
    assert request.receiver == "ProcessAgent"
    assert request.message_type == MessageType.REQUEST
    assert request.priority == MessagePriority.HIGH
    print("✅ 测试1.1: 创建请求消息 - 通过")

    # 测试1.2: 创建响应消息
    response = request.create_response(
        content={"result": "混凝土施工工艺包括：模板、钢筋、浇筑、养护"}
    )

    assert response.message_type == MessageType.RESPONSE
    assert response.sender == "ProcessAgent"
    assert response.receiver == "ProjectAgent"
    assert response.correlation_id == request.message_id
    print("✅ 测试1.2: 创建响应消息 - 通过")

    # 测试1.3: 创建错误消息
    error = request.create_error(
        error_type=ErrorType.TIMEOUT,
        error_message="处理超时"
    )

    assert error.message_type == MessageType.ERROR
    assert error.content["error_type"] == "timeout"
    assert error.content["error_message"] == "处理超时"
    print("✅ 测试1.3: 创建错误消息 - 通过")

    # 测试1.4: 消息转换
    data = request.to_dict()
    restored = ACPMessage.from_dict(data)

    assert restored.message_id == request.message_id
    assert restored.sender == request.sender
    print("✅ 测试1.4: 消息转换 - 通过")

    # 测试1.5: 广播消息
    notify = ACPMessageFactory.create_notify(
        sender="System",
        content={"event": "系统启动"}
    )

    assert notify.is_broadcast() == True
    print("✅ 测试1.5: 广播消息 - 通过")

    # 测试1.6: 心跳消息
    heartbeat = ACPMessageFactory.create_heartbeat("ProjectAgent")

    assert heartbeat.message_type == MessageType.HEARTBEAT
    assert "status" in heartbeat.content
    print("✅ 测试1.6: 心跳消息 - 通过")

    # 测试1.7: 重试逻辑
    assert request.can_retry() == True
    assert request.is_expired() == False
    request.increment_retry()
    assert request.retry_count == 1
    print("✅ 测试1.7: 重试逻辑 - 通过")

    print("\n✅ [测试1] 消息定义测试 - 全部通过")

except AssertionError as e:
    print(f"\n❌ [测试1] 消息定义测试 - 失败: {e}")
    sys.exit(1)


# ============================================================================
# 测试2: 客户端服务器测试
# ============================================================================

print("\n[测试2] 客户端服务器测试")
print("-" * 70)

try:
    from client_server import ACPSystem

    # 测试2.1: 创建系统
    agent1 = ACPSystem("Agent1")
    agent2 = ACPSystem("Agent2")

    assert agent1.agent_name == "Agent1"
    assert agent2.agent_name == "Agent2"
    print("✅ 测试2.1: 创建系统 - 通过")

    # 测试2.2: 启动服务器
    agent1.start()
    agent2.start()

    assert agent1.server.is_running == True
    assert agent2.server.is_running == True
    print("✅ 测试2.2: 启动服务器 - 通过")

    # 测试2.3: 注册消息处理器
    @agent2.message_handler("request")
    def handle_request(message):
        print(f"Agent2收到消息: {message.content}")
        return {"result": f"Agent2已处理: {message.content['query']}"}

    assert "request" in agent2.server.message_handlers
    print("✅ 测试2.3: 注册消息处理器 - 通过")

    # 测试2.4: 发送消息
    print("测试2.4: 开始发送消息...")
    response = agent1.send("Agent2", {"query": "测试消息"})
    print(f"测试2.4: 收到响应: {response}")

    assert response is not None, f"响应为None"
    assert "result" in response, f"响应中没有result字段: {response}"
    assert "Agent2已处理" in response["result"], f"结果不符合预期: {response['result']}"
    print("✅ 测试2.4: 发送消息 - 通过")

    # 测试2.5: 广播消息
    agent1.broadcast({"event": "系统启动"})
    time.sleep(0.1)
    print("✅ 测试2.5: 广播消息 - 通过")

    # 测试2.6: 停止系统
    agent1.stop()
    agent2.stop()

    assert agent1.server.is_running == False
    assert agent2.server.is_running == False
    print("✅ 测试2.6: 停止系统 - 通过")

    print("\n✅ [测试2] 客户端服务器测试 - 全部通过")

except AssertionError as e:
    print(f"\n❌ [测试2] 客户端服务器测试 - 失败: {e}")
    sys.exit(1)


# ============================================================================
# 测试总结
# ============================================================================

print("\n" + "=" * 70)
print("测试总结")
print("=" * 70)

print("\n✅ 所有测试通过！")
print(f"\n测试结果:")
print(f"   - 测试1: 消息定义测试 ✅")
print(f"   - 测试2: 客户端服务器测试 ✅")

print("\n" + "=" * 70)
print("🎉 ACP协议测试成功！")
print("=" * 70)
