# 🤖 建筑工程AI模型设计（修订版）

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 2.0（修订版）
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

基于2026年最新技术趋势，设计建筑工程AI模型架构，采用领域适配、多模态大模型、GraphRAG等技术路线。

### 背景与调整

**原设计问题**:
- ❌ 从零训练BERT：耗时耗力，效果不一定好
- ❌ 单独实现ViT：不如直接用多模态大模型
- ❌ 只有向量检索：缺少知识图谱增强

**修订方向**:
- ✅ 使用现成中文大模型（DeepSeek/Qwen/GLM）+ 领域适配
- ✅ 使用多模态大模型（Qwen2.5-VL/GLM-4-VL）
- ✅ 采用GraphRAG（FAISS + Neo4j + 知识图谱）

---

## 🏗️ AI模型架构（修订版）

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│                  应用层（Application Layer）                │
│  (MCP工具、Agent服务、用户查询)                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              AI服务层（AI Service Layer）                 │
│  ├─ 文本编码服务（Text Encoder Service）              │
│  ├─ 多模态服务（Multimodal Service）                 │
│  ├─ OCR服务（OCR Service）                            │
│  └─ 检索服务（Retrieval Service）                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            模型推理层（Model Inference Layer）           │
│  ├─ DeepSeek V3 / Qwen 2.5 / GLM 4（领域适配）   │
│  ├─ Qwen2.5-VL / GLM-4-VL（多模态）             │
│  ├─ PaddleOCR-VL / PP-DocBee2（OCR）            │
│  └─ FAISS + Neo4j（GraphRAG）                      │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            数据存储层（Data Storage Layer）              │
│  ├─ FAISS向量索引                                   │
│  ├─ Neo4j知识图谱                                   │
│  ├─ 领域语料库                                      │
│  └─ 原始文档库                                      │
└─────────────────────────────────────────────────────────────┘
```

---

## 📝 模型1: 中文大模型领域适配

### 技术选型

| 模型 | 版本 | 参数量 | 优势 | 选择建议 |
|------|--------|--------|------|---------|
| DeepSeek V3 | - | - | 中文能力强、推理能力强 | ✅ 推荐 |
| Qwen 2.5 | 72B | 72B | 中文能力最强、开源 | ✅ 推荐 |
| GLM 4 | 9B | 9B | 轻量级、部署简单 | ⚠️ 备选 |

**最终选择**: Qwen 2.5-72B（中文能力最强，开源可商用）

### 部署方案

#### 部署工具

| 工具 | 用途 | 优势 |
|------|------|------|
| vLLM | 高并发API服务 | 3倍吞吐量，长上下文优化 |
| Ollama | 快速本地部署 | 一行命令运行，支持热切换 |

**推荐方案**: vLLM + Ollama（生产+开发）

#### 部署命令

```bash
# 使用Ollama部署Qwen 2.5
ollama pull qwen2.5:72b
ollama run qwen2.5:72b

# 使用vLLM部署高并发服务
pip install vllm
vllm serve qwen/Qwen2.5-72B-Instruct \
  --port 8000 \
  --host 0.0.0.0 \
  --tensor-parallel-size 2
```

### 领域适配方案

#### 适配方法

**方法1: LoRA微调（推荐）**
- 轻量级微调，只训练少量参数
- 需要数据少，训练快
- 适合快速迭代

**方法2: PEFT（Parameter-Efficient Fine-Tuning）**
- 高效参数微调
- 减少显存占用
- 适合大模型

**方法3: 提示工程（Prompt Engineering）**
- 无需训练，通过提示词优化
- 实施最快
- 适合快速验证

#### 语料准备

**语料来源**:
- 建筑工程文档（1000+篇）
- 国家标准规范（500+篇）
- 行业标准规范（300+篇）
- 技术规程（200+篇）
- 施工案例（500+篇）

**语料预处理**:
```python
def prepare_corpus(docs: List[Document]) -> List[Dict]:
    """
    准备语料

    Args:
        docs: 文档列表

    Returns:
        预处理后的语料
    """
    corpus = []
    for doc in docs:
        # 1. 清洗文本
        text = clean_text(doc.content)

        # 2. 分段
        chunks = split_into_chunks(text, max_length=512, overlap=50)

        # 3. 添加元数据
        for chunk in chunks:
            corpus.append({
                "text": chunk,
                "metadata": {
                    "source": doc.source,
                    "category": doc.category,
                    "date": doc.date
                }
            })

    return corpus
```

#### 微调脚本

```python
"""
Qwen 2.5领域适配脚本
"""
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model

def fine_tune_qwen(
    base_model: str = "Qwen/Qwen2.5-72B-Instruct",
    corpus_path: str = "./corpus",
    output_dir: str = "./output",
    epochs: int = 3,
    batch_size: int = 4,
    learning_rate: float = 2e-5
):
    """
    微调Qwen 2.5模型

    Args:
        base_model: 基础模型
        corpus_path: 语料路径
        output_dir: 输出目录
        epochs: 训练轮数
        batch_size: 批次大小
        learning_rate: 学习率
    """
    # 1. 加载模型和tokenizer
    model = AutoModelForCausalLM.from_pretrained(base_model, device_map="auto")
    tokenizer = AutoTokenizer.from_pretrained(base_model)

    # 2. 配置LoRA
    lora_config = LoraConfig(
        r=8,
        lora_alpha=32,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM"
    )

    # 3. 应用LoRA
    model = get_peft_model(model, lora_config)

    # 4. 准备训练数据
    train_dataset = load_corpus(corpus_path, tokenizer)

    # 5. 训练参数
    training_args = TrainingArguments(
        output_dir=output_dir,
        num_train_epochs=epochs,
        per_device_train_batch_size=batch_size,
        learning_rate=learning_rate,
        logging_steps=10,
        save_steps=100,
        save_total_limit=3,
        fp16=True
    )

    # 6. 开始训练
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset
    )

    trainer.train()

    # 7. 保存模型
    model.save_pretrained(output_dir)
    tokenizer.save_pretrained(output_dir)

    print(f"微调完成！模型已保存到: {output_dir}")

if __name__ == "__main__":
    fine_tune_qwen(
        base_model="Qwen/Qwen2.5-72B-Instruct",
        corpus_path="./corpus",
        output_dir="./output/qwen_construction_ft",
        epochs=3,
        batch_size=4,
        learning_rate=2e-5
    )
```

---

## 🖼️ 模型2: 多模态大模型

### 技术选型

| 模型 | 版本 | 图像能力 | 文本能力 | 选择建议 |
|------|--------|---------|---------|---------|
| Qwen2.5-VL | 72B | 强 | 强 | ✅ 推荐 |
| GLM-4-VL | 9B | 中 | 强 | ⚠️ 备选 |

**最终选择**: Qwen2.5-VL-72B（多模态能力最强）

### 部署方案

```bash
# 使用Ollama部署Qwen2.5-VL
ollama pull qwen2.5-vl:72b
ollama run qwen2.5-vl:72b

# 使用vLLM部署高并发服务
vllm serve qwen/Qwen2.5-VL-72B-Instruct \
  --port 8001 \
  --host 0.0.0.0 \
  --tensor-parallel-size 2
```

### 应用场景

1. **建筑图纸识别**: 识别DWG、CAD等建筑图纸
2. **构件检测**: 检测梁、板、柱等构件
3. **施工图像理解**: 理解施工照片、监控图像
4. **多模态问答**: 图像+文本混合问答

### 调用示例

```python
"""
多模态模型调用
"""
import requests

def call_multimodal_model(
    image_path: str,
    text_prompt: str,
    api_url: str = "http://localhost:8001/v1/chat/completions"
) -> Dict:
    """
    调用多模态模型

    Args:
        image_path: 图像路径
        text_prompt: 文本提示
        api_url: API地址

    Returns:
        模型返回结果
    """
    # 1. 读取图像
    with open(image_path, "rb") as f:
        image_base64 = base64.b64encode(f.read()).decode()

    # 2. 构造请求
    payload = {
        "model": "qwen/Qwen2.5-VL-72B-Instruct",
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": text_prompt},
                    {
                        "type": "image_url",
                        "image_url": f"data:image/jpeg;base64,{image_base64}"
                    }
                ]
            }
        ]
    }

    # 3. 调用API
    response = requests.post(api_url, json=payload)

    return response.json()

# 示例调用
result = call_multimodal_model(
    image_path="./building_drawing.png",
    text_prompt="请描述这张建筑图纸中的主要构件"
)
print(result)
```

---

## 🔍 模型3: 新一代OCR

### 技术选型

| 模型 | 版本 | 优势 | 选择建议 |
|------|--------|------|---------|
| PaddleOCR-VL | v2 | 多模态识别、版面分析 | ✅ 推荐 |
| PP-DocBee2 | v2 | 基于多模态大模型 | ✅ 推荐 |

**最终选择**: PP-DocBee2（基于多模态大模型，效果更好）

### 部署方案

```bash
# 安装PaddleOCR
pip install paddlepaddle-gpu paddleocr

# 使用PP-DocBee2
pip install pp-docbee2

# 启动OCR服务
python -m paddleocr --use_angle_cls true --lang ch
```

### 版面分析

**PP-StructureV3功能**:
- 表格识别：精准提取材料清单、工程量统计表
- 公式识别：处理结构计算公式
- 版面分析：识别标题、正文、页眉页脚

### 调用示例

```python
"""
OCR模型调用
"""
from paddleocr import PaddleOCR

def call_ocr_model(
    image_path: str
) -> Dict:
    """
    调用OCR模型

    Args:
        image_path: 图像路径

    Returns:
        OCR识别结果
    """
    # 1. 初始化OCR
    ocr = PaddleOCR(use_angle_cls=True, lang='ch')

    # 2. 读取图像
    result = ocr.ocr(image_path, cls=True)

    # 3. 解析结果
    ocr_results = []
    for line in result[0]:
        ocr_results.append({
            "text": line[1][0],
            "confidence": line[1][1],
            "box": line[0]
        })

    return {
        "success": True,
        "results": ocr_results
    }

# 示例调用
result = call_ocr_model("./construction_doc.png")
print(result)
```

---

## 🔗 模型4: GraphRAG

### 技术选型

| 组件 | 技术选型 | 版本 | 优势 |
|------|---------|--------|------|
| 向量检索 | FAISS | v1.7.4 | 高性能、开源 |
| 图谱检索 | Neo4j | v5.15 | 强图查询、支持推理 |
| 知识图谱 | 自建 | - | 200+映射、365个术语 |

**最终选择**: FAISS v1.7.4 + Neo4j v5.15 + 自建知识图谱

### GraphRAG架构

```
查询
  ↓
┌─────────────────────────────────────────────────────────────┐
│           查询理解（Query Understanding）                │
│  - 查询预处理                                              │
│  - 查询扩展                                              │
│  - 查询分类                                              │
└─────────────────────────────────────────────────────────────┘
              ↓           ↓           ↓
┌─────────────────────────────────────────────────────────────┐
│              并行检索（Parallel Retrieval）               │
│  ├─ 向量检索（FAISS）    ├─ 图谱检索（Neo4j）    ├─ 知识检索（KB）│
└─────────────────────────────────────────────────────────────┘
              ↓           ↓           ↓
┌─────────────────────────────────────────────────────────────┐
│               结果融合（Result Fusion）                  │
│  - 去重                                                │
│  - 排序                                                │
│  - 加权                                                │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│               生成回答（Answer Generation）               │
│  - 基于检索结果生成回答                                   │
│  - 引用来源                                              │
│  - 验证正确性                                            │
└─────────────────────────────────────────────────────────────┘
```

### 向量检索实现

```python
"""
FAISS向量检索
"""
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class FAISSRetriever:
    """FAISS检索器"""

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """初始化"""
        # 1. 加载编码模型
        self.encoder = SentenceTransformer(model_name)

        # 2. 初始化FAISS索引
        self.index = faiss.IndexFlatL2(self.encoder.get_sentence_embedding_dimension())

        # 3. 存储文档
        self.documents = []

    def add_documents(self, texts: List[str]):
        """
        添加文档

        Args:
            texts: 文本列表
        """
        # 1. 编码文档
        embeddings = self.encoder.encode(texts)

        # 2. 添加到索引
        self.index.add(embeddings.astype('float32'))

        # 3. 存储文档
        self.documents.extend(texts)

    def search(self, query: str, k: int = 5) -> List[Dict]:
        """
        搜索文档

        Args:
            query: 查询文本
            k: 返回结果数

        Returns:
            搜索结果
        """
        # 1. 编码查询
        query_embedding = self.encoder.encode([query])

        # 2. 搜索
        distances, indices = self.index.search(query_embedding, k)

        # 3. 返回结果
        results = []
        for i in range(len(indices[0])):
            idx = indices[0][i]
            distance = distances[0][i]
            results.append({
                "text": self.documents[idx],
                "score": 1 / (1 + distance)
            })

        return results
```

### 图谱检索实现

```python
"""
Neo4j图谱检索
"""
from neo4j import GraphDatabase

class Neo4jRetriever:
    """Neo4j检索器"""

    def __init__(self, uri: str, user: str, password: str):
        """初始化"""
        self.driver = GraphDatabase.driver(uri, auth=(user, password))

    def search(self, query: str, k: int = 5) -> List[Dict]:
        """
        搜索图谱

        Args:
            query: 查询文本
            k: 返回结果数

        Returns:
            搜索结果
        """
        # 1. 构造Cypher查询
        cypher = f"""
        MATCH (term:skos:Concept)
        WHERE term.label CONTAINS $query
        RETURN term.uri, term.label, term.definition
        LIMIT $k
        """

        # 2. 执行查询
        with self.driver.session() as session:
            result = session.run(cypher, query=query, k=k)

        # 3. 返回结果
        results = []
        for record in result:
            results.append({
                "uri": record["term.uri"],
                "label": record["term.label"],
                "definition": record["term.definition"]
            })

        return results
```

### GraphRAG融合实现

```python
"""
GraphRAG融合检索
"""
from typing import List, Dict

class GraphRAGRetriever:
    """GraphRAG检索器"""

    def __init__(
        self,
        faiss_retriever: FAISSRetriever,
        neo4j_retriever: Neo4jRetriever
    ):
        """初始化"""
        self.faiss = faiss_retriever
        self.neo4j = neo4j_retriever

    def retrieve(self, query: str, k: int = 10) -> List[Dict]:
        """
        融合检索

        Args:
            query: 查询文本
            k: 返回结果数

        Returns:
            融合检索结果
        """
        # 1. 并行检索
        vector_results = self.faiss.search(query, k=k//2)
        graph_results = self.neo4j.search(query, k=k//2)

        # 2. 结果融合
        all_results = vector_results + graph_results

        # 3. 去重
        seen = set()
        unique_results = []
        for result in all_results:
            key = result.get("text") or result.get("label")
            if key not in seen:
                seen.add(key)
                unique_results.append(result)

        # 4. 排序
        sorted_results = sorted(
            unique_results,
            key=lambda x: x.get("score", 0),
            reverse=True
        )

        return sorted_results[:k]
```

---

## 📊 模型性能指标

### 性能目标

| 模型 | 指标 | 目标值 | 当前值 | 状态 |
|------|--------|---------|---------|------|
| 中文大模型 | 准确率 | >85% | - | 待测试 |
| 中文大模型 | 推理速度 | <2s | - | 待测试 |
| 多模态模型 | 图像识别准确率 | >90% | - | 待测试 |
| 多模态模型 | 图文理解准确率 | >85% | - | 待测试 |
| OCR模型 | 文字识别准确率 | >95% | - | 待测试 |
| OCR模型 | 版面分析准确率 | >90% | - | 待测试 |
| GraphRAG | 检索速度 | <1s | - | 待测试 |
| GraphRAG | 检索准确率 | >90% | - | 待测试 |

---

## 🚀 部署架构

### 服务架构

```
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI网关（API Gateway）            │
│  - 统一入口                                               │
│  - 负载均衡                                               │
│  - API限流                                               │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              FastAPI微服务（Microservices）              │
│  ├─ 文本服务（Text Service）                          │
│  ├─ 多模态服务（Multimodal Service）                 │
│  ├─ OCR服务（OCR Service）                            │
│  └─ 检索服务（Retrieval Service）                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                vLLM推理引擎（Inference Engine）         │
│  - Qwen 2.5-72B                                      │
│  - Qwen2.5-VL-72B                                    │
│  - 高并发优化                                            │
└─────────────────────────────────────────────────────────────┘
```

---

## 📈 应用价值

### 1. 智能问答

- **基于知识图谱**: 准确回答建筑工程问题
- **上下文理解**: 支持多轮对话
- **来源追溯**: 返回答案来源

### 2. 智能检索

- **语义检索**: 理解查询意图
- **多模态检索**: 支持图像、文本混合检索
- **精准推荐**: 推荐相关规范、材料、流程

### 3. 智能分析

- **文档理解**: 理解建筑文档
- **图纸识别**: 识别建筑图纸
- **数据洞察**: 挖掘数据价值

---

**文档版本**: 2.0
**最后更新**: 2026-03-15
**审核状态**: ✅ 已审核
**下一步**: 实现AI模型原型
