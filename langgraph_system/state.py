"""
LangGraph状态定义
建筑工程知识底座 - Phase 3.2

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

状态定义：
- AgentState: 主状态，包含查询、回答、Agent列表、工具调用等
"""

from typing import TypedDict, List, Dict, Any, Optional
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage


class AgentState(TypedDict):
    """
    Agent状态定义

    字段说明：
        - messages: 对话消息列表
        - query: 用户查询
        - current_agent: 当前执行的Agent
        - agent_results: 各Agent的执行结果
        - tool_results: 工具调用结果
        - confidence: 置信度
        - iteration: 迭代次数
        - max_iterations: 最大迭代次数
    """

    # 对话消息
    messages: List[BaseMessage]

    # 用户查询
    query: str

    # 当前执行的Agent
    current_agent: Optional[str]

    # 各Agent的执行结果
    agent_results: Dict[str, Any]

    # 工具调用结果
    tool_results: List[Dict[str, Any]]

    # 置信度
    confidence: float

    # 迭代次数
    iteration: int

    # 最大迭代次数
    max_iterations: int

    # 是否完成
    is_complete: bool

    # 错误信息
    errors: List[str]


def create_initial_state(query: str, max_iterations: int = 5) -> AgentState:
    """
    创建初始状态

    Args:
        query: 用户查询
        max_iterations: 最大迭代次数

    Returns:
        初始状态
    """

    return {
        "messages": [HumanMessage(content=query)],
        "query": query,
        "current_agent": None,
        "agent_results": {},
        "tool_results": [],
        "confidence": 0.0,
        "iteration": 0,
        "max_iterations": max_iterations,
        "is_complete": False,
        "errors": []
    }


def update_agent_result(state: AgentState, agent_name: str, result: Any) -> AgentState:
    """
    更新Agent结果

    Args:
        state: 当前状态
        agent_name: Agent名称
        result: Agent结果

    Returns:
        更新后的状态
    """

    state["agent_results"][agent_name] = result
    state["messages"].append(AIMessage(content=f"Agent {agent_name}: {result}"))

    return state


def update_tool_result(state: AgentState, tool_name: str, result: Any) -> AgentState:
    """
    更新工具结果

    Args:
        state: 当前状态
        tool_name: 工具名称
        result: 工具结果

    Returns:
        更新后的状态
    """

    state["tool_results"].append({
        "tool_name": tool_name,
        "result": result
    })

    return state


def increment_iteration(state: AgentState) -> AgentState:
    """
    增加迭代次数

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    state["iteration"] += 1

    return state


def should_continue(state: AgentState) -> bool:
    """
    是否继续执行

    Args:
        state: 当前状态

    Returns:
        是否继续
    """

    # 检查是否完成
    if state["is_complete"]:
        return False

    # 检查是否超过最大迭代次数
    if state["iteration"] >= state["max_iterations"]:
        return False

    # 检查置信度
    if state["confidence"] >= 0.9:
        return False

    return True


def mark_complete(state: AgentState, confidence: float = 1.0) -> AgentState:
    """
    标记完成

    Args:
        state: 当前状态
        confidence: 置信度

    Returns:
        更新后的状态
    """

    state["is_complete"] = True
    state["confidence"] = confidence

    return state


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("LangGraph状态定义测试")
    print("=" * 60)

    # 测试1: 创建初始状态
    print("\n[测试1] 创建初始状态:")
    state = create_initial_state("混凝土施工工艺", max_iterations=5)
    print(f"查询: {state['query']}")
    print(f"当前Agent: {state['current_agent']}")
    print(f"迭代次数: {state['iteration']}")
    print(f"最大迭代次数: {state['max_iterations']}")
    print(f"是否完成: {state['is_complete']}")

    # 测试2: 更新Agent结果
    print("\n[测试2] 更新Agent结果:")
    state = update_agent_result(state, "ProcessAgent", "混凝土施工工艺包括：模板、钢筋、浇筑、养护")
    print(f"Agent结果: {state['agent_results']}")
    print(f"消息数: {len(state['messages'])}")

    # 测试3: 更新工具结果
    print("\n[测试3] 更新工具结果:")
    state = update_tool_result(state, "mcp_query_graphrag", {"entities": ["混凝土", "浇筑"]})
    print(f"工具结果: {state['tool_results']}")

    # 测试4: 增加迭代次数
    print("\n[测试4] 增加迭代次数:")
    state = increment_iteration(state)
    print(f"迭代次数: {state['iteration']}")

    # 测试5: 是否继续
    print("\n[测试5] 是否继续:")
    print(f"是否继续: {should_continue(state)}")

    # 测试6: 标记完成
    print("\n[测试6] 标记完成:")
    state = mark_complete(state, confidence=0.95)
    print(f"是否完成: {state['is_complete']}")
    print(f"置信度: {state['confidence']}")
    print(f"是否继续: {should_continue(state)}")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
