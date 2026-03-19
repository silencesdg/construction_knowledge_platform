"""
LangGraph节点定义
建筑工程知识底座 - Phase 3.2

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

节点定义：
- 每个Agent对应一个节点
- 节点函数接收状态，返回更新后的状态
"""

import os
import sys
from typing import Dict, Any
from langchain_openai import ChatOpenAI

from state import AgentState, update_agent_result, mark_complete

# 设置OpenAI API Key
os.environ["OPENAI_API_KEY"] = "sk-test-key"

# 创建LLM
llm = ChatOpenAI(
    model="deepseek-chat",
    temperature=0.7,
    max_tokens=1000
)

# 导入MCP工具
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mcp_tools_crewai import (
    mcp_query_ontology,
    mcp_search_terms,
    mcp_query_graphrag,
    mcp_graphrag_search,
    mcp_query_nbsc,
    mcp_search_nbsc,
    mcp_ocr_image,
    mcp_multimodal_analyze,
    mcp_llm_generate
)


# ============================================================================
# ProjectAgent节点
# ============================================================================

def project_agent_node(state: AgentState) -> AgentState:
    """
    ProjectAgent节点 - 项目管理Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    ontology_result = mcp_query_ontology.run(query)
    terms_result = mcp_search_terms.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程项目管理专家，请回答以下问题：

问题：{query}

相关信息：
- 本体查询：{ontology_result}
- 术语搜索：{terms_result}

请提供项目规划、进度跟踪、风险管理或资源调配方面的建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "ProjectAgent"
    state = update_agent_result(state, "ProjectAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.85)

    return state


# ============================================================================
# ProcessAgent节点
# ============================================================================

def process_agent_node(state: AgentState) -> AgentState:
    """
    ProcessAgent节点 - 施工流程Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    graphrag_result = mcp_query_graphrag.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程施工流程专家，请回答以下问题：

问题：{query}

相关信息：
- GraphRAG查询：{graphrag_result}

请提供施工流程设计、工艺指导、质量控制或安全管理方面的建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "ProcessAgent"
    state = update_agent_result(state, "ProcessAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.90)

    return state


# ============================================================================
# MaterialAgent节点
# ============================================================================

def material_agent_node(state: AgentState) -> AgentState:
    """
    MaterialAgent节点 - 材料管理Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    nbsc_result = mcp_query_nbsc.run(query, "latest")
    search_result = mcp_search_nbsc.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程材料管理专家，请回答以下问题：

问题：{query}

相关信息：
- 国家统计局查询：{nbsc_result}
- 国家统计局搜索：{search_result}

请提供材料选型、价格查询、供应商管理或库存管理方面的建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "MaterialAgent"
    state = update_agent_result(state, "MaterialAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.85)

    return state


# ============================================================================
# QualityAgent节点
# ============================================================================

def quality_agent_node(state: AgentState) -> AgentState:
    """
    QualityAgent节点 - 质量检测Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    graphrag_result = mcp_query_graphrag.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程质量检测专家，请回答以下问题：

问题：{query}

相关信息：
- GraphRAG查询：{graphrag_result}

请提供质量检查、缺陷识别、验收管理或报告生成方面的建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "QualityAgent"
    state = update_agent_result(state, "QualityAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.90)

    return state


# ============================================================================
# SafetyAgent节点
# ============================================================================

def safety_agent_node(state: AgentState) -> AgentState:
    """
    SafetyAgent节点 - 安全管理Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    graphrag_result = mcp_query_graphrag.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程安全管理专家，请回答以下问题：

问题：{query}

相关信息：
- GraphRAG查询：{graphrag_result}

请提供安全评估、隐患识别、预防措施或应急管理方面的建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "SafetyAgent"
    state = update_agent_result(state, "SafetyAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.90)

    return state


# ============================================================================
# CostAgent节点
# ============================================================================

def cost_agent_node(state: AgentState) -> AgentState:
    """
    CostAgent节点 - 成本控制Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    nbsc_result = mcp_query_nbsc.run(query, "latest")
    search_result = mcp_search_nbsc.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程成本控制专家，请回答以下问题：

问题：{query}

相关信息：
- 国家统计局查询：{nbsc_result}
- 国家统计局搜索：{search_result}

请提供成本估算、预算管理、造价分析或优化建议。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "CostAgent"
    state = update_agent_result(state, "CostAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.85)

    return state


# ============================================================================
# StandardAgent节点
# ============================================================================

def standard_agent_node(state: AgentState) -> AgentState:
    """
    StandardAgent节点 - 规范查询Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    ontology_result = mcp_query_ontology.run(query)
    terms_result = mcp_search_terms.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程规范专家，请回答以下问题：

问题：{query}

相关信息：
- 本体查询：{ontology_result}
- 术语搜索：{terms_result}

请提供规范查询、标准解读、合规检查或更新提醒。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "StandardAgent"
    state = update_agent_result(state, "StandardAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.90)

    return state


# ============================================================================
# DocumentAgent节点
# ============================================================================

def document_agent_node(state: AgentState) -> AgentState:
    """
    DocumentAgent节点 - 文档管理Agent

    Args:
        state: 当前状态

    Returns:
        更新后的状态
    """

    query = state["query"]

    # 调用MCP工具
    graphrag_result = mcp_query_graphrag.run(query)

    # 使用LLM生成回答
    prompt = f"""
作为建筑工程文档管理专家，请回答以下问题：

问题：{query}

相关信息：
- GraphRAG查询：{graphrag_result}

请提供文档归档、文档检索、版本管理或文档生成。
"""

    response = llm.invoke(prompt)
    result = response.content

    # 更新状态
    state["current_agent"] = "DocumentAgent"
    state = update_agent_result(state, "DocumentAgent", result)

    # 如果置信度高，标记完成
    if len(result) > 100:
        state = mark_complete(state, confidence=0.85)

    return state


# ============================================================================
# 所有节点
# ============================================================================

ALL_NODES = {
    "ProjectAgent": project_agent_node,
    "ProcessAgent": process_agent_node,
    "MaterialAgent": material_agent_node,
    "QualityAgent": quality_agent_node,
    "SafetyAgent": safety_agent_node,
    "CostAgent": cost_agent_node,
    "StandardAgent": standard_agent_node,
    "DocumentAgent": document_agent_node
}


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("LangGraph节点定义测试")
    print("=" * 60)

    from state import create_initial_state

    # 测试1: ProjectAgent节点
    print("\n[测试1] ProjectAgent节点:")
    state = create_initial_state("项目进度计划")
    state = project_agent_node(state)
    print(f"当前Agent: {state['current_agent']}")
    print(f"是否完成: {state['is_complete']}")
    print(f"置信度: {state['confidence']}")
    print(f"Agent结果长度: {len(state['agent_results']['ProjectAgent'])}")

    print("\n" + "=" * 60)
    print("✅ 节点定义测试完成！")
    print("=" * 60)
