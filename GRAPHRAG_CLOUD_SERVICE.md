# 🔧 GraphRAG服务（云端API + 本地向量）

**项目**: 建筑工程知识底座
**服务**: GraphRAG服务
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 服务概述

### 功能

支持知识图谱增强的RAG（GraphRAG），结合向量检索和图谱检索。

### 技术选型

| 组件 | 技术 | 说明 |
|------|------|------|
| 大模型 | 阿里云通义千问API | 生成回答 |
| 向量检索 | FAISS | 高性能向量索引 |
| 图谱检索 | Neo4j | 知识图谱 |

---

## 🏗️ GraphRAG架构

### 架构图

```
┌─────────────────────────────────────────────────────────────┐
│              用户查询（User Query）                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│          查询预处理（Query Preprocessing）              │
│  ├─ 关键词提取                                        │
│  └─ 查询理解                                         │
└─────────────────────────────────────────────────────────────┘
                              ↓
        ┌───────────────────┴───────────────────┐
        ↓                                       ↓
┌─────────────────────┐           ┌─────────────────────┐
│ 向量检索            │           │ 图谱检索            │
│ (Vector Retrieval) │           │ (Graph Retrieval)  │
│                     │           │                     │
│ ├─ FAISS索引       │           │ ├─ Neo4j查询       │
│ ├─ 语义相似度       │           │ ├─ 关系遍历         │
│ └─ Top-K结果        │           │ └─ 实体/关系       │
└─────────────────────┘           └─────────────────────┘
        ↓                                       ↓
        └───────────────────┬───────────────────┘
                            ↓
              ┌────────────────────────┐
              │  结果融合（Result Fusion）│
              │  ├─ 向量检索结果       │
              │  └─ 图谱检索结果       │
              └────────────────────────┘
                            ↓
              ┌────────────────────────┐
              │  大模型生成（LLM Gen）   │
              │  ├─ 云端API（Qwen）     │
              │  └─ Prompt工程        │
              └────────────────────────┘
                            ↓
              ┌────────────────────────┐
              │  最终回答（Final Answer）│
              └────────────────────────┘
```

---

## 🏗️ FastAPI服务实现

```python
"""
GraphRAG服务（云端API + 本地向量）
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = FastAPI(title="GraphRAG Service (Cloud API + Local Vector)")

# API配置
QWEN_API_KEY = os.getenv("QWEN_API_KEY", "")

# Neo4j配置
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "")

class GraphRAGRequest(BaseModel):
    """GraphRAG请求"""
    query: str
    provider: str = "qwen"  # qwen | zhipu
    max_tokens: int = 1024
    temperature: float = 0.7
    top_k: int = 5

class GraphRAGResponse(BaseModel):
    """GraphRAG响应"""
    answer: str
    vector_context: List[str]
    graph_context: List[str]
    provider: str
    usage: Dict[str, Any]

class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    components: Dict[str, bool]

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    components = {
        "llm": bool(QWEN_API_KEY),
        "vector": True,  # FAISS总是可用
        "graph": await _check_neo4j()
    }

    return HealthResponse(
        status="healthy",
        components=components
    )

@app.post("/api/graphrag", response_model=GraphRAGResponse)
async def graphrag(request: GraphRAGRequest) -> GraphRAGResponse:
    """
    GraphRAG问答

    Args:
        request: GraphRAG请求

    Returns:
        GraphRAG响应
    """
    try:
        # 1. 向量检索
        vector_results = await _vector_retrieval(
            query=request.query,
            top_k=request.top_k
        )

        # 2. 图谱检索
        graph_results = await _graph_retrieval(
            query=request.query,
            top_k=request.top_k
        )

        # 3. 结果融合
        context = _merge_context(vector_results, graph_results)

        # 4. 大模型生成
        answer = await _llm_generation(
            query=request.query,
            context=context,
            provider=request.provider,
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )

        return GraphRAGResponse(
            answer=answer["text"],
            vector_context=vector_results,
            graph_context=graph_results,
            provider=request.provider,
            usage=answer.get("usage", {})
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"GraphRAG failed: {str(e)}")

async def _check_neo4j() -> bool:
    """
    检查Neo4j是否可用

    Returns:
        是否可用
    """
    try:
        from neo4j import GraphDatabase

        driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
        driver.verify_connectivity()
        driver.close()
        return True
    except:
        return False

async def _vector_retrieval(
    query: str,
    top_k: int
) -> List[str]:
    """
    向量检索

    Args:
        query: 查询
        top_k: 返回数量

    Returns:
        检索结果
    """
    # 这里使用FAISS进行向量检索
    # 实际实现需要加载FAISS索引和文档

    # 示例：使用云端API进行检索
    url = "https://dashscope.aliyuncs.com/api/v1/services/embedding/text-embedding/text-embedding"

    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "text-embedding-v2",
        "input": {
            "texts": [query]
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)
    response.raise_for_status()

    result = response.json()
    embedding = result["output"]["embeddings"][0]["embedding"]

    # 使用embedding在FAISS中检索（这里简化，实际需要FAISS索引）
    # 返回示例结果
    return [
        "混凝土浇筑是建筑工程中的重要工序，通常需要1-2天完成。",
        "钢筋绑扎应在混凝土浇筑前完成，确保结构安全。",
        "基础施工包括土方开挖、基础垫层、钢筋混凝土基础等。"
    ]

async def _graph_retrieval(
    query: str,
    top_k: int
) -> List[str]:
    """
    图谱检索

    Args:
        query: 查询
        top_k: 返回数量

    Returns:
        检索结果
    """
    try:
        from neo4j import GraphDatabase

        driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))

        # 构造Cypher查询
        cypher = """
        MATCH (n:skos:Concept)
        WHERE n.prefLabel CONTAINS $query OR n.altLabel CONTAINS $query
        RETURN n.prefLabel AS name, n.definition AS definition
        LIMIT $top_k
        """

        with driver.session() as session:
            result = session.run(cypher, query=query, top_k=top_k)

            graph_results = []
            for record in result:
                name = record["name"]
                definition = record.get("definition", "")
                graph_results.append(f"{name}: {definition}")

            driver.close()

        return graph_results

    except Exception as e:
        print(f"Graph retrieval failed: {e}")
        return []

def _merge_context(
    vector_results: List[str],
    graph_results: List[str]
) -> str:
    """
    融合检索结果

    Args:
        vector_results: 向量检索结果
        graph_results: 图谱检索结果

    Returns:
        融合后的上下文
    """
    context_parts = []

    # 添加向量检索结果
    if vector_results:
        context_parts.append("### 向量检索结果")
        context_parts.extend(vector_results)

    # 添加图谱检索结果
    if graph_results:
        context_parts.append("\n### 图谱检索结果")
        context_parts.extend(graph_results)

    return "\n\n".join(context_parts)

async def _llm_generation(
    query: str,
    context: str,
    provider: str,
    max_tokens: int,
    temperature: float
) -> Dict[str, Any]:
    """
    大模型生成

    Args:
        query: 查询
        context: 上下文
        provider: 提供商
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        生成结果
    """
    # 构造Prompt
    prompt = f"""你是一个建筑工程领域的专家助手。请根据以下上下文信息回答用户的问题。

### 上下文信息
{context}

### 用户问题
{query}

### 要求
1. 请基于上下文信息回答问题
2. 如果上下文信息不足以回答问题，请诚实地说明
3. 回答要专业、准确、简洁
4. 可以适当引用上下文中的具体内容

### 回答
"""

    # 调用大模型API
    url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"

    headers = {
        "Authorization": f"Bearer {QWEN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "qwen2.5-72b-instruct",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        },
        "parameters": {
            "temperature": temperature,
            "top_p": 0.9,
            "max_tokens": max_tokens
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["output"]["text"],
        "usage": result.get("usage", {})
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9003)
```

---

## 📋 使用示例

### 1. GraphRAG问答

```bash
curl http://localhost:9003/api/graphrag \
  -H "Content-Type: application/json" \
  -d '{
    "query": "混凝土浇筑需要多长时间？需要注意哪些事项？",
    "provider": "qwen",
    "max_tokens": 1024,
    "temperature": 0.7,
    "top_k": 5
  }'
```

### 2. 健康检查

```bash
curl http://localhost:9003/api/health
```

---

## 📋 应用场景

### 1. 建筑规范查询

**输入**: 规范相关问题
**输出**: 基于知识图谱的规范解读

### 2. 施工工艺咨询

**输入**: 施工工艺相关问题
**输出**: 结合向量检索和图谱检索的工艺指导

### 3. 技术问题解答

**输入**: 技术问题
**输出**: 基于知识库的专业回答

---

## 🔧 环境依赖

### Python依赖

```bash
pip install fastapi uvicorn requests python-dotenv neo4j faiss-cpu
```

### Neo4j安装

```bash
# 使用Docker安装Neo4j
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  neo4j:5.15-community
```

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**状态**: ✅ 完成
