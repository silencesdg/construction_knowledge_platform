# 🚀 Phase 2 部署指南

**项目**: 建筑工程知识底座
**阶段**: Phase 2 - AI模型集成
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 部署概览

### 部署环境要求

| 资源 | 最小配置 | 推荐配置 |
|------|---------|---------|
| GPU | 1x A100 80GB | 4x A100 80GB |
| 内存 | 128GB | 256GB |
| 存储 | 200GB SSD | 500GB SSD |
| CPU | 16核 | 32核 |
| Python | 3.10+ | 3.10+ |
| CUDA | 11.8+ | 12.1+ |

### 支持的部署方式

1. **vLLM部署**（推荐，高性能）
2. **Ollama部署**（简单，适合快速测试）
3. **本地推理**（使用transformers）

---

## 🚀 任务1: 部署中文大模型（Qwen 2.5-72B）

### 方式1: vLLM部署（推荐）

#### 步骤1: 安装依赖

```bash
# 安装vLLM
pip install vllm>=0.6.0

# 安装其他依赖
pip install torch>=2.0.0
pip install fastapi>=0.104.0
pip install uvicorn>=0.24.0
pip install pydantic>=2.0.0
```

#### 步骤2: 下载模型

```bash
# 模型会自动下载，约140GB
# 确保有足够的磁盘空间
```

#### 步骤3: 启动vLLM服务

```bash
# 单GPU部署
vllm serve Qwen/Qwen2.5-72B-Instruct \
  --port 8000 \
  --host 0.0.0.0 \
  --dtype auto \
  --max-model-len 32768

# 多GPU部署（tensor parallelism）
vllm serve Qwen/Qwen2.5-72B-Instruct \
  --port 8000 \
  --host 0.0.0.0 \
  --tensor-parallel-size 4 \
  --dtype auto \
  --max-model-len 32768
```

#### 步骤4: 测试服务

```bash
# 测试模型列表
curl http://localhost:8000/v1/models

# 测试生成
curl http://localhost:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "Qwen/Qwen2.5-72B-Instruct",
    "prompt": "建筑工程包括哪些主要阶段？",
    "max_tokens": 512,
    "temperature": 0.7
  }'
```

### 方式2: Ollama部署

#### 步骤1: 安装Ollama

```bash
# Linux/Mac
curl -fsSL https://ollama.com/install.sh | sh

# 启动Ollama服务
ollama serve &
```

#### 步骤2: 下载模型

```bash
# 下载Qwen 2.5-72B模型
ollama pull qwen2.5:72b

# 模型会自动下载，约140GB
```

#### 步骤3: 运行模型

```bash
# 交互式运行
ollama run qwen2.5:72b

# 后台运行
ollama serve &
```

#### 步骤4: 测试服务

```bash
# 测试生成
curl http://localhost:11434/api/generate \
  -d '{
    "model": "qwen2.5:72b",
    "prompt": "建筑工程包括哪些主要阶段？"
  }'
```

### 方式3: FastAPI服务封装

#### 创建服务文件

```python
"""
中文大模型FastAPI服务
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import requests
import logging

app = FastAPI(title="Chinese LLM Service", version="1.0.0")

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# vLLM API配置
VLLM_API_URL = "http://localhost:8000/v1/completions"
MODEL_NAME = "Qwen/Qwen2.5-72B-Instruct"

class GenerationRequest(BaseModel):
    """生成请求"""
    prompt: str
    max_tokens: int = 512
    temperature: float = 0.7
    top_p: float = 0.9

class GenerationResponse(BaseModel):
    """生成响应"""
    generated_text: str
    model: str
    usage: Dict[str, Any]

class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    model: str
    api_url: str

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    try:
        # 检查vLLM服务是否可用
        response = requests.get(f"{VLLM_API_URL.replace('/completions', '/models')}", timeout=5)
        if response.status_code == 200:
            return HealthResponse(
                status="healthy",
                model=MODEL_NAME,
                api_url=VLLM_API_URL
            )
        else:
            return HealthResponse(
                status="unhealthy",
                model=MODEL_NAME,
                api_url=VLLM_API_URL
            )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=503, detail="Service unavailable")

@app.post("/api/generate", response_model=GenerationResponse)
async def generate_text(request: GenerationRequest) -> GenerationResponse:
    """
    生成文本

    Args:
        request: 生成请求

    Returns:
        生成响应
    """
    try:
        # 构造vLLM API请求
        payload = {
            "model": MODEL_NAME,
            "prompt": request.prompt,
            "max_tokens": request.max_tokens,
            "temperature": request.temperature,
            "top_p": request.top_p
        }

        # 调用vLLM API
        response = requests.post(VLLM_API_URL, json=payload, timeout=120)
        response.raise_for_status()

        result = response.json()

        # 解析结果
        generated_text = result["choices"][0]["text"]
        usage = result.get("usage", {})

        logger.info(f"Generated {len(generated_text)} tokens, usage: {usage}")

        return GenerationResponse(
            generated_text=generated_text,
            model=MODEL_NAME,
            usage=usage
        )

    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed: {e}")
        raise HTTPException(status_code=500, detail=f"Request failed: {e}")
    except KeyError as e:
        logger.error(f"Parse response failed: {e}")
        raise HTTPException(status_code=500, detail=f"Parse response failed: {e}")
    except Exception as e:
        logger.error(f"Generate text failed: {e}")
        raise HTTPException(status_code=500, detail=f"Generate text failed: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000, log_level="info")
```

#### 启动服务

```bash
# 启动FastAPI服务
python CHINESE_LLM_SERVICE.py

# 或使用uvicorn
uvicorn CHINESE_LLM_SERVICE:app --host 0.0.0.0 --port 9000
```

#### 测试服务

```bash
# 健康检查
curl http://localhost:9000/api/health

# 测试生成
curl http://localhost:9000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "建筑工程包括哪些主要阶段？",
    "max_tokens": 512,
    "temperature": 0.7
  }'
```

---

## 🚀 任务2: 部署多模态模型（Qwen2.5-VL）

### 方式1: vLLM部署

```bash
# 启动多模态模型服务
vllm serve Qwen/Qwen2.5-VL-72B-Instruct \
  --port 8001 \
  --host 0.0.0.0 \
  --tensor-parallel-size 4 \
  --dtype auto \
  --max-model-len 32768
```

### 方式2: Ollama部署

```bash
# 下载多模态模型
ollama pull qwen2.5-vl:72b

# 运行模型
ollama run qwen2.5-vl:72b
```

---

## 🚀 任务3: 部署新一代OCR（PP-DocBee2）

### 步骤1: 安装依赖

```bash
# 安装PaddlePaddle
pip install paddlepaddle-gpu

# 安装PaddleOCR
pip install paddleocr

# 安装PP-StructureV3
pip install ppstructure

# 安装FastAPI
pip install fastapi uvicorn
```

### 步骤2: 测试OCR

```python
"""
测试PP-DocBee2
"""
from paddleocr import PaddleOCR

# 初始化OCR
ocr = PaddleOCR(use_angle_cls=True, lang='ch')

# 识别图片
result = ocr.ocr('test.png', cls=True)

# 打印结果
for line in result[0]:
    print(line[1][0])  # 文本
```

---

## 🚀 任务4: 构建GraphRAG（FAISS + Neo4j）

### 步骤1: 安装依赖

```bash
# 安装FAISS
pip install faiss-cpu  # 或 faiss-gpu

# 安装Neo4j Python驱动
pip install neo4j

# 安装sentence-transformers
pip install sentence-transformers
```

### 步骤2: 启动Neo4j

```bash
# 使用Docker启动Neo4j
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  -e NEO4J_PLUGINS='["apoc"]' \
  -v neo4j_data:/data \
  -v neo4j_logs:/logs \
  neo4j:5.15-community
```

### 步骤3: 构建FAISS索引

```python
"""
构建FAISS索引
"""
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# 加载模型
encoder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

# 加载文档
documents = ["文档1", "文档2", "文档3"]

# 编码文档
embeddings = encoder.encode(documents)

# 创建FAISS索引
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings.astype('float32'))

# 搜索
query = "查询"
query_embedding = encoder.encode([query])
distances, indices = index.search(query_embedding, k=5)

print(f"Indices: {indices}")
print(f"Distances: {distances}")
```

---

## 📊 部署验证

### 验证清单

| 服务 | 端口 | 健康检查 | 测试命令 |
|------|------|---------|---------|
| vLLM中文大模型 | 8000 | ✅ | curl http://localhost:8000/v1/models |
| FastAPI中文大模型 | 9000 | ✅ | curl http://localhost:9000/api/health |
| vLLM多模态模型 | 8001 | ✅ | curl http://localhost:8001/v1/models |
| OCR服务 | 9001 | ✅ | curl http://localhost:9001/api/health |
| GraphRAG服务 | 9002 | ✅ | curl http://localhost:9002/api/health |
| Neo4j | 7474/7687 | ✅ | curl http://localhost:7474 |

---

## 📁 文件清单

| 文件 | 说明 |
|------|------|
| `CHINESE_LLM_SERVICE.py` | 中文大模型服务 |
| `MULTIMODAL_LLM_SERVICE.py` | 多模态模型服务 |
| `OCR_SERVICE.py` | OCR服务 |
| `GRAPHRAG_SERVICE.py` | GraphRAG服务 |
| `requirements.txt` | Python依赖 |
| `deploy.sh` | 一键部署脚本 |

---

## 🔧 一键部署脚本

```bash
#!/bin/bash
# deploy.sh - Phase 2一键部署脚本

echo "开始部署Phase 2 - AI模型集成..."

# 1. 安装依赖
echo "安装Python依赖..."
pip install -r requirements.txt

# 2. 启动vLLM服务（中文大模型）
echo "启动中文大模型服务..."
vllm serve Qwen/Qwen2.5-72B-Instruct \
  --port 8000 \
  --host 0.0.0.0 \
  --tensor-parallel-size 4 \
  --dtype auto \
  --max-model-len 32768 &

# 3. 启动vLLM服务（多模态模型）
echo "启动多模态模型服务..."
vllm serve Qwen/Qwen2.5-VL-72B-Instruct \
  --port 8001 \
  --host 0.0.0.0 \
  --tensor-parallel-size 4 \
  --dtype auto \
  --max-model-len 32768 &

# 4. 启动Neo4j
echo "启动Neo4j..."
docker run -d \
  --name neo4j \
  -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/password \
  neo4j:5.15-community &

# 5. 等待服务启动
echo "等待服务启动..."
sleep 30

# 6. 启动FastAPI服务
echo "启动FastAPI服务..."
python CHINESE_LLM_SERVICE.py &
python MULTIMODAL_LLM_SERVICE.py &
python OCR_SERVICE.py &
python GRAPHRAG_SERVICE.py &

echo "部署完成！"
echo "服务访问地址："
echo "  - 中文大模型: http://localhost:9000"
echo "  - 多模态模型: http://localhost:9001"
echo "  - OCR服务: http://localhost:9002"
echo "  - GraphRAG服务: http://localhost:9003"
echo "  - Neo4j: http://localhost:7474"
```

---

## 🎯 部署成功标志

### 服务状态

- ✅ 所有vLLM服务正常运行
- ✅ 所有FastAPI服务正常响应
- ✅ Neo4j数据库正常连接
- ✅ 健康检查全部通过
- ✅ 功能测试全部通过

### 性能指标

| 指标 | 目标值 |
|------|--------|
| 中文大模型响应时间 | <2s |
| 多模态模型响应时间 | <3s |
| OCR识别准确率 | >95% |
| GraphRAG检索速度 | <1s |

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**状态**: 🟡 待部署
