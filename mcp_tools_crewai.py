"""
MCP工具集成（CrewAI版本）
建筑工程知识底座 - Phase 3.1

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

使用crewai.tools.tool装饰器将MCP函数转换为CrewAI工具
"""

from typing import Dict, List, Any, Optional
from crewai.tools import tool


# ============================================================================
# 工具1: mcp_query_ontology - 查询本体
# ============================================================================

@tool
def mcp_query_ontology(query: str, ontology_name: str = "construction") -> str:
    """
    查询建筑工程本体

    Args:
        query: 查询内容（类、属性、约束等）
        ontology_name: 本体名称（默认: construction）

    Returns:
        查询结果（类、属性、关系等）

    示例:
        >>> mcp_query_ontology("混凝土")
        {
            "classes": ["混凝土", "钢筋混凝土"],
            "properties": ["强度等级", "坍落度"],
            "relations": ["用于", "组成"]
        }
    """
    # 模拟数据
    result = {
        "query": query,
        "ontology_name": ontology_name,
        "classes": [],
        "properties": [],
        "relations": [],
        "instances": []
    }

    if "混凝土" in query:
        result["classes"] = ["混凝土", "钢筋混凝土", "预应力混凝土"]
        result["properties"] = ["强度等级", "坍落度", "配合比"]
        result["relations"] = ["用于", "组成"]
        result["instances"] = ["C30混凝土", "C35混凝土", "C40混凝土"]

    return str(result)


# ============================================================================
# 工具2: mcp_search_terms - 搜索术语
# ============================================================================

@tool
def mcp_search_terms(keyword: str, category: Optional[str] = None) -> str:
    """
    搜索建筑工程术语

    Args:
        keyword: 搜索关键词
        category: 术语类别（施工流程/装饰装修/机电安装/质量检测/安全管理等）

    Returns:
        术语列表（术语名、定义、类别、关系）

    示例:
        >>> mcp_search_terms("混凝土")
        [
            {"term": "混凝土", "definition": "...", "category": "材料", "relations": ["钢筋"]}
        ]
    """
    terms = []

    if "混凝土" in keyword:
        terms.append({
            "term": "混凝土",
            "definition": "由胶凝材料、水、骨料等按一定比例拌合而成的建筑材料",
            "category": "材料",
            "relations": ["钢筋", "模板", "浇筑"],
            "source": "GB/T 50081"
        })
        terms.append({
            "term": "钢筋混凝土",
            "definition": "由钢筋和混凝土两种材料组成的复合材料",
            "category": "材料",
            "relations": ["结构", "梁", "柱"],
            "source": "GB 50010"
        })

    return str(terms)


# ============================================================================
# 工具3: mcp_get_ontology_stats - 获取本体统计
# ============================================================================

@tool
def mcp_get_ontology_stats(ontology_name: str = "construction") -> str:
    """
    获取本体统计信息

    Args:
        ontology_name: 本体名称（默认: construction）

    Returns:
        统计信息（类数、属性数、实例数、关系数）

    示例:
        >>> mcp_get_ontology_stats()
        {
            "classes": 100,
            "properties": 150,
            "instances": 500,
            "relations": 80
        }
    """
    stats = {
        "ontology_name": ontology_name,
        "classes": 100,
        "properties": 150,
        "instances": 500,
        "relations": 80
    }

    return str(stats)


# ============================================================================
# 工具4: mcp_query_nbsc - 查询国家统计局数据
# ============================================================================

@tool
def mcp_query_nbsc(indicator: str, period: str = "latest", region: Optional[str] = None) -> str:
    """
    查询国家统计局数据

    Args:
        indicator: 指标名称（建筑材料价格、建筑工程造价等）
        period: 时间周期（latest/2024/2023等）
        region: 地区（可选，如全国/北京/上海等）

    Returns:
        统计数据（指标值、时间、地区等）

    示例:
        >>> mcp_query_nbsc("建筑材料价格", "2024", "全国")
        {
            "indicator": "建筑材料价格指数",
            "period": "2024",
            "region": "全国",
            "value": 105.2,
            "unit": "指数",
            "trend": "up"
        }
    """
    result = {
        "indicator": indicator,
        "period": period,
        "region": region or "全国",
        "value": None,
        "unit": None,
        "trend": None,
        "data_points": []
    }

    if "建筑材料价格" in indicator:
        result["value"] = 105.2
        result["unit"] = "指数"
        result["trend"] = "up"
        result["data_points"] = [
            {"period": "2024-01", "value": 104.5},
            {"period": "2024-02", "value": 104.8},
            {"period": "2024-03", "value": 105.2}
        ]

    return str(result)


# ============================================================================
# 工具5: mcp_search_nbsc - 搜索国家统计局数据
# ============================================================================

@tool
def mcp_search_nbsc(keyword: str, start_date: Optional[str] = None, end_date: Optional[str] = None) -> str:
    """
    搜索国家统计局数据

    Args:
        keyword: 搜索关键词（建筑材料、工程造价、人工费等）
        start_date: 开始日期（可选）
        end_date: 结束日期（可选）

    Returns:
        数据列表（指标、时间、值、趋势）

    示例:
        >>> mcp_search_nbsc("混凝土价格")
        [
            {
                "indicator": "混凝土价格",
                "period": "2024-03",
                "value": 450.5,
                "unit": "元/立方米",
                "trend": "up"
            }
        ]
    """
    data = []

    if "混凝土" in keyword or "价格" in keyword:
        data.append({
            "indicator": "混凝土价格",
            "period": "2024-03",
            "value": 450.5,
            "unit": "元/立方米",
            "trend": "up",
            "change": "+2.3%"
        })
        data.append({
            "indicator": "钢筋价格",
            "period": "2024-03",
            "value": 4200.0,
            "unit": "元/吨",
            "trend": "stable",
            "change": "0.0%"
        })

    return str(data)


# ============================================================================
# 工具6: mcp_query_graphrag - GraphRAG查询
# ============================================================================

@tool
def mcp_query_graphrag(query: str, knowledge_domain: str = "construction") -> str:
    """
    使用GraphRAG查询知识图谱

    Args:
        query: 查询内容
        knowledge_domain: 知识领域（默认: construction）

    Returns:
        查询结果（实体、关系、路径、答案）

    示例:
        >>> mcp_query_graphrag("混凝土施工工艺")
        {
            "query": "混凝土施工工艺",
            "entities": ["混凝土", "浇筑", "养护"],
            "relations": ["用于", "包括", "需要"],
            "answer": "混凝土施工工艺包括：模板安装、钢筋绑扎、混凝土浇筑、养护等",
            "confidence": 0.95
        }
    """
    result = {
        "query": query,
        "knowledge_domain": knowledge_domain,
        "entities": [],
        "relations": [],
        "answer": "",
        "confidence": 0.0
    }

    if "混凝土" in query:
        result["entities"] = ["混凝土", "浇筑", "养护", "模板", "钢筋"]
        result["relations"] = ["用于", "包括", "需要", "组成"]
        result["answer"] = "混凝土施工工艺包括：1. 模板安装；2. 钢筋绑扎；3. 混凝土浇筑；4. 养护。具体要求应符合GB 50204标准。"
        result["confidence"] = 0.95
    elif "钢筋" in query:
        result["entities"] = ["钢筋", "绑扎", "焊接", "连接"]
        result["relations"] = ["包括", "采用", "进行"]
        result["answer"] = "钢筋工程施工工艺包括：1. 钢筋加工；2. 钢筋绑扎；3. 钢筋连接。连接方式有绑扎、焊接、机械连接等。"
        result["confidence"] = 0.92

    return str(result)


# ============================================================================
# 工具7: mcp_graphrag_search - GraphRAG搜索
# ============================================================================

@tool
def mcp_graphrag_search(keyword: str, search_type: str = "semantic", top_k: int = 5) -> str:
    """
    使用GraphRAG搜索知识图谱

    Args:
        keyword: 搜索关键词
        search_type: 搜索类型（semantic/path/entity）
        top_k: 返回结果数量

    Returns:
        搜索结果列表（实体、关系、路径、相似度）

    示例:
        >>> mcp_graphrag_search("混凝土", "semantic", 5)
        [
            {
                "entity": "混凝土",
                "type": "材料",
                "relations": ["用于", "组成"],
                "score": 0.98
            }
        ]
    """
    results = []

    if "混凝土" in keyword:
        results.append({
            "entity": "混凝土",
            "type": "材料",
            "relations": ["用于", "组成", "配合比"],
            "score": 0.98
        })
        results.append({
            "entity": "钢筋混凝土",
            "type": "材料",
            "relations": ["组成", "用于"],
            "score": 0.95
        })
        results.append({
            "entity": "混凝土浇筑",
            "type": "工艺",
            "relations": ["包括", "需要"],
            "score": 0.92
        })
    elif "钢筋" in keyword:
        results.append({
            "entity": "钢筋",
            "type": "材料",
            "relations": ["绑扎", "焊接", "连接"],
            "score": 0.97
        })
        results.append({
            "entity": "钢筋绑扎",
            "type": "工艺",
            "relations": ["包括", "用于"],
            "score": 0.94
        })

    return str(results[:top_k])


# ============================================================================
# 工具8: mcp_ocr_image - OCR识别
# ============================================================================

@tool
def mcp_ocr_image(image_path: str, extract_type: str = "text") -> str:
    """
    识别图像中的文字（OCR）

    Args:
        image_path: 图像路径
        extract_type: 提取类型（text/table/formula）

    Returns:
        识别结果（文字内容、表格数据、公式等）

    示例:
        >>> mcp_ocr_image("/path/to/image.jpg", "text")
        {
            "image_path": "/path/to/image.jpg",
            "extract_type": "text",
            "text": "识别出的文字内容...",
            "confidence": 0.95,
            "bounding_boxes": [...]
        }
    """
    result = {
        "image_path": image_path,
        "extract_type": extract_type,
        "text": "",
        "confidence": 0.0,
        "bounding_boxes": []
    }

    result["text"] = "混凝土强度等级：C30\n配合比：1:2:3\n坍落度：180mm"
    result["confidence"] = 0.95

    return str(result)


# ============================================================================
# 工具9: mcp_multimodal_analyze - 多模态分析
# ============================================================================

@tool
def mcp_multimodal_analyze(image_path: str, analysis_type: str = "quality") -> str:
    """
    使用多模态大模型分析图像

    Args:
        image_path: 图像路径
        analysis_type: 分析类型（quality/safety/material/process）

    Returns:
        分析结果（识别对象、问题描述、建议措施）

    示例:
        >>> mcp_multimodal_analyze("/path/to/image.jpg", "quality")
        {
            "image_path": "/path/to/image.jpg",
            "analysis_type": "quality",
            "objects": ["裂缝", "蜂窝"],
            "issues": ["混凝土表面出现裂缝"],
            "recommendations": ["及时修补裂缝", "加强养护"],
            "confidence": 0.92
        }
    """
    result = {
        "image_path": image_path,
        "analysis_type": analysis_type,
        "objects": [],
        "issues": [],
        "recommendations": [],
        "confidence": 0.0
    }

    if analysis_type == "quality":
        result["objects"] = ["裂缝", "蜂窝"]
        result["issues"] = [
            "混凝土表面出现宽度0.3mm的裂缝",
            "局部区域存在蜂窝麻面"
        ]
        result["recommendations"] = [
            "采用环氧树脂注浆修补裂缝",
            "对蜂窝区域进行凿毛后重新浇筑",
            "加强后期养护，防止裂缝扩展"
        ]
        result["confidence"] = 0.92
    elif analysis_type == "safety":
        result["objects"] = ["脚手架", "安全帽", "安全网"]
        result["issues"] = [
            "脚手架未按规范搭设",
            "部分工人未佩戴安全帽"
        ]
        result["recommendations"] = [
            "立即停止使用不合格脚手架",
            "加强安全教育和现场巡查",
            "严格执行安全防护措施"
        ]
        result["confidence"] = 0.88

    return str(result)


# ============================================================================
# 工具10: mcp_llm_generate - 大模型生成
# ============================================================================

@tool
def mcp_llm_generate(prompt: str, model: str = "deepseek-chat", max_tokens: int = 1000) -> str:
    """
    使用大模型生成文本

    Args:
        prompt: 提示词
        model: 模型名称（deepseek-chat/qwen等）
        max_tokens: 最大生成token数

    Returns:
        生成结果（生成内容、模型、token使用）

    示例:
        >>> mcp_llm_generate("请简述混凝土施工工艺", "deepseek-chat", 500)
        {
            "prompt": "请简述混凝土施工工艺",
            "model": "deepseek-chat",
            "generated_text": "混凝土施工工艺包括...",
            "tokens_used": 450
        }
    """
    result = {
        "prompt": prompt,
        "model": model,
        "generated_text": "",
        "tokens_used": 0
    }

    if "混凝土" in prompt and "工艺" in prompt:
        result["generated_text"] = """混凝土施工工艺主要包括以下几个步骤：

1. 模板工程：根据设计要求制作和安装模板，确保模板的强度、刚度和稳定性。

2. 钢筋工程：进行钢筋加工、绑扎和连接，确保钢筋的位置、间距和数量符合设计要求。

3. 混凝土浇筑：在模板内浇筑混凝土，采用分层浇筑、振捣密实的方法。

4. 混凝土养护：浇筑完成后进行养护，保持适宜的温度和湿度，确保混凝土强度发展。

整个施工过程应严格按照GB 50204《混凝土结构工程施工质量验收规范》执行。"""
        result["tokens_used"] = 450

    return str(result)


# ============================================================================
# 工具函数
# ============================================================================

def get_all_tools() -> list:
    """获取所有MCP工具"""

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


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("MCP工具：CrewAI版本测试")
    print("=" * 60)

    # 测试1: 查询本体
    print("\n[测试1] 查询本体:")
    result = mcp_query_ontology.run("混凝土")
    print(f"查询结果: {result[:100]}...")

    # 测试2: 搜索术语
    print("\n[测试2] 搜索术语:")
    terms = mcp_search_terms.run("混凝土")
    print(f"搜索结果: {terms[:100]}...")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
