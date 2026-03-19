"""
FastAPI应用主入口
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from contextlib import asynccontextmanager

from app.config import settings
from app.models import ErrorResponse, ResponseMeta
from app.routes import concepts, search_mappings
from datetime import datetime
import uuid


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时执行
    print(f"\n{'='*60}")
    print(f"🚀 {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"📝 {settings.APP_DESCRIPTION}")
    print(f"{'='*60}\n")
    
    yield
    
    # 关闭时执行
    print(f"\n{'='*60}")
    print(f"👋 {settings.APP_NAME} is shutting down...")
    print(f"{'='*60}\n")


# 创建FastAPI应用
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url=settings.DOCS_URL,
    redoc_url=settings.REDOC_URL,
    openapi_url=settings.OPENAPI_URL,
    lifespan=lifespan
)


# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 注册路由
app.include_router(
    concepts.router,
    prefix=settings.API_PREFIX
)

app.include_router(
    search_mappings.router,
    prefix=settings.API_PREFIX
)


# ========== 异常处理 ==========

@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    """HTTP异常处理"""
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            code=exc.status_code,
            message=exc.detail,
            error={"type": "HTTPException", "details": str(exc)},
            meta=ResponseMeta(
                timestamp=datetime.utcnow(),
                request_id=str(uuid.uuid4())
            )
        ).dict()
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    """请求验证异常处理"""
    return JSONResponse(
        status_code=422,
        content=ErrorResponse(
            code=422,
            message="Validation error",
            error={
                "type": "ValidationError",
                "details": str(exc.errors())
            },
            meta=ResponseMeta(
                timestamp=datetime.utcnow(),
                request_id=str(uuid.uuid4())
            )
        ).dict()
    )


# ========== 健康检查端点 ==========

@app.get("/", tags=["Health"])
async def root():
    """根路径"""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": settings.APP_DESCRIPTION,
        "docs": settings.DOCS_URL,
        "redoc": settings.REDOC_URL
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


# ========== 运行说明 ==========

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )
