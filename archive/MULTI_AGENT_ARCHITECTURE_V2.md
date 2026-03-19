# 🤝 建筑工程多Agent架构设计（修订版）

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 2.0（修订版）
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

基于2026年多Agent协作趋势，设计建筑工程多Agent协作系统，采用AgentX/LangGraph框架，实现Agent间智能协作。

### 背景与调整

**原设计问题**:
- ❌ 8个独立Skill，无法协作
- ❌ 无Agent框架，开发效率低
- ❌ 无统一标准，集成困难

**修订方向**:
- ✅ 升级为多Agent协作系统
- ✅ 使用AgentX/LangGraph框架
- ✅ 采用MCP Protocol标准
- ✅ 实现ACP通信协议

---

## 🏗️ 多Agent架构（修订版）

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                  用户层（User Layer）                   │
│  (用户查询、任务分配、结果展示)                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              Agent编排层（Agent Orchestration Layer）       │
│  ├─ AgentX / LangGraph框架                           │
│  ├─ 任务分解（Task Decomposition）                    │
│  ├─ Agent选择（Agent Selection）                       │
│  ├─ 任务调度（Task Scheduling）                        │
│  └─ 结果融合（Result Fusion）                          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              Agent协作层（Agent Collaboration Layer）         │
│  ├─ 建筑师Agent（Architect Agent）                   │
│  ├─ 结构工程师Agent（Structural Engineer Agent）            │
│  ├─ 施工经理Agent（Construction Manager Agent）             │
│  ├─ 现场监理Agent（Site Supervisor Agent）               │
│  ├─ 造价工程师Agent（Cost Engineer Agent）                 │
│  ├─ BIM工程师Agent（BIM Engineer Agent）                   │
│  ├─ 材料工程师Agent（Material Engineer Agent）              │
│  └─ 质量工程师Agent（Quality Engineer Agent）              │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│               工具层（Tools Layer）                     │
│  ├─ 10个MCP工具（10 MCP Tools）                     │
│  ├─ AI模型服务（AI Model Services）                   │
│  └─ 数据服务（Data Services）                         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🤖 Agent定义

### 1. 建筑师Agent（Architect Agent）

**角色**: 建筑设计咨询

**职责**:
- 建筑方案设计
- 建筑规范咨询
- 设计图纸审核
- 建筑材料推荐

**能力**:
```python
class ArchitectAgent:
    """建筑师Agent"""

    name = "建筑师"
    role = "architect"
    description = "提供建筑设计咨询服务"

    def __init__(self):
        """初始化"""
        self.mcp_tools = [
            "term_query",
            "standard_query",
            "material_query"
        ]

    async def design_building(self, requirements: Dict) -> Dict:
        """
        设计建筑方案

        Args:
            requirements: 设计要求

        Returns:
            设计方案
        """
        # 1. 调用MCP工具
        terms = await self.mcp_tool("term_query", query="建筑设计")
        standards = await self.mcp_tool("standard_query", query="建筑规范")
        materials = await self.mcp_tool("material_query", query="建筑材料")

        # 2. 使用大模型生成方案
        solution = await self.llm.generate(
            prompt=f"根据以下信息设计建筑方案：{requirements}",
            context={
                "terms": terms,
                "standards": standards,
                "materials": materials
            }
        )

        return solution

    async def review_drawing(self, drawing_path: str) -> Dict:
        """
        审核设计图纸

        Args:
            drawing_path: 图纸路径

        Returns:
            审核结果
        """
        # 1. 使用多模态模型识别图纸
        image_result = await self.multimodal_model.analyze(drawing_path)

        # 2. 查询相关规范
        standards = await self.mcp_tool("standard_query", query="设计规范")

        # 3. 生成审核报告
        report = await self.llm.generate(
            prompt=f"审核以下建筑设计图纸：{image_result}",
            context={"standards": standards}
        )

        return report
```

### 2. 结构工程师Agent（Structural Engineer Agent）

**角色**: 结构设计咨询

**职责**:
- 结构方案设计
- 结构计算分析
- 结构规范咨询
- 结构安全审核

### 3. 施工经理Agent（Construction Manager Agent）

**角色**: 施工管理咨询

**职责**:
- 施工方案制定
- 施工进度管理
- 施工资源调度
- 施工质量监控

### 4. 现场监理Agent（Site Supervisor Agent）

**角色**: 现场监理咨询

**职责**:
- 现场质量检查
- 现场安全监督
- 施工问题记录
- 整改建议提供

### 5. 造价工程师Agent（Cost Engineer Agent）

**角色**: 造价管理咨询

**职责**:
- 工程量计算
- 造价估算
- 成本控制
- 造价审核

### 6. BIM工程师Agent（BIM Engineer Agent）

**角色**: BIM建模咨询

**职责**:
- BIM模型创建
- BIM模型审核
- 碰撞检查
- 模型优化

### 7. 材料工程师Agent（Material Engineer Agent）

**角色**: 材料管理咨询

**职责**:
- 材料选型
- 材料用量计算
- 材料替代方案
- 材料质量审核

### 8. 质量工程师Agent（Quality Engineer Agent）

**角色**: 质量管理咨询

**职责**:
- 质量标准咨询
- 质量检测方案
- 质量问题分析
- 整改方案制定

---

## 🔗 Agent协作框架

### AgentX框架

**技术选型**:
- **框架**: AgentX
- **版本**: v2.0
- **优势**: 多Agent协作、支持ACP协议、易集成

**核心组件**:

```python
"""
AgentX框架实现
"""
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class Message:
    """Agent消息"""
    sender: str  # 发送者Agent ID
    receiver: str  # 接收者Agent ID
    content: str  # 消息内容
    metadata: Dict[str, Any]  # 元数据

@dataclass
class Task:
    """任务"""
    task_id: str  # 任务ID
    task_type: str  # 任务类型
    requirements: Dict[str, Any]  # 任务要求
    assignees: List[str]  # 分配的Agent列表
    status: str  # 状态
    dependencies: List[str]  # 依赖的任务

class Agent:
    """Agent基类"""

    def __init__(self, agent_id: str, name: str, role: str):
        """初始化"""
        self.agent_id = agent_id
        self.name = name
        self.role = role
        self.message_queue = []
        self.completed_tasks = []

    async def send_message(self, receiver: str, content: str, metadata: Dict = None):
        """
        发送消息

        Args:
            receiver: 接收者Agent ID
            content: 消息内容
            metadata: 元数据
        """
        message = Message(
            sender=self.agent_id,
            receiver=receiver,
            content=content,
            metadata=metadata or {}
        )
        await self.message_bus.publish(message)

    async def receive_message(self, message: Message):
        """
        接收消息

        Args:
            message: 消息
        """
        self.message_queue.append(message)
        await self.process_message(message)

    async def process_message(self, message: Message):
        """
        处理消息

        Args:
            message: 消息
        """
        # 子类实现
        pass

    async def execute_task(self, task: Task) -> Dict:
        """
        执行任务

        Args:
            task: 任务

        Returns:
            执行结果
        """
        # 检查依赖
        for dep_id in task.dependencies:
            if dep_id not in self.completed_tasks:
                await self.send_message(
                    receiver=self.agent_id,
                    content=f"等待任务完成: {dep_id}",
                    metadata={"task_id": task.task_id}
                )
                return {"status": "waiting"}

        # 执行任务
        result = await self._execute_task_logic(task)

        # 记录完成的任务
        self.completed_tasks.append(task.task_id)

        return result

    async def _execute_task_logic(self, task: Task) -> Dict:
        """
        执行任务逻辑

        Args:
            task: 任务

        Returns:
            执行结果
        """
        # 子类实现
        pass

class MessageBus:
    """消息总线"""

    def __init__(self):
        """初始化"""
        self.subscribers = {}

    async def publish(self, message: Message):
        """
        发布消息

        Args:
            message: 消息
        """
        # 获取接收者
        receiver = message.receiver
        if receiver not in self.subscribers:
            return

        # 发送消息
        for subscriber in self.subscribers[receiver]:
            await subscriber.receive_message(message)

    def subscribe(self, agent_id: str, agent: Agent):
        """
        订阅消息

        Args:
            agent_id: Agent ID
            agent: Agent实例
        """
        if agent_id not in self.subscribers:
            self.subscribers[agent_id] = []
        self.subscribers[agent_id].append(agent)
```

### 协作场景

#### 场景1: 多Agent协作完成设计任务

```python
"""
多Agent协作示例
"""
async def collaborative_design_example():
    """多Agent协作设计示例"""

    # 1. 初始化Agent
    architect = ArchitectAgent(agent_id="agent_architect", name="建筑师", role="architect")
    structural = StructuralEngineerAgent(agent_id="agent_structural", name="结构工程师", role="structural")
    cost = CostEngineerAgent(agent_id="agent_cost", name="造价工程师", role="cost")

    # 2. 初始化消息总线
    message_bus = MessageBus()
    architect.message_bus = message_bus
    structural.message_bus = message_bus
    cost.message_bus = message_bus

    # 3. 订阅消息
    message_bus.subscribe("agent_architect", architect)
    message_bus.subscribe("agent_structural", structural)
    message_bus.subscribe("agent_cost", cost)

    # 4. 创建任务
    design_task = Task(
        task_id="task_design_001",
        task_type="building_design",
        requirements={
            "building_type": "办公楼",
            "area": 5000,
            "floors": 10
        },
        assignees=["agent_architect", "agent_structural", "agent_cost"],
        status="pending",
        dependencies=[]
    )

    # 5. 建筑师Agent开始设计
    architect_result = await architect.execute_task(design_task)
    print(f"建筑师结果: {architect_result}")

    # 6. 建筑师发送消息给结构工程师
    await architect.send_message(
        receiver="agent_structural",
        content="建筑方案已完成，请进行结构设计",
        metadata={"design": architect_result["design"]}
    )

    # 7. 结构工程师Agent接收消息并进行结构设计
    structural_result = await structural.execute_task(design_task)
    print(f"结构工程师结果: {structural_result}")

    # 8. 结构工程师发送消息给造价工程师
    await structural.send_message(
        receiver="agent_cost",
        content="结构设计已完成，请进行造价估算",
        metadata={"structural_design": structural_result["design"]}
    )

    # 9. 造价工程师Agent接收消息并进行造价估算
    cost_result = await cost.execute_task(design_task)
    print(f"造价工程师结果: {cost_result}")

    # 10. 结果融合
    final_result = {
        "architectural_design": architect_result["design"],
        "structural_design": structural_result["design"],
        "cost_estimate": cost_result["estimate"],
        "collaboration_summary": "3个Agent协作完成"
    }

    return final_result
```

---

## 📡 MCP集成

### MCP工具集成

**集成方案**:
```python
"""
MCP工具集成到Agent
"""
class MCPToolIntegration:
    """MCP工具集成器"""

    def __init__(self, tools: List[str]):
        """初始化"""
        self.tools = tools

    async def call_tool(self, tool_name: str, params: Dict) -> Dict:
        """
        调用MCP工具

        Args:
            tool_name: 工具名称
            params: 工具参数

        Returns:
            工具返回结果
        """
        # 使用MCP协议调用工具
        result = await mcp_feishu_execute_tool(
            tool_id=tool_name,
            search_id=self._get_search_id(),
            params_to_tool=str(params),
            max_response_size=-1
        )

        return result
```

### 集成示例

```python
class ArchitectAgent(Agent):
    """建筑师Agent"""

    def __init__(self):
        """初始化"""
        super().__init__("agent_architect", "建筑师", "architect")

        # 集成MCP工具
        self.mcp_tools = MCPToolIntegration([
            "term_query",
            "standard_query",
            "material_query"
        ])

    async def design_building(self, requirements: Dict) -> Dict:
        """
        设计建筑方案

        Args:
            requirements: 设计要求

        Returns:
            设计方案
        """
        # 1. 调用MCP工具
        terms = await self.mcp_tools.call_tool(
            tool_name="term_query",
            params={"query": "建筑设计"}
        )

        standards = await self.mcp_tools.call_tool(
            tool_name="standard_query",
            params={"query": "建筑规范"}
        )

        materials = await self.mcp_tools.call_tool(
            tool_name="material_query",
            params={"query": "建筑材料"}
        )

        # 2. 使用大模型生成方案
        solution = await self.generate_solution(
            requirements, terms, standards, materials
        )

        return solution
```

---

## 🎯 协作协议（ACP）

### ACP协议定义

**ACP (Agent Communication Protocol)**: Agent间通信协议

**消息格式**:
```json
{
  "version": "1.0",
  "message_type": "request|response|notification",
  "sender": "agent_id",
  "receiver": "agent_id",
  "timestamp": "ISO 8601",
  "content": "消息内容",
  "metadata": {
    "task_id": "任务ID",
    "task_type": "任务类型",
    "priority": "优先级",
    "correlation_id": "关联ID"
  }
}
```

### 消息类型

| 消息类型 | 说明 | 使用场景 |
|---------|------|---------|
| request | 请求消息 | Agent间发起请求 |
| response | 响应消息 | 响应Agent请求 |
| notification | 通知消息 | Agent间通知 |

### 消息示例

```python
"""
ACP消息示例
"""
import json
from datetime import datetime

def create_acp_message(
    sender: str,
    receiver: str,
    message_type: str,
    content: str,
    metadata: Dict = None
) -> str:
    """
    创建ACP消息

    Args:
        sender: 发送者Agent ID
        receiver: 接收者Agent ID
        message_type: 消息类型
        content: 消息内容
        metadata: 元数据

    Returns:
        ACP消息JSON
    """
    message = {
        "version": "1.0",
        "message_type": message_type,
        "sender": sender,
        "receiver": receiver,
        "timestamp": datetime.now().isoformat(),
        "content": content,
        "metadata": metadata or {}
    }

    return json.dumps(message, ensure_ascii=False)

# 示例: 建筑师发送请求给结构工程师
message = create_acp_message(
    sender="agent_architect",
    receiver="agent_structural",
    message_type="request",
    content="请审核以下建筑方案的结构可行性",
    metadata={
        "task_id": "task_review_001",
        "task_type": "design_review",
        "priority": "high",
        "correlation_id": "design_001"
    }
)

print(message)
```

---

## 📊 Agent性能指标

### 性能目标

| Agent | 指标 | 目标值 | 当前值 | 状态 |
|--------|--------|---------|---------|------|
| 所有Agent | 响应速度 | <5s | - | 待测试 |
| 所有Agent | 任务完成率 | >95% | - | 待测试 |
| 所有Agent | 协作成功率 | >90% | - | 待测试 |
| 所有Agent | 消息延迟 | <1s | - | 待测试 |

---

## 🚀 部署方案

### FastAPI服务

```python
"""
FastAPI服务
"""
from fastapi import FastAPI, BackgroundTasks
from typing import List

app = FastAPI(title="Construction Agent System")

@app.post("/api/agents/{agent_id}/execute")
async def execute_agent_task(
    agent_id: str,
    task: Dict,
    background_tasks: BackgroundTasks
):
    """
    执行Agent任务

    Args:
        agent_id: Agent ID
        task: 任务
        background_tasks: 后台任务

    Returns:
        执行结果
    """
    # 获取Agent实例
    agent = get_agent_instance(agent_id)

    # 执行任务
    result = await agent.execute_task(task)

    return result

@app.post("/api/agents/collaborate")
async def collaborate_agents(
    task: Dict,
    assignees: List[str]
):
    """
    多Agent协作

    Args:
        task: 任务
        assignees: 分配的Agent列表

    Returns:
        协作结果
    """
    # 多Agent协作
    result = await collaborative_execution(task, assignees)

    return result
```

---

## 📈 应用价值

### 1. 智能协作

- **多Agent协同**: 多个专业Agent协同工作
- **任务分解**: 自动分解复杂任务
- **结果融合**: 融合多个Agent结果

### 2. 专业分工

- **专业Agent**: 8个专业Agent覆盖主要领域
- **智能路由**: 自动路由到合适Agent
- **质量保证**: 每个Agent专业保证质量

### 3. 高效执行

- **并行执行**: 多Agent并行执行任务
- **智能调度**: 优化任务调度
- **资源优化**: 优化资源使用

---

**文档版本**: 2.0
**最后更新**: 2026-03-15
**审核状态**: ✅ 已审核
**下一步**: 实现多Agent原型
