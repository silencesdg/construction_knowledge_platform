# 🔧 OCR服务（云端API版本）

**项目**: 建筑工程知识底座
**服务**: OCR服务
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 服务概述

### 功能

支持图像文字识别、文档识别、表格识别等OCR功能。

### 技术选型

| API | 模型 | 说明 |
|-----|------|------|
| 百川智能 | Baichuan-OCR | 高精度OCR |
| 阿里云通义千问 | Qwen-OCR | 通用OCR |

**推荐**: 百川智能OCR

---

## 🏗️ FastAPI服务实现

```python
"""
OCR服务（云端API版本）
"""
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List, Dict, Any
import requests
import base64
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

app = FastAPI(title="OCR Service (Cloud API)")

# API配置
BAICHUAN_API_KEY = os.getenv("BAICHUAN_API_KEY", "")
QWEN_OCR_API_KEY = os.getenv("QWEN_API_KEY", "")

class OCRRequest(BaseModel):
    """OCR请求"""
    image_url: str
    provider: str = "baichuan"  # baichuan | qwen
    language: str = "zh"  # zh | en | mix

class OCRResponse(BaseModel):
    """OCR响应"""
    text: str
    confidence: float
    provider: str
    usage: Dict[str, Any]

class HealthResponse(BaseModel):
    """健康检查响应"""
    status: str
    providers: Dict[str, bool]

@app.get("/api/health", response_model=HealthResponse)
async def health_check():
    """健康检查"""
    providers = {
        "baichuan": bool(BAICHUAN_API_KEY),
        "qwen": bool(QWEN_OCR_API_KEY)
    }

    return HealthResponse(
        status="healthy",
        providers=providers
    )

@app.post("/api/ocr-url", response_model=OCRResponse)
async def ocr_url(request: OCRRequest) -> OCRResponse:
    """
    OCR识别（URL方式）

    Args:
        request: OCR请求

    Returns:
        OCR响应
    """
    try:
        # 验证请求
        if not request.image_url:
            raise HTTPException(status_code=400, detail="image_url is required")

        # 根据provider选择API
        if request.provider == "baichuan":
            result = await _call_baichuan_ocr_api(
                image_url=request.image_url,
                language=request.language
            )
            usage = {"provider": "baichuan"}

        elif request.provider == "qwen":
            result = await _call_qwen_ocr_api(
                image_url=request.image_url,
                language=request.language
            )
            usage = {"provider": "qwen"}

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {request.provider}")

        return OCRResponse(
            text=result["text"],
            confidence=result.get("confidence", 0.0),
            provider=request.provider,
            usage={**usage, **result.get("usage", {})}
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR failed: {str(e)}")

@app.post("/api/ocr-upload")
async def ocr_upload(
    file: UploadFile = File(...),
    provider: str = "baichuan",
    language: str = "zh"
):
    """
    OCR识别（上传方式）

    Args:
        file: 图像文件
        provider: API提供商
        language: 语言

    Returns:
        OCR响应
    """
    try:
        # 读取图像文件
        image_data = await file.read()

        # 转换为base64
        image_base64 = base64.b64encode(image_data).decode('utf-8')

        # 根据provider选择API
        if provider == "baichuan":
            result = await _call_baichuan_ocr_api_base64(
                image_base64=image_base64,
                language=language
            )
            usage = {"provider": "baichuan"}

        elif provider == "qwen":
            result = await _call_qwen_ocr_api_base64(
                image_base64=image_base64,
                language=language
            )
            usage = {"provider": "qwen"}

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported provider: {provider}")

        return {
            "text": result["text"],
            "confidence": result.get("confidence", 0.0),
            "provider": provider,
            "usage": {**usage, **result.get("usage", {})}
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"OCR failed: {str(e)}")

async def _call_baichuan_ocr_api(
    image_url: str,
    language: str
) -> Dict[str, Any]:
    """
    调用百川智能OCR API（URL方式）

    Args:
        image_url: 图像URL
        language: 语言

    Returns:
        API结果
    """
    url = "https://api.baichuan-ai.com/v1/ocr"

    headers = {
        "Authorization": f"Bearer {BAICHUAN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "image_url": image_url,
        "language": language
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result.get("text", ""),
        "confidence": result.get("confidence", 0.0),
        "usage": result.get("usage", {})
    }

async def _call_qwen_ocr_api(
    image_url: str,
    language: str
) -> Dict[str, Any]:
    """
    调用通义千问OCR API（URL方式）

    Args:
        image_url: 图像URL
        language: 语言

    Returns:
        API结果
    """
    url = "https://dashscope.aliyuncs.com/api/v1/services/ocr/ocr"

    headers = {
        "Authorization": f"Bearer {QWEN_OCR_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "image_url": image_url,
        "language": language
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result.get("text", ""),
        "confidence": result.get("confidence", 0.0),
        "usage": result.get("usage", {})
    }

async def _call_baichuan_ocr_api_base64(
    image_base64: str,
    language: str
) -> Dict[str, Any]:
    """
    调用百川智能OCR API（Base64方式）

    Args:
        image_base64: 图像Base64
        language: 语言

    Returns:
        API结果
    """
    url = "https://api.baichuan-ai.com/v1/ocr"

    headers = {
        "Authorization": f"Bearer {BAICHUAN_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "image": f"data:image/jpeg;base64,{image_base64}",
        "language": language
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result.get("text", ""),
        "confidence": result.get("confidence", 0.0),
        "usage": result.get("usage", {})
    }

async def _call_qwen_ocr_api_base64(
    image_base64: str,
    language: str
) -> Dict[str, Any]:
    """
    调用通义千问OCR API（Base64方式）

    Args:
        image_base64: 图像Base64
        language: 语言

    Returns:
        API结果
    """
    url = "https://dashscope.aliyuncs.com/api/v1/services/ocr/ocr"

    headers = {
        "Authorization": f"Bearer {QWEN_OCR_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "image": f"data:image/jpeg;base64,{image_base64}",
        "language": language
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    result = response.json()

    return {
        "text": result.get("text", ""),
        "confidence": result.get("confidence", 0.0),
        "usage": result.get("usage", {})
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9002)
```

---

## 📋 使用示例

### 1. 图像URL识别

```bash
curl http://localhost:9002/api/ocr-url \
  -H "Content-Type: application/json" \
  -d '{
    "image_url": "https://example.com/document.jpg",
    "provider": "baichuan",
    "language": "zh"
  }'
```

### 2. 图像上传识别

```bash
curl http://localhost:9002/api/ocr-upload \
  -F "file=@document.jpg" \
  -F "provider=baichuan" \
  -F "language=zh"
```

### 3. 健康检查

```bash
curl http://localhost:9002/api/health
```

---

## 📋 应用场景

### 1. 建筑规范文档识别

**输入**: 建筑规范PDF/图片
**输出**: 规范内容文本

### 2. 施工图纸文字提取

**输入**: 施工图纸图像
**输出**: 图纸文字内容

### 3. 技术文档数字化

**输入**: 技术文档图像
**输出**: 可编辑的文本

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**状态**: ✅ 完成
