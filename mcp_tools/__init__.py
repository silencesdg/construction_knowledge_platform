"""
MCP工具包 - 建筑工程知识底座

此包包含10个MCP工具，用于支持CrewAI多Agent系统

Version: 2.0
Date: 2026-03-15
Author: 三德子 🐈

工具清单：
1. mcp_query_ontology - 查询本体
2. mcp_search_terms - 搜索术语
3. mcp_get_ontology_stats - 获取本体统计
4. mcp_query_nbsc - 查询国家统计局数据
5. mcp_search_nbsc - 搜索国家统计局数据
6. mcp_query_graphrag - GraphRAG查询
7. mcp_graphrag_search - GraphRAG搜索
8. mcp_ocr_image - OCR识别
9. mcp_multimodal_analyze - 多模态分析
10. mcp_llm_generate - 大模型生成
"""

__version__ = "2.0"

# 导入所有工具
from .ontology_tools import (
    mcp_query_ontology,
    mcp_search_terms,
    mcp_get_ontology_stats,
    get_ontology_tools
)

from .nbsc_tools import (
    mcp_query_nbsc,
    mcp_search_nbsc,
    get_nbsc_tools
)

from .graphrag_tools import (
    mcp_query_graphrag,
    mcp_graphrag_search,
    get_graphrag_tools
)

from .multimodal_tools import (
    mcp_ocr_image,
    mcp_multimodal_analyze,
    mcp_llm_generate,
    get_multimodal_tools
)

__all__ = [
    # 本体工具
    "mcp_query_ontology",
    "mcp_search_terms",
    "mcp_get_ontology_stats",
    "get_ontology_tools",
    # 国家统计局工具
    "mcp_query_nbsc",
    "mcp_search_nbsc",
    "get_nbsc_tools",
    # GraphRAG工具
    "mcp_query_graphrag",
    "mcp_graphrag_search",
    "get_graphrag_tools",
    # 多模态工具
    "mcp_ocr_image",
    "mcp_multimodal_analyze",
    "mcp_llm_generate",
    "get_multimodal_tools"
]


def get_all_tools() -> list:
    """
    获取所有MCP工具

    Returns:
        所有工具列表
    """
    return [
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
    ]
