"""
API配置模块
包含数据库连接、缓存配置、日志配置等
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """应用配置类"""
    
    # 应用基础配置
    APP_NAME: str = "建筑工程术语库API"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "基于SKOS的建筑工程术语查询API服务"
    DEBUG: bool = False
    
    # API配置
    API_PREFIX: str = "/v1"
    ALLOWED_ORIGINS: list = ["*"]  # 生产环境应限制具体域名
    
    # SPARQL配置（Jena Fuseki）
    SPARQL_ENDPOINT: str = "http://localhost:3030/terminology/query"
    SPARQL_UPDATE_ENDPOINT: str = "http://localhost:3030/terminology/update"
    SPARQL_TIMEOUT: int = 30  # 秒
    
    # Redis缓存配置
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None
    REDIS_MAX_CONNECTIONS: int = 50
    
    # 缓存TTL配置（秒）
    CACHE_TTL: dict = {
        "concept": 3600,      # 概念详情：1小时
        "hierarchy": 1800,    # 层次查询：30分钟
        "search": 300,        # 搜索结果：5分钟
        "mappings": 3600,     # 映射查询：1小时
        "validation": 1800,   # 验证结果：30分钟
    }
    
    # 日志配置
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE: str = "logs/terminology_api.log"
    
    # 速率限制配置
    RATE_LIMIT_ENABLED: bool = True
    RATE_LIMIT_PER_MINUTE: int = {
        "anonymous": 100,    # 匿名用户：100 req/min
        "registered": 1000,  # 注册用户：1000 req/min
        "enterprise": 10000, # 企业用户：10000 req/min
    }
    
    # 分页配置
    DEFAULT_LIMIT: int = 20
    MAX_LIMIT: int = 100
    
    # OpenAPI配置
    OPENAPI_URL: str = "/openapi.json"
    DOCS_URL: str = "/docs"
    REDOC_URL: str = "/redoc"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# 全局配置实例
settings = Settings()


# 命名空间前缀配置
NAMESPACES = {
    "con-skos": "http://construction.org/skos/",
    "con": "http://construction.org/ontology#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "owl": "http://www.w3.org/2002/07/owl#",
    "dct": "http://purl.org/dc/terms/",
    "ifc": "http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#",
}
