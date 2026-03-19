# 📋 Phase 3任务规划（CrewAI + LangGraph）

**项目**: 建筑工程知识底座
**阶段**: Phase 3 - 多Agent协作系统
**版本**: 2.0（CrewAI + LangGraph）
**日期**: 2026-03-14
**执行人**: 三德子 🐈

---

## 📋 Phase 3概述

### 目标

使用CrewAI为主、LangGraph为辅的框架，实现8个专业Agent的多Agent协作系统。

### 技术选型

| 框架 | 用途 | 理由 |
|------|------|------|
| CrewAI | 主框架 | 角色驱动、快速原型、企业级验证、AOP监控 |
| LangGraph | 辅助框架 | 复杂工作流、GraphRAG集成、高控制力 |

### 混合架构

```
CrewAI层（角色驱动、快速开发）
    ↓
LangGraph层（复杂工作流、条件逻辑）
    ↓
MCP工具层（10个MCP工具）
    ↓
AI服务层（Phase 2的4个云端API服务）
```

---

## 📋 任务清单（7-10天）

### Phase 3.1: CrewAI快速原型（2-3天）

| 任务 | 预计时间 | 状态 | 产出 |
|------|---------|------|------|
| 1.1 安装配置CrewAI | 1h | ⏳ 待开始 | CrewAI环境 |
| 1.2 定义8个Agent角色 | 3-4h | ⏳ 待开始 | Agent配置 |
| 1.3 实现CrewAI工作流 | 4-5h | ⏳ 待开始 | CrewAI代码 |
| 1.4 集成10个MCP工具 | 4-5h | ⏳ 待开始 | 工具集成 |
| 1.5 测试验证 | 2-3h | ⏳ 待开始 | 测试报告 |

### Phase 3.2: LangGraph复杂工作流（1-2天）

| 任务 | 预计时间 | 状态 | 产出 |
|------|---------|------|------|
| 2.1 安装配置LangGraph | 1h | ⏳ 待开始 | LangGraph环境 |
| 2.2 设计Agent图 | 2-3h | ⏳ 待开始 | 图设计 |
| 2.3 实现条件逻辑 | 3-4h | ⏳ 待开始 | 条件逻辑 |
| 2.4 集成GraphRAG | 3-4h | ⏳ 待开始 | GraphRAG集成 |
| 2.5 测试验证 | 2-3h | ⏳ 待开始 | 测试报告 |

### Phase 3.3: ACP通信协议（1-2天）

| 任务 | 预计时间 | 状态 | 产出 |
|------|---------|------|------|
| 3.1 设计ACP协议 | 2-3h | ⏳ 待开始 | 协议设计 |
| 3.2 实现消息传递 | 3-4h | ⏳ 待开始 | 消息传递 |
| 3.3 实现错误处理 | 2-3h | ⏳ 待开始 | 错误处理 |
| 3.4 实现重试机制 | 2-3h | ⏳ 待开始 | 重试机制 |
| 3.5 测试验证 | 1-2h | ⏳ 待开始 | 测试报告 |

### Phase 3.4: 生成式UI（2-3天）

| 任务 | 预计时间 | 状态 | 产出 |
|------|---------|------|------|
| 4.1 Streamlit原型 | 4-5h | ⏳ 待开始 | Streamlit原型 |
| 4.2 React生产版 | 6-8h | ⏳ 待开始 | React应用 |
| 4.3 集成多Agent | 4-5h | ⏳ 待开始 | 集成代码 |
| 4.4 测试验证 | 2-3h | ⏳ 待开始 | 测试报告 |

---

## 👥 Agent定义（8个专业Agent）

### 1. ProjectAgent（项目管理Agent）

**角色**: 项目管理专家
**目标**: 管理建筑工程项目的全生命周期
**工具**:
- mcp_query_ontology
- mcp_search_terms
- mcp_llm_generate

**任务**:
- 项目规划
- 进度跟踪
- 风险管理
- 资源调配

### 2. ProcessAgent（施工流程Agent）

**角色**: 施工流程专家
**目标**: 提供建筑工程施工流程指导
**工具**:
- mcp_query_graphrag
- mcp_search_terms
- mcp_multimodal_analyze

**任务**:
- 流程设计
- 工艺指导
- 质量控制
- 安全管理

### 3. MaterialAgent（材料管理Agent）

**角色**: 材料管理专家
**目标**: 管理建筑工程材料采购、库存、使用
**工具**:
- mcp_query_nbsc
- mcp_search_nbsc
- mcp_llm_generate

**任务**:
- 材料选型
- 价格查询
- 供应商管理
- 库存管理

### 4. QualityAgent（质量检测Agent）

**角色**: 质量检测专家
**目标**: 进行建筑工程质量检测和评估
**工具**:
- mcp_query_graphrag
- mcp_ocr_image
- mcp_multimodal_analyze

**任务**:
- 质量检查
- 缺陷识别
- 验收管理
- 报告生成

### 5. SafetyAgent（安全管理Agent）

**角色**: 安全管理专家
**目标**: 进行建筑工程安全管理
**工具**:
- mcp_query_graphrag
- mcp_multimodal_analyze
- mcp_llm_generate

**任务**:
- 安全评估
- 隐患识别
- 预防措施
- 应急管理

### 6. CostAgent（成本控制Agent）

**角色**: 成本控制专家
**目标**: 控制建筑工程项目成本
**工具**:
- mcp_query_nbsc
- mcp_search_nbsc
- mcp_llm_generate

**任务**:
- 成本估算
- 预算管理
- 造价分析
- 优化建议

### 7. StandardAgent（规范查询Agent）

**角色**: 建筑规范专家
**目标**: 查询和解读建筑工程相关规范
**工具**:
- mcp_query_ontology
- mcp_search_terms
- mcp_query_graphrag

**任务**:
- 规范查询
- 标准解读
- 合规检查
- 更新提醒

### 8. DocumentAgent（文档管理Agent）

**角色**: 文档管理专家
**目标**: 管理建筑工程相关文档
**工具**:
- mcp_ocr_image
- mcp_query_graphrag
- mcp_llm_generate

**任务**:
- 文档归档
- 文档检索
- 版本管理
- 文档生成

---

## 🏗️ CrewAI实现

### 基础架构

```python
"""
CrewAI多Agent系统
"""
from crewai import Agent, Crew, Task, Process

# 定义8个Agent
project_agent = Agent(
    role="项目管理专家",
    goal="管理建筑工程项目的全生命周期",
    backstory="""你是一个经验丰富的建筑工程项目管理专家，
    熟悉项目规划、进度跟踪、风险管理和资源调配。
    你可以访问本体库和知识图谱，获取最新的行业标准和最佳实践。""",
    tools=[mcp_query_ontology, mcp_search_terms, mcp_llm_generate],
    verbose=True
)

process_agent = Agent(
    role="施工流程专家",
    goal="提供建筑工程施工流程指导",
    backstory="""你是一个建筑工程施工流程专家，
    熟悉各个施工阶段的工艺要求、质量控制点和安全规范。
    你可以访问知识图谱获取流程知识和施工案例。""",
    tools=[mcp_query_graphrag, mcp_search_terms, mcp_multimodal_analyze],
    verbose=True
)

material_agent = Agent(
    role="材料管理专家",
    goal="管理建筑工程材料采购、库存、使用",
    backstory="""你是一个建筑工程材料管理专家，
    熟悉各类建筑材料的规格、性能和市场价格。
    你可以访问国家统计局API获取最新的价格数据。""",
    tools=[mcp_query_nbsc, mcp_search_nbsc, mcp_llm_generate],
    verbose=True
)

quality_agent = Agent(
    role="质量检测专家",
    goal="进行建筑工程质量检测和评估",
    backstory="""你是一个建筑工程质量检测专家，
    熟悉各类质量检测标准和验收规范。
    你可以访问知识图谱获取质量检测要点和典型案例。""",
    tools=[mcp_query_graphrag, mcp_ocr_image, mcp_multimodal_analyze],
    verbose=True
)

safety_agent = Agent(
    role="安全管理专家",
    goal="进行建筑工程安全管理",
    backstory="""你是一个建筑工程安全管理专家，
    熟悉各类安全规范和预防措施。
    你可以访问知识图谱获取安全管理知识。""",
    tools=[mcp_query_graphrag, mcp_multimodal_analyze, mcp_llm_generate],
    verbose=True
)

cost_agent = Agent(
    role="成本控制专家",
    goal="控制建筑工程项目成本",
    backstory="""你是一个建筑工程成本控制专家，
    熟悉各类成本估算方法和造价标准。
    你可以访问国家统计局API获取最新的造价数据。""",
    tools=[mcp_query_nbsc, mcp_search_nbsc, mcp_llm_generate],
    verbose=True
)

standard_agent = Agent(
    role="建筑规范专家",
    goal="查询和解读建筑工程相关规范",
    backstory="""你是一个建筑工程规范专家，
    熟悉各类国家标准、行业标准和地方标准。
    你可以访问本体库获取最新的规范信息。""",
    tools=[mcp_query_ontology, mcp_search_terms, mcp_query_graphrag],
    verbose=True
)

document_agent = Agent(
    role="文档管理专家",
    goal="管理建筑工程相关文档",
    backstory="""你是一个建筑工程文档管理专家，
    熟悉各类文档的格式、归档和管理要求。
    你可以使用OCR工具识别文档内容。""",
    tools=[mcp_ocr_image, mcp_query_graphrag, mcp_llm_generate],
    verbose=True
)

# 定义任务
planning_task = Task(
    description="制定建筑工程项目计划",
    expected_output="详细的项目计划，包括时间表、资源分配和风险分析",
    agent=project_agent
)

process_task = Task(
    description="执行施工流程指导",
    expected_output="施工流程指导，包括工艺要求、质量控制点和安全规范",
    agent=process_agent
)

material_task = Task(
    description="提供材料管理建议",
    expected_output="材料选型、价格查询和供应商管理建议",
    agent=material_agent
)

quality_task = Task(
    description="进行质量检测和评估",
    expected_output="质量检测报告，包括检测结果和改进建议",
    agent=quality_agent
)

safety_task = Task(
    description="进行安全管理",
    expected_output="安全管理报告，包括安全评估和预防措施",
    agent=safety_agent
)

cost_task = Task(
    description="进行成本控制",
    expected_output="成本控制报告，包括成本估算和优化建议",
    agent=cost_agent
)

standard_task = Task(
    description="查询相关规范",
    expected_output="规范查询结果，包括规范内容和解读",
    agent=standard_agent
)

document_task = Task(
    description="管理相关文档",
    expected_output="文档管理报告，包括文档归档和检索结果",
    agent=document_agent
)

# 创建Crew
crew = Crew(
    agents=[
        project_agent,
        process_agent,
        material_agent,
        quality_agent,
        safety_agent,
        cost_agent,
        standard_agent,
        document_agent
    ],
    tasks=[
        planning_task,
        process_task,
        material_task,
        quality_task,
        safety_task,
        cost_task,
        standard_task,
        document_task
    ],
    process=Process.sequential,  # 顺序执行
    verbose=True
)

# 执行
crew.kickoff()
```

---

## 📋 MCP工具集成

### 工具清单（10个）

| 工具名称 | 功能 | 集成方式 | 状态 |
|---------|------|---------|------|
| mcp_query_ontology | 查询本体 | CrewAI tools | ⏳ 待集成 |
| mcp_search_terms | 搜索术语 | CrewAI tools | ⏳ 待集成 |
| mcp_get_ontology_stats | 获取本体统计 | CrewAI tools | ⏳ 待集成 |
| mcp_query_nbsc | 查询国家统计局数据 | CrewAI tools | ⏳ 待集成 |
| mcp_search_nbsc | 搜索国家统计局数据 | CrewAI tools | ⏳ 待集成 |
| mcp_query_graphrag | GraphRAG查询 | CrewAI tools | ⏳ 待集成 |
| mcp_graphrag_search | GraphRAG搜索 | CrewAI tools | ⏳ 待集成 |
| mcp_ocr_image | OCR识别 | CrewAI tools | ⏳ 待集成 |
| mcp_multimodal_analyze | 多模态分析 | CrewAI tools | ⏳ 待集成 |
| mcp_llm_generate | 大模型生成 | CrewAI tools | ⏳ 待集成 |

### 集成示例

```python
"""
MCP工具集成示例
"""
from crewai import tool

@tool("查询本体")
def query_ontology(query: str) -> str:
    """
    查询建筑工程本体

    Args:
        query: 查询关键词

    Returns:
        查询结果
    """
    # 调用MCP工具
    result = mcp_query_ontology(query)
    return result

@tool("搜索术语")
def search_terms(query: str) -> str:
    """
    搜索建筑工程术语

    Args:
        query: 查询关键词

    Returns:
        搜索结果
    """
    # 调用MCP工具
    result = mcp_search_terms(query)
    return result

@tool("OCR识别")
def ocr_image(image_path: str) -> str:
    """
    OCR识别图像中的文字

    Args:
        image_path: 图像路径

    Returns:
        识别结果
    """
    # 调用MCP工具
    result = mcp_ocr_image(image_path)
    return result

@tool("多模态分析")
def multimodal_analyze(image_path: str, question: str) -> str:
    """
    多模态分析图像

    Args:
        image_path: 图像路径
        question: 问题

    Returns:
        分析结果
    """
    # 调用MCP工具
    result = mcp_multimodal_analyze(image_path, question)
    return result
```

---

## 📋 生成式UI

### Streamlit原型（快速原型）

**功能**:
- 用户查询输入
- Agent选择
- 结果展示
- 历史记录

### React生产版（生产应用）

**功能**:
- 现代化UI设计
- 实时Agent协作
- 多模态交互
- 移动端适配

---

## 📋 预期成果

### Phase 3.1（CrewAI快速原型）

- ✅ 8个专业Agent（CrewAI实现）
- ✅ CrewAI工作流
- ✅ 10个MCP工具集成
- ✅ 测试报告

### Phase 3.2（LangGraph复杂工作流）

- ✅ Agent图设计
- ✅ 条件逻辑实现
- ✅ GraphRAG集成
- ✅ 测试报告

### Phase 3.3（ACP通信协议）

- ✅ ACP协议设计
- ✅ 消息传递实现
- ✅ 错误处理实现
- ✅ 重试机制实现
- ✅ 测试报告

### Phase 3.4（生成式UI）

- ✅ Streamlit原型
- ✅ React生产版
- ✅ 多Agent集成
- ✅ 测试报告

---

**文档版本**: 2.0
**最后更新**: 2026-03-14
**状态**: 📅 计划中
**下一步**: 开始Phase 3.1 - CrewAI快速原型
