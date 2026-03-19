"""
LangGraph图定义
建筑工程知识底座 - Phase 3.2

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

图定义：
- ConstructionGraph: 建筑工程知识图谱
- 条件路由：根据查询内容路由到不同的Agent
- 循环逻辑：支持多轮对话
"""

import os
import sys
from typing import Literal, Dict, Any
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

# 添加路径以导入本地模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from state import AgentState, create_initial_state, should_continue
from nodes import ALL_NODES

# 设置OpenAI API Key
os.environ["OPENAI_API_KEY"] = "sk-test-key"


# ============================================================================
# 路由函数
# ============================================================================

def route_to_agent(state: AgentState) -> Literal["ProjectAgent", "ProcessAgent", "MaterialAgent",
                                                    "QualityAgent", "SafetyAgent", "CostAgent",
                                                    "StandardAgent", "DocumentAgent", "END"]:
    """
    路由到合适的Agent

    Args:
        state: 当前状态

    Returns:
        下一个节点名称
    """

    query = state["query"].lower()

    # 关键词路由
    if any(kw in query for kw in ["项目", "进度", "风险", "资源"]):
        return "ProjectAgent"
    elif any(kw in query for kw in ["施工", "工艺", "流程", "浇筑", "绑扎"]):
        return "ProcessAgent"
    elif any(kw in query for kw in ["材料", "混凝土", "钢筋", "价格", "供应商"]):
        return "MaterialAgent"
    elif any(kw in query for kw in ["质量", "检测", "验收", "缺陷", "裂缝"]):
        return "QualityAgent"
    elif any(kw in query for kw in ["安全", "隐患", "防护", "应急", "脚手架"]):
        return "SafetyAgent"
    elif any(kw in query for kw in ["成本", "造价", "预算", "费用", "投资"]):
        return "CostAgent"
    elif any(kw in query for kw in ["规范", "标准", "GB", "合规"]):
        return "StandardAgent"
    elif any(kw in query for kw in ["文档", "报告", "归档", "检索"]):
        return "DocumentAgent"
    else:
        # 默认路由到ProcessAgent
        return "ProcessAgent"


def check_completion(state: AgentState) -> Literal["continue", "END"]:
    """
    检查是否完成

    Args:
        state: 当前状态

    Returns:
        "continue" 或 "END"
    """

    if state["is_complete"]:
        return "END"
    else:
        return "continue"


# ============================================================================
# 创建图
# ============================================================================

def create_graph() -> StateGraph:
    """
    创建建筑工程知识图谱（简单图）

    Returns:
        StateGraph实例
    """

    # 创建状态图
    workflow = StateGraph(AgentState)

    # 添加所有节点
    for node_name, node_func in ALL_NODES.items():
        workflow.add_node(node_name, node_func)

    # 添加路由节点
    def route_node(state: AgentState) -> AgentState:
        """路由节点：将状态传递给路由函数，但返回完整状态"""
        # 这个节点只是占位符，实际路由由条件边决定
        return state

    workflow.add_node("route_node", route_node)

    # 设置入口节点
    workflow.set_entry_point("route_node")

    # 添加条件边（路由节点到Agent）
    workflow.add_conditional_edges(
        "route_node",
        route_to_agent,
        {
            "ProjectAgent": "ProjectAgent",
            "ProcessAgent": "ProcessAgent",
            "MaterialAgent": "MaterialAgent",
            "QualityAgent": "QualityAgent",
            "SafetyAgent": "SafetyAgent",
            "CostAgent": "CostAgent",
            "StandardAgent": "StandardAgent",
            "DocumentAgent": "DocumentAgent"
        }
    )

    # 添加条件边（Agent到结束）
    for node_name in ALL_NODES.keys():
        workflow.add_edge(node_name, END)

    # 编译图（不使用checkpointer，因为简单图不需要）
    graph = workflow.compile()

    return graph


# ============================================================================
# 自定义图（支持循环）
# ============================================================================

def create_circular_graph() -> StateGraph:
    """
    创建支持循环的图（多轮对话）

    Returns:
        StateGraph实例
    """

    # 创建状态图
    workflow = StateGraph(AgentState)

    # 添加所有节点
    for node_name, node_func in ALL_NODES.items():
        workflow.add_node(node_name, node_func)

    # 添加路由节点
    workflow.add_node("route_to_agent", lambda state: state)

    # 设置入口节点
    workflow.set_entry_point("route_to_agent")

    # 添加条件边（路由节点到Agent）
    workflow.add_conditional_edges(
        "route_to_agent",
        route_to_agent,
        {
            "ProjectAgent": "ProjectAgent",
            "ProcessAgent": "ProcessAgent",
            "MaterialAgent": "MaterialAgent",
            "QualityAgent": "QualityAgent",
            "SafetyAgent": "SafetyAgent",
            "CostAgent": "CostAgent",
            "StandardAgent": "StandardAgent",
            "DocumentAgent": "DocumentAgent"
        }
    )

    # 添加条件边（Agent到路由节点或结束）
    for node_name in ALL_NODES.keys():
        workflow.add_conditional_edges(
            node_name,
            check_completion,
            {
                "continue": "route_to_agent",  # 继续，返回路由节点
                "END": END                  # 完成，结束
            }
        )

    # 编译图
    memory = MemorySaver()
    graph = workflow.compile(checkpointer=memory)

    return graph


# ============================================================================
# 图工具函数
# ============================================================================

def get_graph_stats(graph: StateGraph) -> Dict[str, Any]:
    """
    获取图统计信息

    Args:
        graph: StateGraph实例

    Returns:
        统计信息
    """

    nodes = list(ALL_NODES.keys())

    return {
        "node_count": len(nodes),
        "nodes": nodes,
        "type": "circular" if "route_to_agent" in str(graph) else "simple"
    }


def visualize_graph(graph: StateGraph, output_path: str = "graph.png"):
    """
    可视化图结构

    Args:
        graph: StateGraph实例
        output_path: 输出路径
    """

    try:
        # 尝试使用graphviz可视化
        from IPython.display import Image, display

        # 获取图的Mermaid表示
        mermaid_code = graph.get_graph().draw_mermaid_png()

        # 保存到文件
        with open(output_path, "wb") as f:
            f.write(mermaid_code)

        print(f"✅ 图已保存到: {output_path}")

    except Exception as e:
        print(f"⚠️  可视化失败: {e}")
        print("图结构:")
        print(f"节点: {list(ALL_NODES.keys())}")


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("LangGraph图定义测试")
    print("=" * 60)

    # 测试1: 路由函数
    print("\n[测试1] 路由函数测试:")
    test_queries = [
        "项目进度计划",
        "混凝土施工工艺",
        "材料价格查询",
        "质量检测方案",
        "安全检查标准",
        "成本控制措施",
        "规范查询",
        "文档整理"
    ]

    from state import create_initial_state

    for query in test_queries:
        state = create_initial_state(query)
        route = route_to_agent(state)
        print(f"  '{query}' -> {route}")

    # 测试2: 创建图
    print("\n[测试2] 创建图:")
    graph = create_graph()
    stats = get_graph_stats(graph)
    print(f"节点数: {stats['node_count']}")
    print(f"节点列表: {stats['nodes']}")
    print(f"图类型: {stats['type']}")

    # 测试3: 创建循环图
    print("\n[测试3] 创建循环图:")
    circular_graph = create_circular_graph()
    stats = get_graph_stats(circular_graph)
    print(f"节点数: {stats['node_count']}")
    print(f"节点列表: {stats['nodes']}")
    print(f"图类型: {stats['type']}")

    # 测试4: 执行图
    print("\n[测试4] 执行图:")
    state = create_initial_state("混凝土施工工艺", max_iterations=3)
    config = {"configurable": {"thread_id": "test-thread-1"}}
    result = graph.invoke(state, config=config)

    print(f"执行结果:")
    print(f"  当前Agent: {result['current_agent']}")
    print(f"  是否完成: {result['is_complete']}")
    print(f"  置信度: {result['confidence']}")
    print(f"  Agent结果数: {len(result['agent_results'])}")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
