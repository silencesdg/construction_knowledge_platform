# 建筑工程知识底座 - 快速启动指南

**版本**: v1.0  
**最后更新**: 2026-03-16 17:30  
**作者**: 三德子 🐈

---

## 🚀 快速启动

### 方式一: 首次部署（完整）

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base
bash deploy.sh
```

这个脚本会：
1. ✅ 检查环境
2. ✅ 安装依赖
3. ✅ 创建.env文件
4. ✅ 启动Redis
5. ✅ 启动API服务
6. ✅ 健康检查

---

### 方式二: 快速启动（推荐）

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base
bash start.sh
```

这个脚本会：
1. ✅ 激活虚拟环境
2. ✅ 检查Redis状态
3. ✅ 启动API服务
4. ✅ 健康检查

**预计时间**: 10-15秒

---

### 方式三: 手动启动

#### 启动Redis

```bash
redis-server --daemonize yes
```

#### 启动API服务

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base
source venv/bin/activate
python -m uvicorn api.app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

---

## 🛑 停止服务

### 停止所有服务

```bash
bash stop.sh
```

### 手动停止

```bash
# 停止API服务
pkill -f "uvicorn api.app.main:app"

# 停止Redis
pkill redis-server
```

---

## 📊 查看状态

```bash
bash status.sh
```

---

## 📝 日志查看

### 实时日志

```bash
tail -f logs/api.log
```

### 错误日志

```bash
tail -f logs/api.log | grep ERROR
```

### 最近50行

```bash
tail -50 logs/api.log
```

---

## 🌐 访问地址

| 服务 | 地址 |
|------|------|
| API服务 | http://localhost:8000 |
| API文档 | http://localhost:8000/docs |
| 健康检查 | http://localhost:8000/health |
| 监控仪表盘 | http://localhost:8000/api/monitoring/dashboard |

---

## 🔧 配置说明

### 环境变量 (.env)

首次运行 `deploy.sh` 会自动创建 `.env` 文件，包含以下配置：

```bash
# API配置
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# JWT配置
JWT_SECRET_KEY=xxx
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=24

# 加密配置
ENCRYPTION_KEY=xxx

# Redis配置
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# 限流配置
RATE_LIMIT_PER_MINUTE=60
RATE_LIMIT_PER_HOUR=1000

# CORS配置
CORS_ORIGINS=*
```

---

## ⚠️ 常见问题

### 1. 端口8000被占用

**问题**: 启动失败，提示端口被占用

**解决**:
```bash
# 查看占用端口的进程
lsof -i :8000

# 停止占用进程
pkill -f "python.*:8000"

# 重新启动
bash start.sh
```

---

### 2. Redis未启动

**问题**: Redis连接失败

**解决**:
```bash
# 启动Redis
redis-server --daemonize yes

# 测试连接
redis-cli ping
```

---

### 3. 依赖缺失

**问题**: 提示模块未找到

**解决**:
```bash
# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r api/requirements.txt
pip install fastapi uvicorn redis psutil
```

---

### 4. 权限问题

**问题**: 脚本无法执行

**解决**:
```bash
chmod +x *.sh
```

---

## 📖 完整文档

- **部署指南**: PHASE4_4_DEPLOYMENT_GUIDE.md
- **最终验收**: PHASE4_4_FINAL_ACCEPTANCE.md
- **项目完成**: PROJECT_COMPLETION_REPORT.md

---

## 🎯 快速测试

启动服务后，运行以下命令测试：

```bash
# 1. 健康检查
curl http://localhost:8000/health

# 2. 查看监控指标
curl http://localhost:8000/api/monitoring/metrics

# 3. 生成Token（需配置JWT_SECRET_KEY）
curl -X POST "http://localhost:8000/api/auth/token?user_id=test_user"

# 4. 查看文档
# 浏览器访问: http://localhost:8000/docs
```

---

**文档版本**: v1.0  
**最后更新**: 2026-03-16 17:30  
**作者**: 三德子 🐈
