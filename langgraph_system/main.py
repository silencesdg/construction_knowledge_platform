"""
LangGraph系统主程序
建筑工程知识底座 - Phase 3.2

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

使用方式:
    >>> python main.py --query "混凝土施工工艺"
    >>> python main.py --interactive
"""

import os
import sys
import argparse
from typing import Dict, Any

# 设置OpenAI API Key
os.environ["OPENAI_API_KEY"] = "sk-test-key"

from state import create_initial_state
from graph import create_graph, create_circular_graph, get_graph_stats, visualize_graph
from nodes import ALL_NODES


class ConstructionLangGraph:
    """
    LangGraph建筑工程知识图谱系统

    使用方式:
        >>> graph_system = ConstructionLangGraph()
        >>> result = graph_system.query("混凝土施工工艺")
    """

    def __init__(self, circular: bool = True, max_iterations: int = 5):
        """
        初始化

        Args:
            circular: 是否使用循环图（支持多轮对话）
            max_iterations: 最大迭代次数
        """

        self.circular = circular
        self.max_iterations = max_iterations

        # 创建图
        if circular:
            self.graph = create_circular_graph()
        else:
            self.graph = create_graph()

        # 获取图统计
        self.stats = get_graph_stats(self.graph)

        print(f"✅ LangGraph系统初始化完成")
        print(f"   图类型: {'循环图' if circular else '简单图'}")
        print(f"   节点数: {self.stats['node_count']}")
        print(f"   最大迭代: {max_iterations}")

    def query(self, query: str, config: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        查询

        Args:
            query: 查询内容
            config: 配置（thread_id等）

        Returns:
            查询结果
        """

        # 创建初始状态
        state = create_initial_state(query, max_iterations=self.max_iterations)

        # 配置
        if config is None:
            config = {"configurable": {"thread_id": "default"}}

        # 执行图
        result = self.graph.invoke(state, config=config)

        return result

    def get_result_summary(self, result: Dict[str, Any]) -> str:
        """
        获取结果摘要

        Args:
            result: 查询结果

        Returns:
            结果摘要
        """

        summary = f"""
查询结果:
--------
查询: {result['query']}
当前Agent: {result['current_agent']}
是否完成: {result['is_complete']}
置信度: {result['confidence']}
迭代次数: {result['iteration']}

Agent结果:
--------
"""

        for agent_name, agent_result in result['agent_results'].items():
            summary += f"\n{agent_name}:\n{agent_result}\n"

        return summary


def main():
    """
    主函数
    """

    parser = argparse.ArgumentParser(description="LangGraph建筑工程知识图谱系统")
    parser.add_argument("--query", type=str, help="查询内容")
    parser.add_argument("--interactive", action="store_true", help="交互模式")
    parser.add_argument("--simple", action="store_true", help="使用简单图（不支持循环）")
    parser.add_argument("--max-iterations", type=int, default=5, help="最大迭代次数")
    parser.add_argument("--visualize", action="store_true", help="可视化图结构")

    args = parser.parse_args()

    # 创建系统
    graph_system = ConstructionLangGraph(
        circular=not args.simple,
        max_iterations=args.max_iterations
    )

    # 可视化
    if args.visualize:
        print("\n[可视化] 生成图结构...")
        visualize_graph(graph_system.graph, "graph_structure.png")

    # 交互模式
    if args.interactive:
        print("\n" + "=" * 60)
        print("LangGraph交互模式")
        print("=" * 60)
        print("输入查询内容，输入 'quit' 退出\n")

        while True:
            query = input("查询> ").strip()

            if query.lower() in ["quit", "exit", "q"]:
                print("👋 再见！")
                break

            if not query:
                continue

            # 查询
            print(f"\n查询: {query}")
            print("-" * 60)

            result = graph_system.query(query)

            # 输出结果
            summary = graph_system.get_result_summary(result)
            print(summary)

            print("=" * 60 + "\n")

    # 单次查询
    elif args.query:
        print(f"\n查询: {args.query}")
        print("-" * 60)

        result = graph_system.query(args.query)

        # 输出结果
        summary = graph_system.get_result_summary(result)
        print(summary)

    else:
        # 演示
        print("\n" + "=" * 60)
        print("LangGraph演示")
        print("=" * 60)

        # 演示查询
        demo_queries = [
            "混凝土施工工艺",
            "材料价格查询",
            "质量检测方案"
        ]

        for query in demo_queries:
            print(f"\n查询: {query}")
            print("-" * 60)

            result = graph_system.query(query)

            print(f"当前Agent: {result['current_agent']}")
            print(f"是否完成: {result['is_complete']}")
            print(f"置信度: {result['confidence']}")

            if result['agent_results']:
                agent_name = list(result['agent_results'].keys())[0]
                agent_result = result['agent_results'][agent_name]
                print(f"Agent结果: {agent_result[:100]}...")

            print("=" * 60)


if __name__ == "__main__":
    main()
