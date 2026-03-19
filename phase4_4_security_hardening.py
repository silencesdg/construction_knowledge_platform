# Phase 4.4 - 安全加固
# 目标: 实现API安全、数据安全、用户隐私保护
# 作者: 三德子 🐈
# 日期: 2026-03-16

import os
import json
import secrets
import hashlib
import jwt
from datetime import datetime, timedelta
from functools import wraps
from typing import Optional, Dict, Any
from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from cryptography.fernet import Fernet
import redis
import logging
from pathlib import Path

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SecurityConfig:
    """安全配置"""
    
    # JWT配置
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', secrets.token_urlsafe(32))
    JWT_ALGORITHM = 'HS256'
    JWT_EXPIRE_HOURS = 24
    
    # 加密配置
    ENCRYPTION_KEY = os.getenv('ENCRYPTION_KEY', Fernet.generate_key())
    
    # Redis配置（用于限流）
    REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
    REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
    REDIS_DB = int(os.getenv('REDIS_DB', 0))
    
    # 限流配置
    RATE_LIMIT_PER_MINUTE = 60
    RATE_LIMIT_PER_HOUR = 1000
    
    # IP白名单
    IP_WHITELIST = os.getenv('IP_WHITELIST', '').split(',') if os.getenv('IP_WHITELIST') else []
    
    # CORS配置
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')


class TokenManager:
    """Token管理器"""
    
    def __init__(self, config: SecurityConfig):
        self.config = config
        self.secret_key = config.JWT_SECRET_KEY
        self.algorithm = config.JWT_ALGORITHM
        self.expire_hours = config.JWT_EXPIRE_HOURS
    
    def generate_token(self, user_id: str, payload: Optional[Dict] = None) -> str:
        """生成JWT Token"""
        try:
            now = datetime.utcnow()
            exp = now + timedelta(hours=self.expire_hours)
            
            jwt_payload = {
                'sub': user_id,
                'iat': now.timestamp(),
                'exp': exp.timestamp(),
                **(payload or {})
            }
            
            token = jwt.encode(jwt_payload, self.secret_key, algorithm=self.algorithm)
            logger.info(f"Token generated for user: {user_id}")
            return token
        except Exception as e:
            logger.error(f"Token generation failed: {e}")
            raise
    
    def verify_token(self, token: str) -> Dict:
        """验证JWT Token"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            
            # 检查过期
            if datetime.utcnow().timestamp() > payload.get('exp', 0):
                raise HTTPException(status_code=401, detail="Token expired")
            
            return payload
        except jwt.ExpiredSignatureError:
            logger.warning("Token expired")
            raise HTTPException(status_code=401, detail="Token expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid token: {e}")
            raise HTTPException(status_code=401, detail="Invalid token")
    
    def refresh_token(self, token: str) -> str:
        """刷新Token"""
        try:
            payload = self.verify_token(token)
            user_id = payload.get('sub')
            return self.generate_token(user_id, {k: v for k, v in payload.items() if k not in ['iat', 'exp']})
        except Exception as e:
            logger.error(f"Token refresh failed: {e}")
            raise


class EncryptionManager:
    """加密管理器"""
    
    def __init__(self, key: bytes):
        self.cipher = Fernet(key)
    
    def encrypt(self, data: str) -> str:
        """加密数据"""
        try:
            encrypted = self.cipher.encrypt(data.encode())
            return encrypted.decode()
        except Exception as e:
            logger.error(f"Encryption failed: {e}")
            raise
    
    def decrypt(self, encrypted_data: str) -> str:
        """解密数据"""
        try:
            decrypted = self.cipher.decrypt(encrypted_data.encode())
            return decrypted.decode()
        except Exception as e:
            logger.error(f"Decryption failed: {e}")
            raise
    
    def encrypt_dict(self, data: Dict) -> str:
        """加密字典数据"""
        return self.encrypt(json.dumps(data))
    
    def decrypt_dict(self, encrypted_data: str) -> Dict:
        """解密字典数据"""
        return json.loads(self.decrypt(encrypted_data))


class RateLimiter:
    """限流器（基于Redis）"""
    
    def __init__(self, config: SecurityConfig):
        self.config = config
        self.redis_client = redis.Redis(
            host=config.REDIS_HOST,
            port=config.REDIS_PORT,
            db=config.REDIS_DB,
            decode_responses=True
        )
    
    def is_allowed(self, key: str, limit: int, window: int) -> bool:
        """检查是否允许请求"""
        try:
            current = self.redis_client.get(key)
            
            if current is None:
                self.redis_client.setex(key, window, 1)
                return True
            
            count = int(current)
            if count >= limit:
                logger.warning(f"Rate limit exceeded for key: {key}")
                return False
            
            self.redis_client.incr(key)
            return True
        except Exception as e:
            logger.error(f"Rate limit check failed: {e}")
            return True  # 失败时允许请求（降级策略）
    
    def check_minute_limit(self, user_id: str) -> bool:
        """检查每分钟限制"""
        key = f"rate_limit:minute:{user_id}"
        return self.is_allowed(key, self.config.RATE_LIMIT_PER_MINUTE, 60)
    
    def check_hourly_limit(self, user_id: str) -> bool:
        """检查每小时限制"""
        key = f"rate_limit:hourly:{user_id}"
        return self.is_allowed(key, self.config.RATE_LIMIT_PER_HOUR, 3600)


class SecurityMiddleware:
    """安全中间件"""
    
    def __init__(self, config: SecurityConfig):
        self.config = config
        self.token_manager = TokenManager(config)
        self.encryption_manager = EncryptionManager(config.ENCRYPTION_KEY)
        self.rate_limiter = RateLimiter(config)
    
    def verify_ip(self, ip: str) -> bool:
        """验证IP白名单"""
        if not self.config.IP_WHITELIST:
            return True
        
        return ip in self.config.IP_WHITELIST
    
    def mask_sensitive_data(self, data: Dict, fields: list = ['password', 'secret', 'token']) -> Dict:
        """脱敏敏感数据"""
        masked_data = data.copy()
        for field in fields:
            if field in masked_data:
                masked_data[field] = '***'
        return masked_data
    
    def log_security_event(self, event_type: str, details: Dict):
        """记录安全事件"""
        event = {
            'timestamp': datetime.utcnow().isoformat(),
            'event_type': event_type,
            'details': details
        }
        logger.info(f"Security event: {json.dumps(event, ensure_ascii=False)}")


class FastAPISecurity:
    """FastAPI安全集成"""
    
    def __init__(self, app: FastAPI, config: SecurityConfig):
        self.app = app
        self.config = config
        self.middleware = SecurityMiddleware(config)
        self.security = HTTPBearer()
    
    def add_security_headers(self):
        """添加安全响应头"""
        @self.app.middleware("http")
        async def add_security_headers_middleware(request, call_next):
            response = await call_next(request)
            
            # 添加安全响应头
            response.headers["X-Content-Type-Options"] = "nosniff"
            response.headers["X-Frame-Options"] = "DENY"
            response.headers["X-XSS-Protection"] = "1; mode=block"
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
            response.headers["Content-Security-Policy"] = "default-src 'self'"
            
            return response
    
    def require_auth(self, func):
        """认证装饰器"""
        @wraps(func)
        async def wrapper(*args, **kwargs):
            credentials: HTTPAuthorizationCredentials = Depends(self.security)
            token = credentials.credentials
            
            try:
                payload = self.middleware.token_manager.verify_token(token)
                kwargs['user_id'] = payload.get('sub')
                return await func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Authentication failed: {e}")
                raise HTTPException(status_code=401, detail="Authentication failed")
        
        return wrapper
    
    def check_rate_limit(self, func):
        """限流装饰器"""
        @wraps(func)
        async def wrapper(*args, **kwargs):
            user_id = kwargs.get('user_id', 'anonymous')
            
            if not self.middleware.rate_limiter.check_minute_limit(user_id):
                raise HTTPException(status_code=429, detail="Rate limit exceeded")
            
            return await func(*args, **kwargs)
        
        return wrapper


# 示例使用
def create_secure_app() -> FastAPI:
    """创建安全的应用"""
    app = FastAPI(title="建筑工程知识底座 API", version="1.0.0")
    config = SecurityConfig()
    
    # 添加安全集成
    security = FastAPISecurity(app, config)
    security.add_security_headers()
    
    # 生成Token端点
    @app.post("/api/auth/token")
    async def generate_token(user_id: str):
        token_manager = TokenManager(config)
        token = token_manager.generate_token(user_id)
        return {"access_token": token, "token_type": "bearer"}
    
    # 受保护的路由
    @app.get("/api/protected")
    @security.require_auth
    @security.check_rate_limit
    async def protected_route(user_id: str = None):
        return {"message": "Access granted", "user_id": user_id}
    
    # 加密/解密端点
    @app.post("/api/encrypt")
    async def encrypt_data(data: str):
        encryption_manager = EncryptionManager(config.ENCRYPTION_KEY)
        encrypted = encryption_manager.encrypt(data)
        return {"encrypted": encrypted}
    
    @app.post("/api/decrypt")
    async def decrypt_data(encrypted_data: str):
        encryption_manager = EncryptionManager(config.ENCRYPTION_KEY)
        decrypted = encryption_manager.decrypt(encrypted_data)
        return {"decrypted": decrypted}
    
    return app


if __name__ == "__main__":
    # 测试安全功能
    print("=== Phase 4.4 - 安全加固测试 ===")
    
    # 测试Token管理
    config = SecurityConfig()
    token_manager = TokenManager(config)
    
    user_id = "test_user"
    token = token_manager.generate_token(user_id)
    print(f"✅ Token generated: {token[:50]}...")
    
    payload = token_manager.verify_token(token)
    print(f"✅ Token verified: {payload}")
    
    # 测试加密
    encryption_manager = EncryptionManager(config.ENCRYPTION_KEY)
    
    data = "sensitive_data_123"
    encrypted = encryption_manager.encrypt(data)
    print(f"✅ Data encrypted: {encrypted[:50]}...")
    
    decrypted = encryption_manager.decrypt(encrypted)
    print(f"✅ Data decrypted: {decrypted}")
    
    print("\n=== 安全加固测试完成 ✅ ===")
