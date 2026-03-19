# 🚀 Phase 2 云端API部署方案

**项目**: 建筑工程知识底座
**阶段**: Phase 2 - AI模型集成
**版本**: 2.0（云端API版）
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 部署方案调整

### 调整原因

**原方案**: 本地部署大模型（vLLM、Ollama）
**新方案**: 调用云端大模型API

**优势**:
- ✅ 无需GPU环境
- ✅ 无需下载模型（140GB）
- ✅ 无需复杂配置
- ✅ 快速启动
- ✅ 按量付费

---

## 🏗️ 云端API架构

### 整体架构

```
┌─────────────────────────────────────────────────────────────┐
│              应用层（Application Layer）                │
│  (用户查询、Agent服务、MCP工具)                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            FastAPI服务层（FastAPI Service Layer）         │
│  ├─ 中文大模型服务（Chinese LLM Service）           │
│  ├─ 多模态模型服务（Multimodal Service）             │
│  ├─ OCR服务（OCR Service）                            │
│  └─ GraphRAG服务（GraphRAG Service）               │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            云端API层（Cloud API Layer）                │
│  ├─ 阿里云通义千问（Qwen API）                         │
│  ├─ 智谱AI GLM API                                  │
│  ├─ 百川智能API                                      │
│  └─ 其他云端API                                       │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔗 云端API配置

### 1. 阿里云通义千问API

**API信息**:
- **API名称**: 阿里云通义千问
- **模型**: Qwen 2.5-72B-Instruct
- **Endpoint**: https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation
- **认证方式**: API Key

**配置示例**:
```yaml
qwen_api:
  endpoint: "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
  api_key: "YOUR_QWEN_API_KEY"  # 需要填写
  model: "qwen2.5-72b-instruct"
  timeout: 60
  max_retries: 3
```

**Python调用示例**:
```python
import requests
import json

def call_qwen_api(prompt: str, api_key: str) -> str:
    """
    调用通义千问API

    Args:
        prompt: 提示词
        api_key: API密钥

    Returns:
        生成结果
    """
    url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"

    headers = {
        "Authorization": f"Bearer {api_key}",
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
            "temperature": 0.7,
            "top_p": 0.9,
            "max_tokens": 512
        }
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    return result["output"]["text"]
```

### 2. 智谱AI GLM API

**API信息**:
- **API名称**: 智谱AI
- **模型**: GLM-4
- **Endpoint**: https://open.bigmodel.cn/api/paas/v4/chat/completions
- **认证方式**: API Key

**配置示例**:
```yaml
zhipu_api:
  endpoint: "https://open.bigmodel.cn/api/paas/v4/chat/completions"
  api_key: "YOUR_ZHIPU_API_KEY"  # 需要填写
  model: "glm-4"
  timeout: 60
  max_retries: 3
```

**Python调用示例**:
```python
import requests
import json

def call_zhipu_api(prompt: str, api_key: str) -> str:
    """
    调用智谱AI API

    Args:
        prompt: 提示词
        api_key: API密钥

    Returns:
        生成结果
    """
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "glm-4",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "top_p": 0.9,
        "max_tokens": 512
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]
```

### 3. 百川智能API

**API信息**:
- **API名称**: 百川智能
- **模型**: Baichuan2-53B
- **Endpoint**: https://api.baichuan-ai.com/v1/chat/completions
- **认证方式**: API Key

**配置示例**:
```yaml
baichuan_api:
  endpoint: "https://api.baichuan-ai.com/v1/chat/completions"
  api_key: "YOUR_BAICHUAN_API_KEY"  # 需要填写
  model: "Baichuan2-Turbo"
  timeout: 60
  max_retries: 3
```

---

## 🔧 FastAPI服务实现

### 1. 中文大模型服务

```python
"""
中文大模型服务（云端API版本）
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = FastAPI(title="Chinese LLM Service (Cloud API)")

# API配置
QWEN_API_KEY = os.getenv("QWEN_API_KEY", "")
ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY", "")
BAICHUAN_API_KEY = os.getenv("BAICHUAN_API_KEY", "")

class GenerationRequest(BaseModel):
    """生成请求"""
    prompt: str
    provider: str = "qwen"  # qwen | zhipu | baichuan
    max_tokens: int = 512
    temperature: float = 0.7
    top_p: float = 0.9

class GenerationResponse(BaseModel):
    """生成响应"""
    generated_text: str
    provider: str
    model: str
    usage: Dict[str, Any]

class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    providers: Dict[str, bool]

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    providers = {
        "qwen": bool(QWEN_API_KEY),
        "zhipu": bool(ZHIPU_API_KEY),
        "baichuan": bool(BAICHUAN_API_KEY)
    }

    return HealthResponse(
        status="healthy",
        providers=providers
    )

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
        # 根据provider选择API
        if request.provider == "qwen":
            result = await _call_qwen_api(
                prompt=request.prompt,
                max_tokens=request.max_tokens,
                temperature=request.temperature,
                top_p=request.top_p
            )
            model = "qwen2.5-72b-instruct"
            usage = {"provider": "qwen"}

        elif request.provider == "zhipu":
            result = await _call_zhipu_api(
                prompt=request.prompt,
                max_tokens=request.max_tokens,
                temperature=request.temperature,
                top_p=request.top_p
            )
            model = "glm-4"
            usage = {"provider": "zhipu"}

        elif request.provider == "baichuan":
            result = await _call_baichuan_api(
                prompt=request.prompt,
                max_tokens=request.max_tokens,
                temperature=request.temperature,
                top_p=request.top_p
            )
            model = "Baichuan2-Turbo"
            usage = {"provider": "baichuan"}

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {request.provider}")

        return GenerationResponse(
            generated_text=result["text"],
            provider=request.provider,
            model=model,
            usage={**usage, **result.get("usage", {})}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

async def _call_qwen_api(
    prompt: str,
    max_tokens: int,
    temperature: float,
    top_p: float
) -> Dict[str, Any]:
    """
    调用通义千问API

    Args:
        prompt: 提示词
        max_tokens: 最大token数
        temperature: 温度
        top_p: top_p

    Returns:
        API结果
    """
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
            "top_p": top_p,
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

async def _call_zhipu_api(
    prompt: str,
    max_tokens: int,
    temperature: float,
    top_p: float
) -> Dict[str, Any]:
    """
    调用智谱AI API

    Args:
        prompt: 提示词
        max_tokens: 最大token数
        temperature: 温度
        top_p: top_p

    Returns:
        API结果
    """
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    headers = {
        "Authorization": f"Bearer {ZHIPU_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "glm-4",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens": max_tokens
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["choices"][0]["message"]["content"],
        "usage": result.get("usage", {})
    }

async def _call_baichuan_api(
    prompt: str,
    max_tokens: int,
    temperature: float,
    top_p: float
) -> Dict[str, Any]:
    """
    调用百川智能API

    Args:
        prompt: 提示词
        max_tokens: 最大token数
        temperature: 温度
        top_p: top_p

    Returns:
        API结果
    """
    url = "https://api.baichuan-ai.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {BAICHUAN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "Baichuan2-Turbo",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": temperature,
        "top_p": top_p,
        "max_tokens": max_tokens
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["choices"][0]["message"]["content"],
        "usage": result.get("usage", {})
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)
```

### 2. 环境变量配置

创建`.env`文件：
```env
# 通义千问API
QWEN_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# 智谱AI API
ZHIPU_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# 百川智能API
BAICHUAN_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## 📋 Phase 2任务调整

### 调整后的任务清单

| 序号 | 任务 | 原方案 | 新方案 | 状态 |
|------|------|--------|--------|------|
| 1 | 中文大模型 | 本地部署 | 云端API | 🟡 进行中 |
| 2 | 多模态模型 | 本地部署 | 云端API | ⏳ 待开始 |
| 3 | OCR服务 | 本地部署 | 云端API | ⏳ 待开始 |
| 4 | GraphRAG | 本地FAISS+Neo4j | 云端API+本地向量 | ⏳ 待开始 |

---

## 🚀 部署步骤

### 步骤1: 创建配置文件

```bash
# 创建.env文件
cat > .env << EOF
# 通义千问API
QWEN_API_KEY=YOUR_QWEN_API_KEY

# 智谱AI API
ZHIPU_API_KEY=YOUR_ZHIPU_API_KEY

# 百川智能API
BAICHUAN_API_KEY=YOUR_BAICHUAN_API_KEY
EOF
```

### 步骤2: 创建服务文件

```bash
# 创建中文大模型服务
cat > CHINESE_LLM_CLOUD_SERVICE.py << 'EOF'
# （上面的Python代码）
EOF
```

### 步骤3: 安装依赖

```bash
pip install fastapi uvicorn requests python-dotenv
```

### 步骤4: 启动服务

```bash
python CHINESE_LLM_CLOUD_SERVICE.py
```

### 步骤5: 测试服务

```bash
# 健康检查
curl http://localhost:9000/api/health

# 测试生成
curl http://localhost:9000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "建筑工程包括哪些主要阶段？",
    "provider": "qwen",
    "max_tokens": 512,
    "temperature": 0.7
  }'
```

---

## 📊 API选择建议

| API | 模型 | 优势 | 推荐度 |
|-----|------|------|--------|
| 阿里云通义千问 | Qwen 2.5-72B | 中文能力强、性价比高 | ⭐⭐⭐⭐⭐ |
| 智谱AI | GLM-4 | 性能强大 | ⭐⭐⭐⭐ |
| 百川智能 | Baichuan2-53B | 成本低 | ⭐⭐⭐⭐ |

**推荐**: 阿里云通义千问（Qwen 2.5-72B）

---

**文档版本**: 2.0
**最后更新**: 2026-03-14
**状态**: 🟡 进行中
