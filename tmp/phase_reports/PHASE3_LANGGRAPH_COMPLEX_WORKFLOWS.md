# Phase 3 - LangGraph复杂工作流设计

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [复杂工作流概述](#复杂工作流概述)
2. [状态图设计](#状态图设计)
3. [条件分支](#条件分支)
4. [循环和递归](#循环和递归)
5. [并行执行](#并行执行)
6. [持久化和记忆](#持久化和记忆)
7. [复杂工作流示例](#复杂工作流示例)

---

## 复杂工作流概述

### 工作流类型

| 工作流类型 | 复杂度 | 使用场景 |
|-----------|--------|---------|
| 顺序流程 | ⭐ | 简单线性任务 |
| 条件分支 | ⭐⭐ | 有条件判断的任务 |
| 循环流程 | ⭐⭐⭐ | 需要迭代的任务 |
| 并行执行 | ⭐⭐⭐⭐ | 可并行的任务 |
| 混合流程 | ⭐⭐⭐⭐⭐ | 复杂多场景任务 |

### LangGraph优势

| 特性 | 说明 |
|------|------|
| 状态管理 | 灵活的状态共享 |
| 条件分支 | 基于状态的条件流转 |
| 循环和递归 | 支持循环和递归逻辑 |
| 并行执行 | 支持并行节点执行 |
| 持久化 | 支持状态持久化和记忆 |
| 可视化 | 支持工作流可视化 |

---

## 状态图设计

### 1. 项目状态定义

```python
from typing import TypedDict, List, Optional, Annotated
from operator import add
from langgraph.graph import add_messages

class ProjectState(TypedDict):
    """项目状态"""

    # 基本信息
    project_id: str
    project_name: str
    project_type: str  # 项目类型：住宅、商业、工业

    # 阶段信息
    current_phase: str  # 当前阶段：设计、施工、验收
    phase_status: str  # 阶段状态：未开始、进行中、已完成、已暂停

    # 任务信息
    tasks: List[str]  # 任务列表
    completed_tasks: List[str]  # 已完成任务
    failed_tasks: List[str]  # 失败任务

    # 文档信息
    documents: List[str]  # 文档列表
    parsed_documents: dict  # 解析的文档

    # 审图信息
    drawing_files: List[str]  # 图纸文件
    inspection_results: dict  # 审图结果
    issues: List[dict]  # 发现的问题
    fixed_issues: List[dict]  # 已修复的问题

    # 质量信息
    quality_checks: List[dict]  # 质量检查结果
    quality_issues: List[dict]  # 质量问题

    # 安全信息
    safety_checks: List[dict]  # 安全检查结果
    safety_issues: List[dict]  # 安全隐患

    # 成本信息
    cost_estimate: Optional[float]  # 成本估算
    actual_cost: Optional[float]  # 实际成本
    cost_variance: Optional[float]  # 成本偏差

    # 时间信息
    planned_duration: int  # 计划工期（天）
    actual_duration: int  # 实际工期（天）
    time_variance: int  # 时间偏差

    # 消息历史（用于记忆）
    messages: Annotated[List, add_messages]

    # 系统状态
    status: str  # 系统状态：init、running、completed、error
    errors: List[str]  # 错误列表

    # 元数据
    metadata: dict  # 其他元数据
```

### 2. 审图状态定义

```python
class InspectionState(TypedDict):
    """审图状态"""

    # 基本信息
    inspection_id: str
    project_id: str

    # 图纸信息
    drawing_files: List[str]  # 图纸文件列表
    parsed_drawings: dict  # 解析的图纸

    # 检查结果
    flow_check_result: Optional[dict]  # 流程检查结果
    quality_check_result: Optional[dict]  # 质量检查结果
    safety_check_result: Optional[dict]  # 安全检查结果
    standard_check_result: Optional[dict]  # 规范检查结果

    # 问题管理
    issues: List[dict]  # 发现的问题
    critical_issues: List[dict]  # 严重问题
    major_issues: List[dict]  | 主要问题
    minor_issues: List[dict]  # 次要问题

    # 修复管理
    fixed_issues: List[dict]  # 已修复的问题
    pending_fixes: List[dict]  # 待修复的问题

    # 决策信息
    needs_redesign: bool  # 是否需要重新设计
    needs_approval: bool  # 是否需要审批
    approval_status: str  # 审批状态：pending、approved、rejected

    # 报告
    final_report: Optional[str]  # 最终报告
    summary: Optional[str]  # 总结

    # 系统状态
    status: str  # 系统状态：init、running、completed、error
    current_step: str  # 当前步骤

    # 消息历史
    messages: Annotated[List, add_messages]
```

---

## 条件分支

### 1. 条件边设计

```python
from langgraph.graph import StateGraph, END

def inspection_router(state: InspectionState) -> str:
    """
    审图路由函数
    根据当前状态决定下一步
    """

    # 错误处理
    if state.get("status") == "error":
        return "error_handler"

    # 检查是否已完成
    if state.get("status") == "completed":
        return END

    # 检查是否需要重新设计
    if state.get("needs_redesign"):
        return "request_redesign"

    # 检查是否需要审批
    if state.get("needs_approval") and state.get("approval_status") == "pending":
        return "request_approval"

    # 根据当前步骤决定
    current_step = state.get("current_step", "init")

    if current_step == "init":
        return "parse_drawings"
    elif current_step == "parsed":
        return "flow_check"
    elif current_step == "flow_checked":
        return "quality_check"
    elif current_step == "quality_checked":
        return "safety_check"
    elif current_step == "safety_checked":
        return "standard_check"
    elif current_step == "standard_checked":
        return "generate_report"

    return END

def quality_check_router(state: InspectionState) -> str:
    """
    质量检查路由
    根据检查结果决定下一步
    """
    quality_result = state.get("quality_check_result")

    # 质量检查失败
    if quality_result and quality_result.get("passed") == False:
        return "report_quality_issue"

    # 有严重质量问题
    critical_issues = [i for i in state.get("issues", [])
                       if i.get("severity") == "critical"]
    if critical_issues:
        return "request_redesign"

    # 继续下一步
    return "safety_check"
```

### 2. 条件分支工作流

```python
from langgraph.graph import StateGraph, END

# 创建工作流
workflow = StateGraph(InspectionState)

# 添加节点
workflow.add_node("parse_drawings", parse_drawings_node)
workflow.add_node("flow_check", flow_check_node)
workflow.add_node("quality_check", quality_check_node)
workflow.add_node("safety_check", safety_check_node)
workflow.add_node("standard_check", standard_check_node)
workflow.add_node("generate_report", generate_report_node)
workflow.add_node("report_quality_issue", report_quality_issue_node)
workflow.add_node("request_redesign", request_redesign_node)
workflow.add_node("request_approval", request_approval_node)
workflow.add_node("error_handler", error_handler_node)

# 设置入口点
workflow.set_entry_point("parse_drawings")

# 添加条件边（质量检查）
workflow.add_conditional_edges(
    "quality_check",
    quality_check_router,
    {
        "report_quality_issue": "report_quality_issue",
        "request_redesign": "request_redesign",
        "safety_check": "safety_check"
    }
)

# 添加条件边（主路由）
workflow.add_conditional_edges(
    "standard_check",
    inspection_router,
    {
        "parse_drawings": "parse_drawings",
        "flow_check": "flow_check",
        "quality_check": "quality_check",
        "safety_check": "safety_check",
        "standard_check": "standard_check",
        "generate_report": "generate_report",
        "report_quality_issue": "report_quality_issue",
        "request_redesign": "request_redesign",
        "request_approval": "request_approval",
        "error_handler": "error_handler",
        END: END
    }
)

# 添加普通边
workflow.add_edge("parse_drawings", "flow_check")
workflow.add_edge("flow_check", "quality_check")
workflow.add_edge("safety_check", "standard_check")
workflow.add_edge("generate_report", END)
workflow.add_edge("request_redesign", END)
workflow.add_edge("request_approval", END)
workflow.add_edge("error_handler", END)
```

---

## 循环和递归

### 1. 循环修复问题

```python
def issue_fix_loop_router(state: InspectionState) -> str:
    """
    问题修复循环路由
    循环执行直到所有问题修复
    """
    pending_issues = state.get("pending_fixes", [])

    # 所有问题已修复
    if not pending_issues:
        return "generate_report"

    # 还有待修复的问题
    return "fix_issue"

# 添加循环节点
workflow.add_node("fix_issue", fix_issue_node)

# 添加循环边
workflow.add_conditional_edges(
    "fix_issue",
    issue_fix_loop_router,
    {
        "fix_issue": "fix_issue",  # 继续修复
        "generate_report": "generate_report"  # 生成报告
    }
)
```

### 2. 递归审图

```python
def recursive_inspection_router(state: InspectionState) -> str:
    """
    递归审图路由
    如果重新设计后需要重新审图
    """
    # 检查是否需要重新审图
    if state.get("needs_reinspection"):
        # 重置审图状态
        state["current_step"] = "parsed"
        state["needs_reinspection"] = False
        return "flow_check"

    return "generate_report"
```

---

## 并行执行

### 1. 并行检查节点

```python
import asyncio
from typing import List, Dict

async def parallel_check_node(state: InspectionState) -> InspectionState:
    """
    并行检查节点
    同时执行多个检查任务
    """

    drawing_data = state["parsed_drawings"]

    # 并行执行多个检查
    tasks = [
        execute_flow_check(drawing_data),
        execute_quality_check(drawing_data),
        execute_safety_check(drawing_data),
        execute_standard_check(drawing_data)
    ]

    results = await asyncio.gather(*tasks, return_exceptions=True)

    # 处理结果
    state["flow_check_result"] = results[0] if not isinstance(results[0], Exception) else None
    state["quality_check_result"] = results[1] if not isinstance(results[1], Exception) else None
    state["safety_check_result"] = results[2] if not isinstance(results[2], Exception) else None
    state["standard_check_result"] = results[3] if not isinstance(results[3], Exception) else None

    # 更新当前步骤
    state["current_step"] = "parallel_checked"

    return state
```

### 2. Send API（动态分支）

```python
from langgraph.graph import Send

def assign_quality_checkers(state: InspectionState) -> List[Send]:
    """
    分配质量检查任务
    根据构件类型分配给不同的检查器
    """
    components = state["parsed_drawings"].get("components", [])

    sends = []

    for component in components:
        component_type = component.get("type")

        if component_type == "column":
            sends.append(Send("check_column", {
                "component": component,
                "state": state
            }))
        elif component_type == "beam":
            sends.append(Send("check_beam", {
                "component": component,
                "state": state
            }))
        elif component_type == "slab":
            sends.append(Send("check_slab", {
                "component": component,
                "state": state
            }))

    return sends
```

---

## 持久化和记忆

### 1. 状态持久化

```python
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.postgres import PostgresSaver

# 内存持久化（开发环境）
memory = MemorySaver()

# PostgreSQL持久化（生产环境）
postgres_saver = PostgresSaver.from_conn_string(
    "postgresql://user:password@localhost/construction"
)

# 编译工作流时添加持久化
app = workflow.compile(checkpointer=postgres_saver)

# 使用线程ID作为会话ID
config = {"configurable": {"thread_id": "inspection_001"}}

# 执行工作流（带持久化）
result = app.invoke(initial_state, config=config)

# 继续执行（从持久化的状态恢复）
result = app.invoke(None, config=config)
```

### 2. 记忆机制

```python
from langchain_core.messages import HumanMessage, AIMessage

def add_memory_node(state: InspectionState) -> InspectionState:
    """添加记忆节点"""
    # 添加用户消息
    state["messages"].append(
        HumanMessage(content="请检查图纸质量")
    )

    # 添加AI消息
    state["messages"].append(
        AIMessage(content="已检查图纸，发现3个质量问题")
    )

    return state
```

---

## 复杂工作流示例

### 1. 智能审图复杂工作流

```python
from langgraph.graph import StateGraph, END
from typing import List, Optional

def create_inspection_workflow():
    """创建智能审图复杂工作流"""

    # 1. 定义状态
    class InspectionState(TypedDict):
        inspection_id: str
        drawing_files: List[str]
        parsed_drawings: dict
        flow_check_result: Optional[dict]
        quality_check_result: Optional[dict]
        safety_check_result: Optional[dict]
        standard_check_result: Optional[dict]
        issues: List[dict]
        needs_redesign: bool
        needs_approval: bool
        final_report: Optional[str]
        status: str
        current_step: str
        messages: Annotated[List, add_messages]

    # 2. 定义路由函数
    def inspection_router(state: InspectionState) -> str:
        if state.get("status") == "error":
            return "error_handler"
        if state.get("status") == "completed":
            return END
        if state.get("needs_redesign"):
            return "request_redesign"

        step = state.get("current_step", "init")

        step_map = {
            "init": "parse_drawings",
            "parsed": "flow_check",
            "flow_checked": "quality_check",
            "quality_checked": "safety_check",
            "safety_checked": "standard_check",
            "standard_checked": "generate_report"
        }

        return step_map.get(step, END)

    # 3. 定义节点函数
    def parse_drawings_node(state: InspectionState) -> InspectionState:
        # 解析图纸
        state["parsed_drawings"] = parse_drawings(state["drawing_files"])
        state["current_step"] = "parsed"
        return state

    def flow_check_node(state: InspectionState) -> InspectionState:
        # 流程检查
        state["flow_check_result"] = check_flow(state["parsed_drawings"])
        state["current_step"] = "flow_checked"
        return state

    def quality_check_node(state: InspectionState) -> InspectionState:
        # 质量检查
        state["quality_check_result"] = check_quality(state["parsed_drawings"])
        state["current_step"] = "quality_checked"

        # 检查是否需要重新设计
        critical_issues = [i for i in state["issues"]
                           if i.get("severity") == "critical"]
        state["needs_redesign"] = len(critical_issues) > 0

        return state

    def safety_check_node(state: InspectionState) -> InspectionState:
        # 安全检查
        state["safety_check_result"] = check_safety(state["parsed_drawings"])
        state["current_step"] = "safety_checked"
        return state

    def standard_check_node(state: InspectionState) -> InspectionState:
        # 规范检查
        state["standard_check_result"] = check_standard(state["parsed_drawings"])
        state["current_step"] = "standard_checked"

        # 检查是否需要审批
        major_issues = [i for i in state["issues"]
                       if i.get("severity") == "major"]
        state["needs_approval"] = len(major_issues) > 0

        return state

    def generate_report_node(state: InspectionState) -> InspectionState:
        # 生成报告
        state["final_report"] = generate_report(state)
        state["status"] = "completed"
        return state

    def request_redesign_node(state: InspectionState) -> InspectionState:
        # 请求重新设计
        state["status"] = "error"
        state["messages"].append(
            AIMessage(content="图纸存在严重问题，需要重新设计")
        )
        return state

    def error_handler_node(state: InspectionState) -> InspectionState:
        # 错误处理
        state["status"] = "error"
        return state

    # 4. 创建工作流
    workflow = StateGraph(InspectionState)

    # 5. 添加节点
    nodes = [
        ("parse_drawings", parse_drawings_node),
        ("flow_check", flow_check_node),
        ("quality_check", quality_check_node),
        ("safety_check", safety_check_node),
        ("standard_check", standard_check_node),
        ("generate_report", generate_report_node),
        ("request_redesign", request_redesign_node),
        ("error_handler", error_handler_node)
    ]

    for name, func in nodes:
        workflow.add_node(name, func)

    # 6. 设置入口点和边
    workflow.set_entry_point("parse_drawings")

    # 添加普通边
    workflow.add_edge("parse_drawings", "flow_check")
    workflow.add_edge("flow_check", "quality_check")
    workflow.add_edge("safety_check", "standard_check")
    workflow.add_edge("generate_report", END)
    workflow.add_edge("request_redesign", END)
    workflow.add_edge("error_handler", END)

    # 添加条件边
    workflow.add_conditional_edges(
        "quality_check",
        lambda state: "request_redesign" if state.get("needs_redesign") else "safety_check",
        {
            "request_redesign": "request_redesign",
            "safety_check": "safety_check"
        }
    )

    workflow.add_conditional_edges(
        "standard_check",
        inspection_router,
        {
            "generate_report": "generate_report",
            "request_redesign": "request_redesign",
            "error_handler": "error_handler",
            END: END
        }
    )

    # 7. 编译工作流
    from langgraph.checkpoint.memory import MemorySaver
    memory = MemorySaver()
    app = workflow.compile(checkpointer=memory)

    return app
```

### 2. Mermaid图表示例

```mermaid
graph TD
    A[解析图纸] --> B[流程检查]
    B --> C{质量检查}
    C -->|通过| D[安全检查]
    C -->|严重问题| G[请求重新设计]
    D --> E[规范检查]
    E --> F{主路由}
    F -->|需要重新设计| G
    F -->|已完成| H[生成报告]
    F -->|错误| I[错误处理]
    G --> J[结束]
    H --> J
    I --> J
```

---

## 附录

### A. 工作流配置文件

`config/workflows/complex_workflows.yaml`:
```yaml
complex_workflows:
  intelligent_inspection:
    name: 智能审图工作流
    type: state_graph
    features:
      - 条件分支
      - 循环执行
      - 持久化
      - 记忆
    nodes:
      - name: parse_drawings
        type: parser
      - name: flow_check
        type: checker
      - name: quality_check
        type: checker
      - name: safety_check
        type: checker
      - name: standard_check
        type: checker
      - name: generate_report
        type: generator
    conditional_edges:
      - from: quality_check
        router: quality_check_router
        routes:
          - condition: needs_redesign
            to: request_redesign
          - default: safety_check

  iterative_fix:
    name: 迭代修复工作流
    type: state_graph
    features:
      - 循环执行
      - 条件分支
    nodes:
      - name: identify_issues
        type: analyzer
      - name: fix_issue
        type: fixer
      - name: verify_fix
        type: validator
    loop:
      from: verify_fix
      router: issue_fix_loop_router
      routes:
        - condition: has_pending_issues
          to: fix_issue
        - default: END
```

### B. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
