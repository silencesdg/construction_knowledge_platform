#!/bin/bash
# 建筑工程知识底座 - 一键部署脚本
# 作者: 三德子 🐈
# 日期: 2026-03-16

set -e

echo "=========================================="
echo "  建筑工程知识底座 - 一键部署脚本"
echo "=========================================="
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查函数
check_command() {
    if ! command -v $1 &> /dev/null; then
        echo -e "${RED}❌ $1 未安装${NC}"
        return 1
    else
        echo -e "${GREEN}✅ $1 已安装${NC}"
        return 0
    fi
}

# 步骤1: 检查环境
echo "📋 步骤1: 检查环境"
echo "--------------------"
check_command python3
check_command npm
check_command redis-cli
echo ""

# 步骤2: 激活虚拟环境
echo "📋 步骤2: 激活虚拟环境"
echo "--------------------"
source venv/bin/activate
echo -e "${GREEN}✅ 虚拟环境已激活${NC}"
echo ""

# 步骤3: 安装Python依赖
echo "📋 步骤3: 安装Python依赖"
echo "--------------------"
pip install -q fastapi uvicorn python-multipart python-jose[cryptography] passlib[bcrypt] redis
pip install -q psutil aiohttp requests
echo -e "${GREEN}✅ Python依赖安装完成${NC}"
echo ""

# 步骤4: 安装CrewAI依赖
echo "📋 步骤4: 安装CrewAI依赖"
echo "--------------------"
cd crewai_system
pip install -q crewai langchain langchain-openai
cd ..
echo -e "${GREEN}✅ CrewAI依赖安装完成${NC}"
echo ""

# 步骤5: 安装API依赖
echo "📋 步骤5: 安装API依赖"
echo "--------------------"
cd api
pip install -q -r requirements.txt
cd ..
echo -e "${GREEN}✅ API依赖安装完成${NC}"
echo ""

# 步骤6: 创建.env文件
echo "📋 步骤6: 创建.env文件"
echo "--------------------"
if [ ! -f .env ]; then
    cat > .env << ENV_EOF
# === API配置 ===
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4
LOG_LEVEL=INFO

# === JWT配置 ===
JWT_SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(32))")
JWT_ALGORITHM=HS256
JWT_EXPIRE_HOURS=24

# === 加密配置 ===
ENCRYPTION_KEY=$(python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")

# === Redis配置 ===
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# === LLM API配置 ===
# QWEN_API_KEY=your-qwen-api-key
# QWEN_API_URL=https://dashscope.aliyuncs.com/api/v1

# === 限流配置 ===
RATE_LIMIT_PER_MINUTE=60
RATE_LIMIT_PER_HOUR=1000

# === CORS配置 ===
CORS_ORIGINS=*

# === IP白名单（可选） ===
# IP_WHITELIST=192.168.1.100,192.168.1.101
ENV_EOF
    echo -e "${GREEN}✅ .env文件已创建${NC}"
else
    echo -e "${YELLOW}⚠️  .env文件已存在，跳过${NC}"
fi
echo ""

# 步骤7: 启动Redis
echo "📋 步骤7: 启动Redis"
echo "--------------------"
if pgrep redis-server > /dev/null; then
    echo -e "${YELLOW}⚠️  Redis已在运行${NC}"
else
    redis-server --daemonize yes
    echo -e "${GREEN}✅ Redis已启动${NC}"
fi
echo ""

# 步骤8: 测试Redis连接
echo "📋 步骤8: 测试Redis连接"
echo "--------------------"
if redis-cli ping > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Redis连接正常${NC}"
else
    echo -e "${RED}❌ Redis连接失败${NC}"
    exit 1
fi
echo ""

# 步骤9: 创建日志目录
echo "📋 步骤9: 创建日志目录"
echo "--------------------"
mkdir -p logs
echo -e "${GREEN}✅ 日志目录已创建${NC}"
echo ""

# 步骤10: 启动API服务
echo "📋 步骤10: 启动API服务"
echo "--------------------"
if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
    echo -e "${YELLOW}⚠️  API服务已在运行${NC}"
else
    nohup python -m uvicorn api.app.main:app --host 0.0.0.0 --port 8000 --workers 4 > logs/api.log 2>&1 &
    sleep 3
    if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
        echo -e "${GREEN}✅ API服务已启动${NC}"
    else
        echo -e "${RED}❌ API服务启动失败${NC}"
        tail -20 logs/api.log
        exit 1
    fi
fi
echo ""

# 步骤11: 健康检查
echo "📋 步骤11: 健康检查"
echo "--------------------"
sleep 2
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ API健康检查通过${NC}"
else
    echo -e "${RED}❌ API健康检查失败${NC}"
    exit 1
fi
echo ""

# 完成
echo "=========================================="
echo -e "${GREEN}  🎉 部署完成！${NC}"
echo "=========================================="
echo ""
echo "📊 服务状态:"
echo "  - API服务: http://localhost:8000"
echo "  - API文档: http://localhost:8000/docs"
echo "  - 监控仪表盘: http://localhost:8000/api/monitoring/dashboard"
echo "  - 健康检查: http://localhost:8000/health"
echo ""
echo "📋 日志位置:"
echo "  - API日志: logs/api.log"
echo ""
echo "🛑 停止服务:"
echo "  - bash stop.sh"
echo ""
echo "📖 查看文档:"
echo "  - PHASE4_4_DEPLOYMENT_GUIDE.md"
echo ""
