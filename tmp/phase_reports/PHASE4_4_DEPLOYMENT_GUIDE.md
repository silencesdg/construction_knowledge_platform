# Phase 4.4 - 系统部署文档

**项目**: 建筑工程知识底座
**阶段**: Phase 4.4 - 系统部署准备
**完成日期**: 2026-03-16
**执行人**: 三德子 🐈

---

## 📋 目录

1. [部署环境准备](#部署环境准备)
2. [系统部署](#系统部署)
3. [配置说明](#配置说明)
4. [安全配置](#安全配置)
5. [监控运维](#监控运维)
6. [上线检查清单](#上线检查清单)
7. [常见问题](#常见问题)

---

## 部署环境准备

### 1.1 系统要求

**硬件要求**:
- CPU: 4核以上
- 内存: 8GB以上
- 硬盘: 100GB以上
- 网络: 千兆以上

**软件要求**:
- 操作系统: Ubuntu 20.04+ / CentOS 7+
- Python: 3.8+
- Node.js: 16+
- Docker: 20.10+ (可选)
- Redis: 6.0+
- Neo4j: 4.4+ (可选，用于GraphRAG)

---

### 1.2 依赖安装

#### Python依赖

```bash
# 创建虚拟环境
cd /home/songkl/.nanobot/workspace/construction-knowledge-base
python3 -m venv venv
source venv/bin/activate

# 安装Python依赖
pip install -r requirements.txt
pip install -r api/requirements.txt
pip install -r generative_ui/api_requirements.txt
pip install -r generative_ui/streamlit_ui/requirements.txt
```

#### Node.js依赖

```bash
# 安装前端依赖
cd generative_ui/react_ui
npm install

# 安装Phase 4.2 UI依赖
cd phase4_2_generative_ui
npm install
```

#### Redis安装

```bash
# Ubuntu
sudo apt-get install redis-server

# CentOS
sudo yum install redis

# 启动Redis
sudo systemctl start redis
sudo systemctl enable redis
```

---

## 系统部署

### 2.1 目录结构

```
/home/songkl/.nanobot/workspace/construction-knowledge-base/
├── api/                    # FastAPI服务
├── crewai_system/          # CrewAI多Agent系统
├── langgraph_system/       # LangGraph工作流
├── mcp_tools/             # MCP工具
├── generative_ui/         # 生成式UI（原型）
├── phase4_2_generative_ui/  # 生成式UI（完整版）
├── phase4_4_security_hardening.py  # 安全加固
├── phase4_4_monitoring_ops.py      # 监控运维
└── .env                   # 环境变量
```

---

### 2.2 环境变量配置

创建 `.env` 文件：

```bash
# === API配置 ===
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4
LOG_LEVEL=INFO

# === JWT配置 ===
JWT_SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=24

# === 加密配置 ===
ENCRYPTION_KEY=your-encryption-key-here

# === Redis配置 ===
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# === Neo4j配置（可选） ===
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your-password

# === LLM API配置 ===
QWEN_API_KEY=your-qwen-api-key
QWEN_API_URL=https://dashscope.aliyuncs.com/api/v1

# === 限流配置 ===
RATE_LIMIT_PER_MINUTE=60
RATE_LIMIT_PER_HOUR=1000

# === CORS配置 ===
CORS_ORIGINS=*

# === IP白名单（可选） ===
IP_WHITELIST=
```

---

### 2.3 启动API服务

```bash
# 激活虚拟环境
source venv/bin/activate

# 启动FastAPI服务
cd api
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

或使用启动脚本：

```bash
bash api/start.sh
```

---

### 2.4 启动生成式UI

#### 原型UI（React + Streamlit）

```bash
# 启动API服务器
cd generative_ui
python api_server.py

# 启动Streamlit UI
cd streamlit_ui
streamlit run app.py

# 启动React UI（另一个终端）
cd react_ui
npm run dev
```

#### 完整版UI（Phase 4.2）

```bash
cd phase4_2_generative_ui

# 启动开发服务器
npm run dev

# 构建生产版本
npm run build

# 启动Edge部署
npm run edge:deploy
```

---

### 2.5 启动CrewAI多Agent系统

```bash
# 激活虚拟环境
source venv/bin/activate

# 运行CrewAI系统
cd crewai_system
python main.py
```

---

### 2.6 使用Systemd管理服务

创建 `/etc/systemd/system/construction-kb.service`:

```ini
[Unit]
Description=建筑工程知识底座服务
After=network.target

[Service]
Type=simple
User=songkl
WorkingDirectory=/home/songkl/.nanobot/workspace/construction-knowledge-base
Environment="PATH=/home/songkl/.nanobot/workspace/construction-knowledge-base/venv/bin"
ExecStart=/home/songkl/.nanobot/workspace/construction-knowledge-base/venv/bin/python -m uvicorn api.app.main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务：

```bash
# 重载配置
sudo systemctl daemon-reload

# 启动服务
sudo systemctl start construction-kb

# 开机自启
sudo systemctl enable construction-kb

# 查看状态
sudo systemctl status construction-kb
```

---

## 配置说明

### 3.1 API配置

编辑 `api/app/config.py`:

```python
# API配置
API_HOST = os.getenv('API_HOST', '0.0.0.0')
API_PORT = int(os.getenv('API_PORT', 8000))
API_WORKERS = int(os.getenv('API_WORKERS', 4))
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')

# JWT配置
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
JWT_ALGORITHM = os.getenv('JWT_ALGORITHM', 'HS256')
JWT_EXPIRE_HOURS = int(os.getenv('JWT_EXPIRE_HOURS', 24))

# Redis配置
REDIS_HOST = os.getenv('REDIS_HOST', 'localhost')
REDIS_PORT = int(os.getenv('REDIS_PORT', 6379))
REDIS_DB = int(os.getenv('REDIS_DB', 0))
```

---

### 3.2 数据库配置

#### Neo4j配置（GraphRAG）

```bash
# 编辑Neo4j配置
sudo vim /etc/neo4j/neo4j.conf

# 启动Neo4j
sudo systemctl start neo4j
sudo systemctl enable neo4j
```

---

### 3.3 限流配置

在 `.env` 文件中配置：

```bash
# 每分钟请求限制
RATE_LIMIT_PER_MINUTE=60

# 每小时请求限制
RATE_LIMIT_PER_HOUR=1000
```

---

## 安全配置

### 4.1 JWT配置

```bash
# 生成JWT密钥
python -c "import secrets; print(secrets.token_urlsafe(32))"

# 添加到.env文件
JWT_SECRET_KEY=generated-secret-key
```

---

### 4.2 数据加密配置

```bash
# 生成加密密钥
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"

# 添加到.env文件
ENCRYPTION_KEY=generated-encryption-key
```

---

### 4.3 IP白名单配置

```bash
# 在.env文件中配置
IP_WHITELIST=192.168.1.100,192.168.1.101
```

---

### 4.4 CORS配置

```bash
# 允许的域名
CORS_ORIGINS=https://example.com,https://app.example.com

# 允许所有（开发环境）
CORS_ORIGINS=*
```

---

## 监控运维

### 5.1 性能监控

启动监控服务：

```bash
# 运行监控脚本
python phase4_4_monitoring_ops.py
```

访问监控仪表盘：

```bash
# API端点
curl http://localhost:8000/api/monitoring/metrics
curl http://localhost:8000/api/monitoring/dashboard
```

---

### 5.2 健康检查

```bash
# API健康检查
curl http://localhost:8000/health

# 服务状态
sudo systemctl status construction-kb
```

---

### 5.3 日志查看

```bash
# 服务日志
sudo journalctl -u construction-kb -f

# 应用日志
tail -f logs/app.log
tail -f logs/error.log
```

---

### 5.4 告警通知

配置邮件告警：

```python
# 在 phase4_4_monitoring_ops.py 中配置
SMTP_SERVER = "smtp.example.com"
SMTP_PORT = 587
SMTP_USERNAME = "alert@example.com"
SMTP_PASSWORD = "your-password"
ALERT_EMAIL = "admin@example.com"
```

---

## 上线检查清单

### 6.1 部署前检查

- [ ] 环境变量配置完成
- [ ] 数据库连接测试通过
- [ ] Redis连接测试通过
- [ ] 所有依赖安装完成
- [ ] 代码构建成功
- [ ] 单元测试通过
- [ ] 集成测试通过
- [ ] 安全配置完成
- [ ] 监控配置完成
- [ ] 日志配置完成

---

### 6.2 上线前检查

- [ ] 健康检查端点正常
- [ ] API端点正常
- [ ] 前端页面加载正常
- [ ] 数据库查询正常
- [ ] 缓存服务正常
- [ ] 限流功能正常
- [ ] 认证功能正常
- [ ] 日志记录正常
- [ ] 监控指标正常
- [ ] 告警通知正常

---

### 6.3 上线后检查

- [ ] 服务状态正常
- [ ] 错误率正常
- [ ] 响应时间正常
- [ ] 资源使用正常
- [ ] 日志无异常
- [ ] 监控无告警
- [ ] 用户反馈正常

---

## 常见问题

### 7.1 服务启动失败

**问题**: 服务无法启动

**解决**:
```bash
# 检查端口占用
sudo netstat -tlnp | grep 8000

# 检查日志
sudo journalctl -u construction-kb -n 50
```

---

### 7.2 数据库连接失败

**问题**: 无法连接到数据库

**解决**:
```bash
# 检查Redis服务
sudo systemctl status redis

# 检查Neo4j服务
sudo systemctl status neo4j

# 测试连接
redis-cli ping
```

---

### 7.3 内存不足

**问题**: 内存使用过高

**解决**:
```bash
# 查看内存使用
free -h

# 清理缓存
sudo sync && sudo sysctl -w vm.drop_caches=3

# 重启服务
sudo systemctl restart construction-kb
```

---

### 7.4 API响应慢

**问题**: API响应时间过长

**解决**:
```bash
# 查看响应时间
curl -w "@curl-format.txt" http://localhost:8000/api/health

# 检查系统负载
top

# 增加工作进程
# 编辑systemd配置
ExecStart=... --workers 8
```

---

### 7.5 限流触发

**问题**: 收到429 Too Many Requests

**解决**:
```bash
# 检查限流配置
curl http://localhost:8000/api/monitoring/rate-limit

# 调整限流阈值
# 编辑.env文件
RATE_LIMIT_PER_MINUTE=120
```

---

## 附录

### A. 端口列表

| 服务 | 端口 | 说明 |
|------|------|------|
| FastAPI | 8000 | API服务 |
| React UI | 3000 | 前端开发服务器 |
| Redis | 6379 | 缓存服务 |
| Neo4j | 7474 | Neo4j Web UI |
| Neo4j | 7687 | Neo4j Bolt |

---

### B. 服务重启命令

```bash
# 重启所有服务
sudo systemctl restart construction-kb

# 重启Redis
sudo systemctl restart redis

# 重启Neo4j
sudo systemctl restart neo4j

# 重启Nginx（如使用）
sudo systemctl restart nginx
```

---

### C. 日志清理

```bash
# 清理7天前的日志
find logs/ -name "*.log" -mtime +7 -delete

# 清理系统日志
sudo journalctl --vacuum-time=7d
```

---

**文档版本**: v1.0  
**最后更新**: 2026-03-16  
**作者**: 三德子 🐈
