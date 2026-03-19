# Phase 3 - 多Agent协作系统 - CrewAI工作流设计

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [工作流架构概述](#工作流架构概述)
2. [CrewAI流程模式](#CrewAI流程模式)
3. [LangGraph工作流设计](#LangGraph工作流设计)
4. [4个主要Crew定义](#4个主要Crew定义)
5. [工作流状态管理](#工作流状态管理)
6. [工作流可视化](#工作流可视化)
7. [实现示例](#实现示例)

---

## 工作流架构概述

### 架构层次

```
LangGraph (工作流编排层)
    ├── StateGraph (状态图)
    ├── Node (节点)
    └── Edge (边)
         ↓
CrewAI (Agent管理层)
    ├── Crew (团队)
    ├── Agent (智能体)
    └── Task (任务)
         ↓
MCP Tools (工具集成层)
    ├── 解析器工具
    ├── 查询工具
    └── 计算工具
```

### 工作流类型

| 工作流类型 | 描述 | 使用场景 |
|-----------|------|---------|
| SequentialCrew | 顺序执行 | 简单的线性任务 |
| HierarchicalCrew | 层级执行 | 有主次关系的任务 |
| LangGraph | 状态图执行 | 复杂的分支和循环 |

---

## CrewAI流程模式

### 1. Sequential Process (顺序流程)

```
Task1 → Task2 → Task3 → Task4
```

**特点**:
- 任务按顺序执行
- 前一个任务的输出作为后一个任务的输入
- 适用于简单的线性工作流

**应用场景**:
- 文档生成
- 简单的审图流程

### 2. Hierarchical Process (层级流程)

```
ManagerAgent
    ├── SubTask1 (Agent1)
    ├── SubTask2 (Agent2)
    └── SubTask3 (Agent3)
```

**特点**:
- 有Manager Agent协调子任务
- 子任务可以并行执行
- 适用于复杂的多Agent协作

**应用场景**:
- 智能审图
- 施工管理

---

## LangGraph工作流设计

### 1. StateGraph (状态图)

**状态定义**:
```python
from typing import TypedDict, List

class ProjectState(TypedDict):
    """项目状态"""
    project_id: str
    project_name: str
    phase: str  # 项目阶段
    tasks: List[str]  # 任务列表
    documents: List[str]  # 文档列表
    results: dict  # 任务结果
    status: str  # 项目状态
    errors: List[str]  # 错误列表
```

**节点定义**:
```python
from langgraph.graph import StateGraph

# 创建状态图
workflow = StateGraph(ProjectState)

# 添加节点
workflow.add_node("planning", planning_node)
workflow.add_node("process_design", process_design_node)
workflow.add_node("material_prep", material_prep_node)
workflow.add_node("quality_check", quality_check_node)
workflow.add_node("safety_check", safety_check_node)
workflow.add_node("cost_calc", cost_calc_node)
workflow.add_node("document_gen", document_gen_node)
```

**边定义**:
```python
# 定义边（默认顺序）
workflow.set_entry_point("planning")
workflow.add_edge("planning", "process_design")
workflow.add_edge("process_design", "material_prep")
workflow.add_edge("material_prep", "quality_check")
workflow.add_edge("quality_check", "safety_check")
workflow.add_edge("safety_check", "cost_calc")
workflow.add_edge("cost_calc", "document_gen")

# 编译工作流
app = workflow.compile()
```

### 2. Conditional Edges (条件边)

```python
from langgraph.graph import StateGraph

def should_review(state: ProjectState) -> str:
    """判断是否需要审核"""
    if state.get("needs_review"):
        return "review"
    else:
        return "document_gen"

# 添加条件边
workflow.add_conditional_edges(
    "quality_check",
    should_review,
    {
        "review": "review",
        "document_gen": "document_gen"
    }
)
```

---

## 4个主要Crew定义

### 1. ProjectCrew - 项目管理Crew

**目的**: 协调项目全生命周期管理

**成员Agent**:
- ProjectAgent (管理者)
- ProcessAgent
- MaterialAgent
- CostAgent
- DocumentAgent

**工作流程**:
```
ProjectAgent (制定项目计划)
    ↓
ProcessAgent (制定施工流程)
    ↓
MaterialAgent (制定材料计划)
    ↓
CostAgent (计算项目成本)
    ↓
DocumentAgent (生成项目文档)
    ↓
ProjectAgent (汇总项目方案)
```

**实现代码**:
```python
from crewai import Crew, Task, Process
from langchain_openai import ChatOpenAI

# 创建LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

# 创建任务
task1 = Task(
    description="制定项目计划，包括时间表、里程碑、资源分配",
    expected_output="项目计划文档",
    agent=project_agent
)

task2 = Task(
    description="制定施工流程方案",
    expected_output="施工流程文档",
    agent=process_agent
)

task3 = Task(
    description="制定材料采购计划",
    expected_output="材料计划文档",
    agent=material_agent
)

task4 = Task(
    description="计算项目总成本",
    expected_output="成本预算文档",
    agent=cost_agent
)

task5 = Task(
    description="生成完整项目方案文档",
    expected_output="项目方案文档",
    agent=document_agent
)

# 创建Crew
project_crew = Crew(
    agents=[project_agent, process_agent, material_agent, cost_agent, document_agent],
    tasks=[task1, task2, task3, task4, task5],
    process=Process.sequential,
    verbose=True,
    llm=llm
)

# 执行Crew
result = project_crew.kickoff()
```

---

### 2. InspectionCrew - 智能审图Crew

**目的**: 智能审图，检查图纸符合性

**成员Agent**:
- ProjectAgent (协调者)
- DocumentAgent (图纸解析)
- ProcessAgent (流程检查)
- QualityAgent (质量检查)
- SafetyAgent (安全检查)
- StandardAgent (规范检查)

**工作流程**:
```
ProjectAgent (接收审图任务)
    ↓
DocumentAgent (解析图纸文件)
    ↓
    ├─ ProcessAgent (检查施工流程)
    ├─ QualityAgent (检查质量要求)
    ├─ SafetyAgent (检查安全要求)
    └─ StandardAgent (检查规范符合性)
    ↓
ProjectAgent (汇总审图结果)
    ↓
DocumentAgent (生成审图报告)
```

**实现代码**:
```python
from crewai import Crew, Task, Process

# 创建任务
task1 = Task(
    description="解析上传的图纸文件",
    expected_output="图纸解析结果",
    agent=document_agent
)

task2 = Task(
    description="检查施工流程是否符合要求",
    expected_output="施工流程检查结果",
    agent=process_agent
)

task3 = Task(
    description="检查质量要求是否符合设计",
    expected_output="质量检查结果",
    agent=quality_agent
)

task4 = Task(
    description="检查安全要求是否符合规范",
    expected_output="安全检查结果",
    agent=safety_agent
)

task5 = Task(
    description="检查图纸是否符合相关规范标准",
    expected_output="规范检查结果",
    agent=standard_agent
)

task6 = Task(
    description="汇总所有检查结果，生成审图报告",
    expected_output="审图报告文档",
    agent=document_agent
)

# 创建Crew (使用层级流程)
inspection_crew = Crew(
    agents=[document_agent, process_agent, quality_agent, safety_agent, standard_agent],
    tasks=[task1, task2, task3, task4, task5, task6],
    process=Process.hierarchical,
    manager_llm=llm,
    verbose=True
)

# 执行Crew
result = inspection_crew.kickoff()
```

---

### 3. ConstructionCrew - 施工管理Crew

**目的**: 施工过程管理和监督

**成员Agent**:
- ProjectAgent (协调者)
- ProcessAgent (流程管理)
- MaterialAgent (材料管理)
- QualityAgent (质量控制)
- SafetyAgent (安全管理)

**工作流程**:
```
ProjectAgent (制定施工计划)
    ↓
ProcessAgent (制定施工流程)
    ↓
MaterialAgent (准备材料)
    ↓
    ├── QualityAgent (质量检查)
    └── SafetyAgent (安全检查)
    ↓
ProjectAgent (汇总施工情况)
    ↓
DocumentAgent (生成施工日志)
```

**实现代码**:
```python
# 创建任务
task1 = Task(
    description="制定今日施工计划",
    expected_output="施工计划",
    agent=project_agent
)

task2 = Task(
    description="执行施工流程",
    expected_output="施工流程执行情况",
    agent=process_agent
)

task3 = Task(
    description="准备施工材料",
    expected_output="材料准备情况",
    agent=material_agent
)

task4 = Task(
    description="检查施工质量",
    expected_output="质量检查报告",
    agent=quality_agent
)

task5 = Task(
    description="检查施工安全",
    expected_output="安全检查报告",
    agent=safety_agent
)

task6 = Task(
    description="生成施工日志",
    expected_output="施工日志文档",
    agent=document_agent
)

# 创建Crew
construction_crew = Crew(
    agents=[project_agent, process_agent, material_agent, quality_agent, safety_agent, document_agent],
    tasks=[task1, task2, task3, task4, task5, task6],
    process=Process.sequential,
    verbose=True
)
```

---

### 4. ReportCrew - 报告生成Crew

**目的**: 生成各类项目报告

**成员Agent**:
- ProjectAgent (协调者)
- QualityAgent (质量数据)
- SafetyAgent (安全数据)
- CostAgent (成本数据)
- DocumentAgent (报告生成)

**工作流程**:
```
ProjectAgent (收集项目数据)
    ↓
    ├── QualityAgent (质量数据汇总)
    ├── SafetyAgent (安全数据汇总)
    └── CostAgent (成本数据汇总)
    ↓
ProjectAgent (分析项目数据)
    ↓
DocumentAgent (生成项目报告)
```

---

## 工作流状态管理

### StateGraph状态定义

```python
from typing import TypedDict, List, Optional

class InspectionState(TypedDict):
    """审图工作流状态"""
    project_id: str
    drawing_files: List[str]  # 图纸文件列表
    parsed_drawings: dict  # 解析的图纸
    flow_check_result: Optional[dict]  # 流程检查结果
    quality_check_result: Optional[dict]  # 质量检查结果
    safety_check_result: Optional[dict]  # 安全检查结果
    standard_check_result: Optional[dict]  # 规范检查结果
    issues: List[dict]  # 发现的问题
    final_report: Optional[str]  # 最终报告
    status: str  # 工作流状态
```

### 状态转换

```python
from langgraph.graph import StateGraph, END

def workflow_router(state: InspectionState) -> str:
    """工作流路由"""
    if state.get("status") == "error":
        return "error_handler"

    if state.get("status") == "completed":
        return END

    if not state.get("flow_check_result"):
        return "flow_check"

    if not state.get("quality_check_result"):
        return "quality_check"

    if not state.get("safety_check_result"):
        return "safety_check"

    if not state.get("standard_check_result"):
        return "standard_check"

    return "generate_report"
```

---

## 工作流可视化

### Mermaid图表示例

#### ProjectCrew工作流

```mermaid
graph TD
    A[ProjectAgent: 制定项目计划] --> B[ProcessAgent: 制定施工流程]
    B --> C[MaterialAgent: 制定材料计划]
    C --> D[CostAgent: 计算项目成本]
    D --> E[DocumentAgent: 生成项目文档]
    E --> F[ProjectAgent: 汇总项目方案]
```

#### InspectionCrew工作流

```mermaid
graph TD
    A[ProjectAgent: 接收审图任务] --> B[DocumentAgent: 解析图纸]
    B --> C{并行检查}
    C --> D[ProcessAgent: 流程检查]
    C --> E[QualityAgent: 质量检查]
    C --> F[SafetyAgent: 安全检查]
    C --> G[StandardAgent: 规范检查]
    D --> H[汇总结果]
    E --> H
    F --> H
    G --> H
    H --> I[DocumentAgent: 生成报告]
```

---

## 实现示例

### LangGraph完整示例

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict, List

# 定义状态
class InspectionState(TypedDict):
    project_id: str
    drawing_files: List[str]
    parsed_drawings: dict
    flow_check_result: Optional[dict]
    quality_check_result: Optional[dict]
    safety_check_result: Optional[dict]
    standard_check_result: Optional[dict]
    issues: List[dict]
    final_report: Optional[str]
    status: str

# 定义节点函数
def parse_drawing_node(state: InspectionState) -> InspectionState:
    """解析图纸节点"""
    # 解析图纸
    parsed = parse_drawing(state["drawing_files"])
    state["parsed_drawings"] = parsed
    state["status"] = "parsed"
    return state

def flow_check_node(state: InspectionState) -> InspectionState:
    """流程检查节点"""
    # 检查施工流程
    result = check_flow(state["parsed_drawings"])
    state["flow_check_result"] = result
    return state

def quality_check_node(state: InspectionState) -> InspectionState:
    """质量检查节点"""
    # 检查质量要求
    result = check_quality(state["parsed_drawings"])
    state["quality_check_result"] = result
    return state

def safety_check_node(state: InspectionState) -> InspectionState:
    """安全检查节点"""
    # 检查安全要求
    result = check_safety(state["parsed_drawings"])
    state["safety_check_result"] = result
    return state

def standard_check_node(state: InspectionState) -> InspectionState:
    """规范检查节点"""
    # 检查规范符合性
    result = check_standard(state["parsed_drawings"])
    state["standard_check_result"] = result
    return state

def generate_report_node(state: InspectionState) -> InspectionState:
    """生成报告节点"""
    # 汇总检查结果
    issues = collect_issues(state)
    state["issues"] = issues

    # 生成报告
    report = generate_report(state)
    state["final_report"] = report
    state["status"] = "completed"
    return state

# 创建工作流
workflow = StateGraph(InspectionState)

# 添加节点
workflow.add_node("parse_drawing", parse_drawing_node)
workflow.add_node("flow_check", flow_check_node)
workflow.add_node("quality_check", quality_check_node)
workflow.add_node("safety_check", safety_check_node)
workflow.add_node("standard_check", standard_check_node)
workflow.add_node("generate_report", generate_report_node)

# 设置入口点
workflow.set_entry_point("parse_drawing")

# 定义边
workflow.add_edge("parse_drawing", "flow_check")
workflow.add_edge("flow_check", "quality_check")
workflow.add_edge("quality_check", "safety_check")
workflow.add_edge("safety_check", "standard_check")
workflow.add_edge("standard_check", "generate_report")
workflow.add_edge("generate_report", END)

# 编译工作流
app = workflow.compile()

# 执行工作流
initial_state = {
    "project_id": "proj_001",
    "drawing_files": ["drawing1.dwg", "drawing2.pdf"],
    "parsed_drawings": {},
    "flow_check_result": None,
    "quality_check_result": None,
    "safety_check_result": None,
    "standard_check_result": None,
    "issues": [],
    "final_report": None,
    "status": "init"
}

result = app.invoke(initial_state)
```

---

## 附录

### A. 工作流配置文件

`config/workflows.yaml`:
```yaml
workflows:
  project_workflow:
    name: 项目管理工作流
    type: sequential
    agents:
      - ProjectAgent
      - ProcessAgent
      - MaterialAgent
      - CostAgent
      - DocumentAgent
    tasks:
      - name: 制定项目计划
        agent: ProjectAgent
      - name: 制定施工流程
        agent: ProcessAgent
      - name: 制定材料计划
        agent: MaterialAgent
      - name: 计算项目成本
        agent: CostAgent
      - name: 生成项目文档
        agent: DocumentAgent

  inspection_workflow:
    name: 智能审图工作流
    type: hierarchical
    manager_agent: ProjectAgent
    agents:
      - DocumentAgent
      - ProcessAgent
      - QualityAgent
      - SafetyAgent
      - StandardAgent
    tasks:
      - name: 解析图纸
        agent: DocumentAgent
      - name: 流程检查
        agent: ProcessAgent
      - name: 质量检查
        agent: QualityAgent
      - name: 安全检查
        agent: SafetyAgent
      - name: 规范检查
        agent: StandardAgent
      - name: 生成报告
        agent: DocumentAgent
```

### B. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
