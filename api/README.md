# 建筑工程术语库API框架

基于FastAPI构建的术语查询API服务框架

## 📋 目录

- [项目概述](#项目概述)
- [技术栈](#技术栈)
- [项目结构](#项目结构)
- [快速开始](#快速开始)
- [API文档](#api文档)
- [环境配置](#环境配置)
- [部署指南](#部署指南)

---

## 项目概述

### 目标

提供基于SKOS术语体系的建筑工程术语查询API服务，支持：
- ✅ 概念查询（按ID、标签、定义）
- ✅ 层次查询（broader/narrower遍历）
- ✅ 关系查询（exactMatch/relatedMatch等）
- ✅ 模糊搜索（标签匹配）
- ✅ 映射查询（本体类、IFC标准）
- ✅ 概念推荐（基于关系）

### 版本

- **当前版本**: v1.0.0
- **最后更新**: 2026-03-13

---

## 技术栈

| 组件 | 技术选型 | 版本 |
|-----|---------|------|
| **API框架** | FastAPI | 0.109.0 |
| **ASGI服务器** | Uvicorn | 0.27.0 |
| **数据验证** | Pydantic | 2.5.3 |
| **SPARQL客户端** | SPARQLWrapper | 2.0.0 |
| **缓存** | Redis | 5.0.1 |
| **日志** | Python JSON Logger | 2.0.7 |

---

## 项目结构

```
api/
├── app/
│   ├── __init__.py              # 应用初始化
│   ├── main.py                  # FastAPI应用主入口
│   ├── config.py                # 配置模块
│   ├── models.py                # 数据模型
│   ├── sparql_service.py        # SPARQL查询服务
│   └── routes/
│       ├── __init__.py          # 路由初始化
│       ├── concepts.py          # 概念查询路由
│       └── search_mappings.py   # 搜索和映射路由
├── requirements.txt              # Python依赖
├── .env.example                 # 环境变量示例
└── README.md                    # 项目说明
```

---

## 快速开始

### 1. 安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑.env文件，配置以下参数
# SPARQL_ENDPOINT=http://localhost:3030/terminology/query
# REDIS_HOST=localhost
# REDIS_PORT=6379
```

### 3. 启动应用

```bash
# 开发模式（支持热重载）
python app/main.py

# 或使用uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. 访问API文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

---

## API文档

### 概念查询端点

| 端点 | 方法 | 说明 |
|-----|------|------|
| `/v1/concepts/{concept_id}` | GET | 获取概念详情 |
| `/v1/concepts/{concept_id}/hierarchy` | GET | 获取概念层次 |
| `/v1/concepts/{concept_id}/relations` | GET | 获取概念关系 |
| `/v1/concepts/` | GET | 获取顶层概念 |

### 搜索和映射端点

| 端点 | 方法 | 说明 |
|-----|------|------|
| `/v1/search` | GET | 搜索概念 |
| `/v1/mappings/to-ontology/{concept_id}` | GET | 获取到本体类的映射 |
| `/v1/mappings/to-ifc/{concept_id}` | GET | 获取到IFC的映射 |
| `/v1/mappings/batch` | POST | 批量查询映射 |
| `/v1/recommend/{concept_id}` | GET | 推荐相关概念 |
| `/v1/collections/{collection_id}/members` | GET | 获取集合成员 |

### 健康检查端点

| 端点 | 方法 | 说明 |
|-----|------|------|
| `/` | GET | 根路径 |
| `/health` | GET | 健康检查 |

---

## 环境配置

### .env配置项

```bash
# 应用基础配置
APP_NAME=建筑工程术语库API
APP_VERSION=1.0.0
DEBUG=false

# SPARQL配置
SPARQL_ENDPOINT=http://localhost:3030/terminology/query
SPARQL_UPDATE_ENDPOINT=http://localhost:3030/terminology/update
SPARQL_TIMEOUT=30

# Redis缓存配置
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
REDIS_PASSWORD=

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=logs/terminology_api.log

# 速率限制配置
RATE_LIMIT_ENABLED=true
RATE_LIMIT_PER_MINUTE_ANONYMOUS=100
RATE_LIMIT_PER_MINUTE_REGISTERED=1000
RATE_LIMIT_PER_MINUTE_ENTERPRISE=10000
```

---

## 部署指南

### Docker部署

#### 1. 构建Docker镜像

```bash
# 创建Dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### 2. 运行Docker容器

```bash
# 构建镜像
docker build -t terminology-api:v1.0.0 .

# 运行容器
docker run -d \
  --name terminology-api \
  -p 8000:8000 \
  --env-file .env \
  terminology-api:v1.0.0
```

### Kubernetes部署

```yaml
# k8s-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: terminology-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: terminology-api
  template:
    metadata:
      labels:
        app: terminology-api
    spec:
      containers:
      - name: terminology-api
        image: terminology-api:v1.0.0
        ports:
        - containerPort: 8000
        env:
        - name: SPARQL_ENDPOINT
          valueFrom:
            configMapKeyRef:
              name: api-config
              key: sparql-endpoint
---
apiVersion: v1
kind: Service
metadata:
  name: terminology-api-service
spec:
  selector:
    app: terminology-api
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

部署命令：

```bash
# 应用配置
kubectl apply -f k8s-deployment.yaml

# 查看部署状态
kubectl get deployments
kubectl get pods
kubectl get services
```

---

## 性能优化

### 1. 启用Redis缓存

在`config.py`中配置Redis连接，并在查询服务中实现缓存逻辑。

### 2. 配置SPARQL索引

在Jena Fuseki中为常用属性建立索引（prefLabel, altLabel, definition等）。

### 3. 使用Gunicorn多进程

```bash
gunicorn app.main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000
```

---

## 测试

### 运行测试

```bash
# 运行所有测试
pytest

# 运行带覆盖率的测试
pytest --cov=app --cov-report=html

# 运行性能测试
pytest --benchmark-only
```

---

## 常见问题

### Q1: SPARQL连接失败

**原因**: Jena Fuseki服务未启动或端点配置错误

**解决**:
```bash
# 检查Jena Fuseki是否运行
curl http://localhost:3030/

# 检查端点配置
echo $SPARQL_ENDPOINT
```

### Q2: 查询响应慢

**原因**: 未建立索引或未启用缓存

**解决**:
1. 在Jena Fuseki中为常用属性建立索引
2. 在API中启用Redis缓存
3. 使用查询优化技巧（FILTER前置、LIMIT控制等）

### Q3: CORS错误

**原因**: 浏览器跨域请求被阻止

**解决**: 在`main.py`中配置CORS中间件：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 开发指南

### 添加新的API端点

1. 在`app/routes/`中创建新的路由模块
2. 定义数据模型（在`app/models.py`中）
3. 实现业务逻辑（在`app/sparql_service.py`中）
4. 在`app/main.py`中注册路由

示例：

```python
# app/routes/new_feature.py
from fastapi import APIRouter

router = APIRouter(prefix="/new-feature", tags=["New Feature"])

@router.get("/items")
async def get_items():
    return {"items": []}

# 在main.py中注册
from app.routes import new_feature
app.include_router(
    new_feature.router,
    prefix=settings.API_PREFIX
)
```

---

## 贡献指南

1. Fork本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

---

## 许可证

本项目采用MIT许可证 - 详见LICENSE文件

---

## 联系方式

- **作者**: 三德子
- **项目链接**: https://github.com/yourusername/terminology-api

---

**最后更新**: 2026-03-13
**文档版本**: v1.0.0
