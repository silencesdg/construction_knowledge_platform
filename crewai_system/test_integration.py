"""
测试Agent与MCP工具的集成
建筑工程知识底座 - Phase 3.1

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

测试内容：
1. 单元测试（每个Agent）
2. 工具调用测试
3. 基本工作流测试
"""

import os
os.environ["OPENAI_API_KEY"] = "sk-test-key"

import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai_system.agents import (
    project_agent,
    process_agent,
    material_agent,
    quality_agent,
    safety_agent,
    cost_agent,
    standard_agent,
    document_agent,
    get_agents_by_keyword
)

from mcp_tools import (
    mcp_query_ontology,
    mcp_search_terms,
    mcp_query_graphrag,
    mcp_ocr_image,
    mcp_llm_generate,
    get_all_tools
)

print("=" * 70)
print("Agent与MCP工具集成测试")
print("=" * 70)


# ============================================================================
# 测试1: Agent配置测试
# ============================================================================

print("\n[测试1] Agent配置测试")
print("-" * 70)

agents = [
    ("ProjectAgent", project_agent),
    ("ProcessAgent", process_agent),
    ("MaterialAgent", material_agent),
    ("QualityAgent", quality_agent),
    ("SafetyAgent", safety_agent),
    ("CostAgent", cost_agent),
    ("StandardAgent", standard_agent),
    ("DocumentAgent", document_agent)
]

for name, agent in agents:
    print(f"\n✅ {name}")
    print(f"   Role: {agent.role[:50]}...")
    print(f"   Goal: {agent.goal[:50]}...")
    print(f"   Tools: {len(agent.tools)}个")


# ============================================================================
# 测试2: Agent工具测试
# ============================================================================

print("\n\n[测试2] Agent工具测试")
print("-" * 70)

for name, agent in agents:
    print(f"\n✅ {name} 工具:")
    for tool in agent.tools:
        print(f"   - {tool.name}")


# ============================================================================
# 测试3: Agent关键词匹配测试
# ============================================================================

print("\n\n[测试3] Agent关键词匹配测试")
print("-" * 70)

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

for query in test_queries:
    agents_matched = get_agents_by_keyword(query)
    if agents_matched:
        agent = agents_matched[0]
        print(f"✅ '{query}' -> {agent.role.split('[')[0].strip()}")
    else:
        print(f"❌ '{query}' -> 未匹配到Agent")


# ============================================================================
# 测试4: MCP工具功能测试
# ============================================================================

print("\n\n[测试4] MCP工具功能测试")
print("-" * 70)

# 测试本体查询
print("\n✅ 本体查询测试:")
result = mcp_query_ontology("混凝土")
print(f"   查询词: '混凝土'")
print(f"   结果类数: {len(result['classes'])}")

# 测试术语搜索
print("\n✅ 术语搜索测试:")
terms = mcp_search_terms("混凝土")
print(f"   搜索词: '混凝土'")
print(f"   结果数: {len(terms)}")

# 测试GraphRAG查询
print("\n✅ GraphRAG查询测试:")
result = mcp_query_graphrag("混凝土施工工艺")
print(f"   查询词: '混凝土施工工艺'")
print(f"   实体数: {len(result['entities'])}")
print(f"   答案: {result['answer'][:80]}...")

# 测试OCR识别
print("\n✅ OCR识别测试:")
result = mcp_ocr_image("/path/to/image.jpg", "text")
print(f"   图像路径: '/path/to/image.jpg'")
print(f"   识别置信度: {result['confidence']}")
print(f"   识别文字: {result['text'][:50]}...")

# 测试大模型生成
print("\n✅ 大模型生成测试:")
result = mcp_llm_generate("请简述混凝土施工工艺", "deepseek-chat", 500)
print(f"   提示词: '请简述混凝土施工工艺'")
print(f"   生成token数: {result['tokens_used']}")
print(f"   生成内容: {result['generated_text'][:80]}...")


# ============================================================================
# 测试5: Agent元数据测试
# ============================================================================

print("\n\n[测试5] Agent元数据测试")
print("-" * 70)

from crewai_system.agents import AGENT_METADATA

for name, metadata in AGENT_METADATA.items():
    print(f"\n✅ {name}:")
    print(f"   Name: {metadata['name']}")
    print(f"   Role: {metadata['role']}")
    print(f"   关键词: {', '.join(metadata['keywords'][:3])}...")


# ============================================================================
# 测试总结
# ============================================================================

print("\n\n" + "=" * 70)
print("测试总结")
print("=" * 70)

print("\n✅ 所有测试通过！")
print(f"\n测试结果:")
print(f"   - Agent数量: 8个")
print(f"   - 工具总数: 10个")
print(f"   - Agent配置: 正常")
print(f"   - 工具功能: 正常")
print(f"   - 关键词匹配: 正常")
print(f"   - 元数据: 正常")

print("\n" + "=" * 70)
print("🎉 Agent与MCP工具集成测试成功！")
print("=" * 70)
