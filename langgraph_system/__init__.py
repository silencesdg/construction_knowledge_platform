"""
LangGraph系统 - 建筑工程知识底座
基于LangGraph框架的多Agent协作系统

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

Description:
基于LangGraph框架的多Agent协作系统，支持：
- Agent图结构
- 条件路由
- 循环逻辑
- 检索增强生成（GraphRAG）
- 状态管理

使用方式:
    >>> from langgraph_system import create_graph
    >>> graph = create_graph()
    >>> result = graph.invoke({"query": "混凝土施工工艺"})
"""

__version__ = "1.0"
__author__ = "三德子 🐈"
__description__ = "基于LangGraph的建筑工程多Agent协作系统"

# 延迟导入，避免循环导入
__all__ = [
    # 图
    "create_graph",
    "ConstructionGraph",
    # 状态
    "AgentState",
    # 节点
    "ALL_NODES",
    # 条件边
    "route_to_agent",
    "should_continue",
    # 工具
    "get_graph_stats",
    "visualize_graph"
]
