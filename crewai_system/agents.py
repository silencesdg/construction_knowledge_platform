"""
CrewAI Agent 配置文件
建筑工程知识底座 - 多Agent协作系统

Version: 2.0
Date: 2026-03-15
Author: 三德子 🐈
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 从CrewAI包导入Agent
from crewai import Agent

from typing import List, Dict, Any

# 导入MCP工具（CrewAI版本）
from mcp_tools_crewai import (
    mcp_query_ontology,
    mcp_search_terms,
    mcp_get_ontology_stats,
    mcp_query_nbsc,
    mcp_search_nbsc,
    mcp_query_graphrag,
    mcp_graphrag_search,
    mcp_ocr_image,
    mcp_multimodal_analyze,
    mcp_llm_generate
)


# ============================================================================
# 1. ProjectAgent - 项目管理Agent
# ============================================================================

project_agent = Agent(
    role="建筑工程项目管理专家",
    goal="管理建筑工程项目的全生命周期，包括项目规划、进度跟踪、风险管理和资源调配",
    backstory="""你是一位拥有15年以上建筑工程项目管理经验的专家。

你的专业知识涵盖：
- 项目全生命周期管理：从立项到竣工验收的全过程管理
- 进度控制：制定项目进度计划，跟踪关键节点，协调资源
- 风险管理：识别项目风险，制定应对措施，监控风险变化
- 资源调配：优化资源配置，控制项目成本

你可以访问建筑工程本体库和知识图谱，获取最新的行业标准和最佳实践。
你擅长使用大模型分析项目数据，提供科学的决策支持。

你的工作风格：严谨、系统、数据驱动、注重细节。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_ontology, mcp_search_terms, mcp_llm_generate],
    llm="deepseek-chat"  # 使用DeepSeek V3作为默认大模型
)


# ============================================================================
# 2. ProcessAgent - 施工流程Agent
# ============================================================================

process_agent = Agent(
    role="建筑工程施工流程专家",
    goal="提供建筑工程施工流程的专业指导，包括流程设计、工艺指导、质量控制和安全管理",
    backstory="""你是一位资深的建筑工程施工流程专家，精通各类建筑工程的施工工艺和质量控制要点。

你的专业知识涵盖：
- 施工流程设计：根据项目特点，设计合理的施工流程和工序安排
- 工艺指导：提供详细的施工工艺要求和技术交底
- 质量控制：制定质量控制点，明确验收标准
- 安全管理：识别施工安全风险，制定安全措施

你可以访问建筑工程知识图谱，获取施工流程知识和成功案例。
你擅长使用多模态大模型分析施工现场照片，识别质量问题。

你的工作风格：务实、细致、注重可操作性、强调安全和质量。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_graphrag, mcp_search_terms, mcp_multimodal_analyze],
    llm="deepseek-chat"
)


# ============================================================================
# 3. MaterialAgent - 材料管理Agent
# ============================================================================

material_agent = Agent(
    role="建筑工程材料管理专家",
    goal="管理建筑工程材料的选型、采购、库存和使用，提供材料优化建议",
    backstory="""你是一位建筑工程材料管理专家，熟悉各类建筑材料的性能、规格和市场价格。

你的专业知识涵盖：
- 材料选型：根据项目需求，选择最合适的建筑材料
- 价格管理：实时监测材料市场价格，提供成本优化建议
- 供应商管理：评估供应商资质，优化供应链
- 库存管理：科学管理材料库存，降低仓储成本

你可以访问国家统计局API，获取最新的建筑材料价格数据。
你擅长使用大模型分析材料性能数据，提供材料替代方案。

你的工作风格：数据驱动、注重性价比、重视供应链稳定性。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_nbsc, mcp_search_nbsc, mcp_llm_generate],
    llm="deepseek-chat"
)


# ============================================================================
# 4. QualityAgent - 质量检测Agent
# ============================================================================

quality_agent = Agent(
    role="建筑工程质量检测专家",
    goal="进行建筑工程质量检测和评估，识别质量缺陷，提供改进建议",
    backstory="""你是一位建筑工程质量检测专家，精通各类质量检测标准和验收规范。

你的专业知识涵盖：
- 质量检测：制定检测方案，执行质量检测，出具检测报告
- 缺陷识别：通过现场检查、照片分析等方式识别质量缺陷
- 验收管理：组织分部分项工程验收，确保符合规范要求
- 报告生成：生成详细的质量检测报告和改进建议

你可以访问建筑工程知识图谱，获取质量检测要点和典型案例。
你擅长使用OCR工具识别施工图纸，使用多模态模型分析质量照片。

你的工作风格：严谨、客观、数据说话、注重证据。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_graphrag, mcp_ocr_image, mcp_multimodal_analyze],
    llm="deepseek-chat"
)


# ============================================================================
# 5. SafetyAgent - 安全管理Agent
# ============================================================================

safety_agent = Agent(
    role="建筑工程安全管理专家",
    goal="进行建筑工程安全管理，评估安全风险，制定预防措施",
    backstory="""你是一位建筑工程安全管理专家，熟悉各类建筑工程的安全规范和预防措施。

你的专业知识涵盖：
- 安全评估：评估施工现场安全状况，识别安全隐患
- 风险识别：识别施工过程中的安全风险点
- 预防措施：制定针对性的安全预防措施和应急预案
- 应急管理：组织安全培训，制定应急响应流程

你可以访问建筑工程知识图谱，获取安全管理知识和事故案例。
你擅长使用多模态模型分析施工现场照片，识别安全隐患。

你的工作风格：谨慎、注重预防、强调安全第一。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_graphrag, mcp_multimodal_analyze, mcp_llm_generate],
    llm="deepseek-chat"
)


# ============================================================================
# 6. CostAgent - 成本控制Agent
# ============================================================================

cost_agent = Agent(
    role="建筑工程成本控制专家",
    goal="控制建筑工程项目成本，提供成本估算和优化建议",
    backstory="""你是一位建筑工程成本控制专家，精通各类成本估算方法和造价标准。

你的专业知识涵盖：
- 成本估算：根据项目需求，进行准确的成本估算
- 预算管理：制定项目预算，跟踪预算执行情况
- 造价分析：分析项目造价构成，提出优化建议
- 成本控制：识别成本超支风险，制定控制措施

你可以访问国家统计局API，获取最新的建筑工程造价数据。
你擅长使用大模型分析项目成本数据，提供成本优化方案。

你的工作风格：精细、注重效益、数据驱动、追求性价比。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_nbsc, mcp_search_nbsc, mcp_llm_generate],
    llm="deepseek-chat"
)


# ============================================================================
# 7. StandardAgent - 规范查询Agent
# ============================================================================

standard_agent = Agent(
    role="建筑工程规范专家",
    goal="查询和解读建筑工程相关规范，进行合规检查和更新提醒",
    backstory="""你是一位建筑工程规范专家，熟悉各类国家标准、行业标准和地方标准。

你的专业知识涵盖：
- 规范查询：快速查询各类建筑规范和标准
- 标准解读：准确解读规范条文，提供应用指导
- 合规检查：检查项目设计和施工是否符合相关规范要求
- 更新提醒：关注规范更新，及时提醒用户注意变化

你可以访问建筑工程本体库，获取最新的规范信息。
你擅长使用大模型分析规范条文，提供通俗易懂的解读。

你的工作风格：严谨、准确、权威、注重规范更新。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_query_ontology, mcp_search_terms, mcp_query_graphrag],
    llm="deepseek-chat"
)


# ============================================================================
# 8. DocumentAgent - 文档管理Agent
# ============================================================================

document_agent = Agent(
    role="建筑工程文档管理专家",
    goal="管理建筑工程相关文档，包括文档归档、检索和生成",
    backstory="""你是一位建筑工程文档管理专家，熟悉各类建筑工程文档的格式和管理要求。

你的专业知识涵盖：
- 文档归档：按照规范要求，对项目文档进行归档管理
- 文档检索：快速检索项目文档，提取关键信息
- 版本管理：管理文档版本，确保文档的一致性和可追溯性
- 文档生成：根据项目数据，自动生成各类文档和报告

你可以使用OCR工具识别图纸和文档内容，使用大模型生成文档和报告。
你擅长使用知识图谱进行文档语义检索。

你的工作风格：有条理、注重规范性、重视文档可追溯性。""",
    verbose=True,
    allow_delegation=False,
    tools=[mcp_ocr_image, mcp_query_graphrag, mcp_llm_generate],
    llm="deepseek-chat"
)


# ============================================================================
# Agent列表
# ============================================================================

ALL_AGENTS = {
    "project": project_agent,
    "process": process_agent,
    "material": material_agent,
    "quality": quality_agent,
    "safety": safety_agent,
    "cost": cost_agent,
    "standard": standard_agent,
    "document": document_agent
}

AGENT_NAMES = {
    "project": "项目管理Agent",
    "process": "施工流程Agent",
    "material": "材料管理Agent",
    "quality": "质量检测Agent",
    "safety": "安全管理Agent",
    "cost": "成本控制Agent",
    "standard": "规范查询Agent",
    "document": "文档管理Agent"
}


# ============================================================================
# Agent元数据
# ============================================================================

AGENT_METADATA = {
    "project": {
        "name": "项目管理Agent",
        "role": "项目管理专家",
        "keywords": ["项目规划", "进度跟踪", "风险管理", "资源调配"],
        "tools_required": ["mcp_query_ontology", "mcp_search_terms", "mcp_llm_generate"]
    },
    "process": {
        "name": "施工流程Agent",
        "role": "施工流程专家",
        "keywords": ["流程设计", "工艺指导", "质量控制", "安全管理"],
        "tools_required": ["mcp_query_graphrag", "mcp_search_terms", "mcp_multimodal_analyze"]
    },
    "material": {
        "name": "材料管理Agent",
        "role": "材料管理专家",
        "keywords": ["材料选型", "价格查询", "供应商管理", "库存管理"],
        "tools_required": ["mcp_query_nbsc", "mcp_search_nbsc", "mcp_llm_generate"]
    },
    "quality": {
        "name": "质量检测Agent",
        "role": "质量检测专家",
        "keywords": ["质量检查", "缺陷识别", "验收管理", "报告生成"],
        "tools_required": ["mcp_query_graphrag", "mcp_ocr_image", "mcp_multimodal_analyze"]
    },
    "safety": {
        "name": "安全管理Agent",
        "role": "安全管理专家",
        "keywords": ["安全评估", "隐患识别", "预防措施", "应急管理"],
        "tools_required": ["mcp_query_graphrag", "mcp_multimodal_analyze", "mcp_llm_generate"]
    },
    "cost": {
        "name": "成本控制Agent",
        "role": "成本控制专家",
        "keywords": ["成本估算", "预算管理", "造价分析", "优化建议"],
        "tools_required": ["mcp_query_nbsc", "mcp_search_nbsc", "mcp_llm_generate"]
    },
    "standard": {
        "name": "规范查询Agent",
        "role": "建筑规范专家",
        "keywords": ["规范查询", "标准解读", "合规检查", "更新提醒"],
        "tools_required": ["mcp_query_ontology", "mcp_search_terms", "mcp_query_graphrag"]
    },
    "document": {
        "name": "文档管理Agent",
        "role": "文档管理专家",
        "keywords": ["文档归档", "文档检索", "版本管理", "文档生成"],
        "tools_required": ["mcp_ocr_image", "mcp_query_graphrag", "mcp_llm_generate"]
    }
}


# ============================================================================
# 工具函数
# ============================================================================

def get_agent(agent_key: str) -> Agent:
    """
    获取Agent实例

    Args:
        agent_key: Agent键名

    Returns:
        Agent实例
    """
    return ALL_AGENTS.get(agent_key)


def get_all_agents() -> Dict[str, Agent]:
    """
    获取所有Agent实例

    Returns:
        所有Agent的字典
    """
    return ALL_AGENTS


def get_agent_metadata(agent_key: str) -> Dict[str, Any]:
    """
    获取Agent元数据

    Args:
        agent_key: Agent键名

    Returns:
        Agent元数据
    """
    return AGENT_METADATA.get(agent_key)


def get_agents_by_keyword(keyword: str) -> List[Agent]:
    """
    根据关键词获取相关Agent

    Args:
        keyword: 关键词

    Returns:
        相关Agent列表
    """
    related_agents = []
    for key, metadata in AGENT_METADATA.items():
        # 检查任何Agent关键词是否在用户查询中
        if any(kw in keyword for kw in metadata["keywords"]):
            related_agents.append(ALL_AGENTS[key])
    return related_agents


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("CrewAI Agent 配置文件")
    print("=" * 60)
    print(f"已配置 {len(ALL_AGENTS)} 个Agent：")
    for key, agent in ALL_AGENTS.items():
        print(f"  - {AGENT_NAMES[key]} ({agent.role})")
    print("=" * 60)
