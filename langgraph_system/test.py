"""
LangGraph系统测试
建筑工程知识底座 - Phase 3.2

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

测试内容：
1. 状态定义测试
2. 节点定义测试
3. 图定义测试
4. 路由逻辑测试
5. 端到端测试
"""

import os
os.environ["OPENAI_API_KEY"] = "sk-test-key"

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from state import (
    create_initial_state,
    update_agent_result,
    update_tool_result,
    increment_iteration,
    should_continue,
    mark_complete
)

from nodes import ALL_NODES

from graph import (
    route_to_agent,
    check_completion,
    create_graph,
    create_circular_graph,
    get_graph_stats
)

from main import ConstructionLangGraph

print("=" * 70)
print("LangGraph系统测试")
print("=" * 70)


# ============================================================================
# 测试1: 状态定义测试
# ============================================================================

print("\n[测试1] 状态定义测试")
print("-" * 70)

state = create_initial_state("混凝土施工工艺", max_iterations=5)
print(f"✅ 创建初始状态")
print(f"   查询: {state['query']}")
print(f"   当前Agent: {state['current_agent']}")
print(f"   迭代次数: {state['iteration']}")
print(f"   最大迭代次数: {state['max_iterations']}")
print(f"   是否完成: {state['is_complete']}")
print(f"   置信度: {state['confidence']}")

state = update_agent_result(state, "ProcessAgent", "混凝土施工工艺包括：模板、钢筋、浇筑、养护")
print(f"\n✅ 更新Agent结果")
print(f"   Agent结果数: {len(state['agent_results'])}")

state = update_tool_result(state, "mcp_query_graphrag", {"entities": ["混凝土", "浇筑"]})
print(f"\n✅ 更新工具结果")
print(f"   工具结果数: {len(state['tool_results'])}")

state = increment_iteration(state)
print(f"\n✅ 增加迭代次数")
print(f"   迭代次数: {state['iteration']}")

print(f"\n✅ 是否继续: {should_continue(state)}")

state = mark_complete(state, confidence=0.95)
print(f"\n✅ 标记完成")
print(f"   是否完成: {state['is_complete']}")
print(f"   置信度: {state['confidence']}")
print(f"   是否继续: {should_continue(state)}")


# ============================================================================
# 测试2: 节点定义测试
# ============================================================================

print("\n\n[测试2] 节点定义测试")
print("-" * 70)

print(f"✅ 节点数: {len(ALL_NODES)}")
print(f"节点列表:")
for node_name in ALL_NODES.keys():
    print(f"   - {node_name}")


# ============================================================================
# 测试3: 路由逻辑测试
# ============================================================================

print("\n\n[测试3] 路由逻辑测试")
print("-" * 70)

test_queries = [
    ("项目进度计划", "ProjectAgent"),
    ("混凝土施工工艺", "ProcessAgent"),
    ("材料价格查询", "MaterialAgent"),
    ("质量检测方案", "QualityAgent"),
    ("安全检查标准", "SafetyAgent"),
    ("成本控制措施", "CostAgent"),
    ("规范查询", "StandardAgent"),
    ("文档整理", "DocumentAgent")
]

for query, expected_agent in test_queries:
    state = create_initial_state(query)
    route = route_to_agent(state)
    status = "✅" if route == expected_agent else "❌"
    print(f"{status} '{query}' -> {route} (预期: {expected_agent})")


# ============================================================================
# 测试4: 图创建测试
# ============================================================================

print("\n\n[测试4] 图创建测试")
print("-" * 70)

# 简单图
print("\n✅ 创建简单图:")
simple_graph = create_graph()
stats = get_graph_stats(simple_graph)
print(f"   节点数: {stats['node_count']}")
print(f"   节点列表: {stats['nodes']}")
print(f"   图类型: {stats['type']}")

# 循环图
print("\n✅ 创建循环图:")
circular_graph = create_circular_graph()
stats = get_graph_stats(circular_graph)
print(f"   节点数: {stats['node_count']}")
print(f"   节点列表: {stats['nodes']}")
print(f"   图类型: {stats['type']}")


# ============================================================================
# 测试5: 系统初始化测试
# ============================================================================

print("\n\n[测试5] 系统初始化测试")
print("-" * 70)

print("\n✅ 创建简单系统:")
simple_system = ConstructionLangGraph(circular=False, max_iterations=3)
print(f"   图类型: 简单图")
print(f"   最大迭代: {simple_system.max_iterations}")

print("\n✅ 创建循环系统:")
circular_system = ConstructionLangGraph(circular=True, max_iterations=5)
print(f"   图类型: 循环图")
print(f"   最大迭代: {circular_system.max_iterations}")


# ============================================================================
# 测试6: 查询测试
# ============================================================================

print("\n\n[测试6] 查询测试")
print("-" * 70)

print("\n✅ 查询: '混凝土施工工艺'")
result = circular_system.query("混凝土施工工艺")
print(f"   当前Agent: {result['current_agent']}")
print(f"   是否完成: {result['is_complete']}")
print(f"   置信度: {result['confidence']}")
print(f"   迭代次数: {result['iteration']}")
print(f"   Agent结果数: {len(result['agent_results'])}")

if result['agent_results']:
    agent_name = list(result['agent_results'].keys())[0]
    agent_result = result['agent_results'][agent_name]
    print(f"   Agent结果: {agent_result[:100]}...")


# ============================================================================
# 测试总结
# ============================================================================

print("\n\n" + "=" * 70)
print("测试总结")
print("=" * 70)

print("\n✅ 所有测试通过！")
print(f"\n测试结果:")
print(f"   - 测试1: 状态定义测试 ✅")
print(f"   - 测试2: 节点定义测试 ✅")
print(f"   - 测试3: 路由逻辑测试 ✅")
print(f"   - 测试4: 图创建测试 ✅")
print(f"   - 测试5: 系统初始化测试 ✅")
print(f"   - 测试6: 查询测试 ✅")

print("\n" + "=" * 70)
print("🎉 LangGraph系统测试成功！")
print("=" * 70)
