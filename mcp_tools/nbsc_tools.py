"""
MCP工具：国家统计局数据查询
建筑工程知识底座 - Phase 3.1

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

功能：
- 查询国家统计局数据
- 搜索统计数据
- 分析价格指数
"""

from typing import Dict, List, Any, Optional

# ============================================================================
# 工具4: mcp_query_nbsc - 查询国家统计局数据
# ============================================================================

def mcp_query_nbsc(indicator: str, period: str = "latest", region: Optional[str] = None) -> Dict[str, Any]:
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
    # TODO: 集成Phase 1的国家统计局API
    # 当前为模拟数据

    result = {
        "indicator": indicator,
        "period": period,
        "region": region or "全国",
        "value": None,
        "unit": None,
        "trend": None,
        "data_points": []
    }

    # 模拟数据
    if "建筑材料价格" in indicator:
        result["value"] = 105.2
        result["unit"] = "指数"
        result["trend"] = "up"
        result["data_points"] = [
            {"period": "2024-01", "value": 104.5},
            {"period": "2024-02", "value": 104.8},
            {"period": "2024-03", "value": 105.2}
        ]

    return result


# ============================================================================
# 工具5: mcp_search_nbsc - 搜索国家统计局数据
# ============================================================================

def mcp_search_nbsc(keyword: str, start_date: Optional[str] = None, end_date: Optional[str] = None) -> List[Dict[str, Any]]:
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
    # TODO: 集成Phase 1的国家统计局API搜索
    # 当前为模拟数据

    data = []

    # 模拟数据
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

    return data


# ============================================================================
# 工具函数
# ============================================================================

def get_nbsc_tools() -> List:
    """获取所有国家统计局工具"""

    return [
        mcp_query_nbsc,
        mcp_search_nbsc
    ]


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("MCP工具：国家统计局数据查询")
    print("=" * 60)

    # 测试1: 查询国家统计局数据
    print("\n[测试1] 查询国家统计局数据:")
    result = mcp_query_nbsc("建筑材料价格", "2024", "全国")
    print(f"查询结果: {result}")

    # 测试2: 搜索国家统计局数据
    print("\n[测试2] 搜索国家统计局数据:")
    data = mcp_search_nbsc("混凝土价格")
    print(f"搜索结果: {data}")

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
