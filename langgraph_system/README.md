# LangGraph系统 - 使用说明

**建筑工程知识底座 - Phase 3.2**

**Version**: 1.0
**Date**: 2026-03-15
**Author**: 三德子 🐈

---

## 📋 简介

LangGraph系统是基于LangGraph框架的多Agent协作系统，支持：
- Agent图结构
- 条件路由
- 循环逻辑（多轮对话）
- 检索增强生成（GraphRAG）
- 状态管理

---

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install langgraph langchain langchain-openai
```

### 2. 基本使用

#### 单次查询

```python
from langgraph_system import ConstructionLangGraph

# 创建系统
graph_system = ConstructionLangGraph(
    circular=True,           # 支持循环
    max_iterations=5         # 最大迭代次数
)

# 查询
result = graph_system.query("混凝土施工工艺")

# 获取结果
summary = graph_system.get_result_summary(result)
print(summary)
```

#### 交互模式

```bash
python langgraph_system/main.py --interactive
```

#### 命令行查询

```bash
python langgraph_system/main.py --query "混凝土施工工艺"
```

---

## 📋 系统架构

### 节点（8个Agent）

| 节点 | 功能 | 工具 |
|------|------|------|
| ProjectAgent | 项目管理 | mcp_query_ontology, mcp_search_terms |
| ProcessAgent | 施工流程 | mcp_query_graphrag, mcp_multimodal_analyze |
| MaterialAgent | 材料管理 | mcp_query_nbsc, mcp_search_nbsc |
| QualityAgent | 质量检测 | mcp_query_graphrag, mcp_ocr_image |
| SafetyAgent | 安全管理 | mcp_query_graphrag, mcp_multimodal_analyze |
| CostAgent | 成本控制 | mcp_query_nbsc, mcp_search_nbsc |
| StandardAgent | 规范查询 | mcp_query_ontology, mcp_search_terms |
| DocumentAgent | 文档管理 | mcp_ocr_image, mcp_query_graphrag |

### 图类型

1. **简单图**: 线性执行，不支持循环
2. **循环图**: 支持多轮对话，Agent之间可以循环调用

### 状态（AgentState）

```python
{
    "messages": List[BaseMessage],      # 对话消息
    "query": str,                       # 用户查询
    "current_agent": Optional[str],     # 当前Agent
    "agent_results": Dict[str, Any],    # Agent结果
    "tool_results": List[Dict],         # 工具结果
    "confidence": float,                # 置信度
    "iteration": int,                   # 迭代次数
    "max_iterations": int,              # 最大迭代次数
    "is_complete": bool,                # 是否完成
    "errors": List[str]                 # 错误信息
}
```

---

## 🔧 配置选项

### 创建系统

```python
# 循环图（支持多轮对话）
graph_system = ConstructionLangGraph(
    circular=True,
    max_iterations=5
)

# 简单图（不支持循环）
graph_system = ConstructionLangGraph(
    circular=False,
    max_iterations=3
)
```

### 查询配置

```python
# 基本查询
result = graph_system.query("混凝土施工工艺")

# 带配置的查询
result = graph_system.query(
    "混凝土施工工艺",
    config={"configurable": {"thread_id": "session-1"}}
)
```

---

## 📊 示例查询

### 示例1: 施工流程

```python
result = graph_system.query("混凝土施工工艺")
# -> ProcessAgent
```

### 示例2: 材料价格

```python
result = graph_system.query("混凝土材料价格")
# -> MaterialAgent
```

### 示例3: 质量检测

```python
result = graph_system.query("混凝土质量检测方法")
# -> QualityAgent
```

### 示例4: 安全管理

```python
result = graph_system.query("脚手架安全检查")
# -> SafetyAgent
```

---

## 🎯 路由规则

系统根据关键词自动路由到合适的Agent：

| 关键词 | 目标Agent |
|--------|----------|
| 项目、进度、风险、资源 | ProjectAgent |
| 施工、工艺、流程、浇筑、绑扎 | ProcessAgent |
| 材料、混凝土、钢筋、价格、供应商 | MaterialAgent |
| 质量、检测、验收、缺陷、裂缝 | QualityAgent |
| 安全、隐患、防护、应急、脚手架 | SafetyAgent |
| 成本、造价、预算、费用、投资 | CostAgent |
| 规范、标准、GB、合规 | StandardAgent |
| 文档、报告、归档、检索 | DocumentAgent |

---

## 📋 API文档

### ConstructionLangGraph

```python
class ConstructionLangGraph:
    """LangGraph建筑工程知识图谱系统"""

    def __init__(self, circular: bool = True, max_iterations: int = 5):
        """初始化"""

    def query(self, query: str, config: Dict[str, Any] = None) -> Dict[str, Any]:
        """查询"""

    def get_result_summary(self, result: Dict[str, Any]) -> str:
        """获取结果摘要"""
```

---

## 🧪 测试

### 运行所有测试

```bash
# 测试状态定义
python langgraph_system/state.py

# 测试节点定义
python langgraph_system/nodes.py

# 测试图定义
python langgraph_system/graph.py

# 运行主程序（演示）
python langgraph_system/main.py
```

---

## 📋 文件结构

```
langgraph_system/
├── __init__.py          # 包初始化
├── state.py             # 状态定义
├── nodes.py             # 节点定义
├── graph.py             # 图定义
├── main.py              # 主程序
└── README.md            # 使用说明
```

---

## 🎯 下一步

- [ ] 集成GraphRAG（知识图谱检索）
- [ ] 实现Agent间通信（ACP协议）
- [ ] 优化条件路由逻辑
- [ ] 添加更多Agent
- [ ] 实现生成式UI

---

## 📋 参考资料

- [LangGraph文档](https://langchain-ai.github.io/langgraph/)
- [LangChain文档](https://python.langchain.com/)
- [项目规划](../PROJECT_PLAN_V2.md)
- [Phase 3进度](../PHASE3_PROGRESS.md)

---

**文档版本**: 1.0
**创建时间**: 2026-03-15
**状态**: 🟢 正常
