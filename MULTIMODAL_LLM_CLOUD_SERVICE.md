# 🔧 多模态模型服务（云端API版本）

**项目**: 建筑工程知识底座
**服务**: 多模态模型服务
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 服务概述

### 功能

支持图像理解、图像问答、图文生成等多模态能力。

### 技术选型

| API | 模型 | 说明 |
|-----|------|------|
| 阿里云通义千问-VL | Qwen2-VL-72B-Instruct | 多模态大模型 |
| 智谱AI | GLM-4V | 多模态大模型 |

**推荐**: 阿里云通义千问-VL（Qwen2-VL-72B）

---

## 🏗️ FastAPI服务实现

```python
"""
多模态模型服务（云端API版本）
"""
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import requests
import base64
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = FastAPI(title="Multimodal LLM Service (Cloud API)")

# API配置
QWEN_VL_API_KEY = os.getenv("QWEN_API_KEY", "")
ZHIPU_VL_API_KEY = os.getenv("ZHIPU_API_KEY", "")

class ImageQuestionRequest(BaseModel):
    """图像问答请求"""
    image_url: Optional[str] = None
    question: str
    provider: str = "qwen"  # qwen | zhipu
    max_tokens: int = 512
    temperature: float = 0.7

class ImageAnalysisResponse(BaseModel):
    """图像分析响应"""
    analysis: str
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
        "qwen": bool(QWEN_VL_API_KEY),
        "zhipu": bool(ZHIPU_VL_API_KEY)
    }

    return HealthResponse(
        status="healthy",
        providers=providers
    )

@app.post("/api/image-question", response_model=ImageAnalysisResponse)
async def image_question(request: ImageQuestionRequest) -> ImageAnalysisResponse:
    """
    图像问答

    Args:
        request: 图像问答请求

    Returns:
        图像分析响应
    """
    try:
        # 验证请求
        if not request.image_url:
            raise HTTPException(status_code=400, detail="image_url is required")

        # 根据provider选择API
        if request.provider == "qwen":
            result = await _call_qwen_vl_api(
                image_url=request.image_url,
                question=request.question,
                max_tokens=request.max_tokens,
                temperature=request.temperature
            )
            model = "qwen2-vl-72b-instruct"
            usage = {"provider": "qwen"}

        elif request.provider == "zhipu":
            result = await _call_zhipu_vl_api(
                image_url=request.image_url,
                question=request.question,
                max_tokens=request.max_tokens,
                temperature=request.temperature
            )
            model = "glm-4v"
            usage = {"provider": "zhipu"}

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {request.provider}")

        return ImageAnalysisResponse(
            analysis=result["text"],
            provider=request.provider,
            model=model,
            usage={**usage, **result.get("usage", {})}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis failed: {str(e)}")

@app.post("/api/image-upload-question")
async def image_upload_question(
    file: UploadFile = File(...),
    question: str = "",
    provider: str = "qwen",
    max_tokens: int = 512,
    temperature: float = 0.7
):
    """
    图像上传问答

    Args:
        file: 图像文件
        question: 问题
        provider: API提供商
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        图像分析响应
    """
    try:
        # 读取图像文件
        image_data = await file.read()

        # 转换为base64
        image_base64 = base64.b64encode(image_data).decode('utf-8')

        # 根据provider选择API
        if provider == "qwen":
            result = await _call_qwen_vl_api_base64(
                image_base64=image_base64,
                question=question,
                max_tokens=max_tokens,
                temperature=temperature
            )
            model = "qwen2-vl-72b-instruct"
            usage = {"provider": "qwen"}

        elif provider == "zhipu":
            result = await _call_zhipu_vl_api_base64(
                image_base64=image_base64,
                question=question,
                max_tokens=max_tokens,
                temperature=temperature
            )
            model = "glm-4v"
            usage = {"provider": "zhipu"}

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")

        return {
            "analysis": result["text"],
            "provider": provider,
            "model": model,
            "usage": {**usage, **result.get("usage", {})}
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image analysis failed: {str(e)}")

async def _call_qwen_vl_api(
    image_url: str,
    question: str,
    max_tokens: int,
    temperature: float
) -> Dict[str, Any]:
    """
    调用通义千问-VL API（URL方式）

    Args:
        image_url: 图像URL
        question: 问题
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        API结果
    """
    url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation"

    headers = {
        "Authorization": f"Bearer {QWEN_VL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "qwen2-vl-72b-instruct",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "image": image_url
                        },
                        {
                            "text": question
                        }
                    ]
                }
            ]
        },
        "parameters": {
            "temperature": temperature,
            "max_tokens": max_tokens
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["output"]["choices"][0]["message"]["content"][0]["text"],
        "usage": result.get("usage", {})
    }

async def _call_zhipu_vl_api(
    image_url: str,
    question: str,
    max_tokens: int,
    temperature: float
) -> Dict[str, Any]:
    """
    调用智谱AI-VL API（URL方式）

    Args:
        image_url: 图像URL
        question: 问题
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        API结果
    """
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    headers = {
        "Authorization": f"Bearer {ZHIPU_VL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "glm-4v",
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_url
                        }
                    },
                    {
                        "type": "text",
                        "text": question
                    }
                ]
            }
        ],
        "temperature": temperature,
        "max_tokens": max_tokens
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["choices"][0]["message"]["content"],
        "usage": result.get("usage", {})
    }

async def _call_qwen_vl_api_base64(
    image_base64: str,
    question: str,
    max_tokens: int,
    temperature: float
) -> Dict[str, Any]:
    """
    调用通义千问-VL API（Base64方式）

    Args:
        image_base64: 图像Base64
        question: 问题
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        API结果
    """
    url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation"

    headers = {
        "Authorization": f"Bearer {QWEN_VL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "qwen2-vl-72b-instruct",
        "input": {
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "image": f"data:image/jpeg;base64,{image_base64}"
                        },
                        {
                            "text": question
                        }
                    ]
                }
            ]
        },
        "parameters": {
            "temperature": temperature,
            "max_tokens": max_tokens
        }
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result["output"]["choices"][0]["message"]["content"][0]["text"],
        "usage": result.get("usage", {})
    }

async def _call_zhipu_vl_api_base64(
    image_base64: str,
    question: str,
    max_tokens: int,
    temperature: float
) -> Dict[str, Any]:
    """
    调用智谱AI-VL API（Base64方式）

    Args:
        image_base64: 图像Base64
        question: 问题
        max_tokens: 最大token数
        temperature: 温度

    Returns:
        API结果
    """
    url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

    headers = {
        "Authorization": f"Bearer {ZHIPU_VL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "glm-4v",
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    },
                    {
                        "type": "text",
                        "text": question
                    }
                ]
            }
        ],
        "temperature": temperature,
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
    uvicorn.run(app, host="0.0.0.0", port=9001)
```

---

## 📋 使用示例

### 1. 图像URL问答

```bash
curl http://localhost:9001/api/image-question \
  -H "Content-Type: application/json" \
  -d '{
    "image_url": "https://example.com/construction.jpg",
    "question": "请描述这张建筑图纸中的主要构件。",
    "provider": "qwen",
    "max_tokens": 512,
    "temperature": 0.7
  }'
```

### 2. 图像上传问答

```bash
curl http://localhost:9001/api/image-upload-question \
  -F "file=@construction.jpg" \
  -F "question=请描述这张建筑图纸中的主要构件。" \
  -F "provider=qwen" \
  -F "max_tokens=512" \
  -F "temperature=0.7"
```

### 3. 健康检查

```bash
curl http://localhost:9001/api/health
```

---

## 📋 应用场景

### 1. 建筑图纸理解

**输入**: 建筑图纸图像
**输出**: 图纸内容描述、构件识别、施工工艺分析

### 2. 施工现场监控

**输入**: 施工现场照片
**输出**: 施工进度分析、安全隐患检测、质量评估

### 3. 材料识别

**输入**: 材料照片
**输出**: 材料类型识别、规格参数、使用建议

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**状态**: ✅ 完成
