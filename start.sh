#!/bin/bash
# 建筑工程知识底座 - 快速启动脚本
# 作者: 三德子 🐈
# 日期: 2026-03-16

set -e

echo "=========================================="
echo "  建筑工程知识底座 - 快速启动"
echo "=========================================="
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 激活虚拟环境
echo "📋 激活虚拟环境"
source venv/bin/activate
echo -e "${GREEN}✅ 虚拟环境已激活${NC}"
echo ""

# 检查Redis
echo "📋 检查Redis"
if ! redis-cli ping > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠️  Redis未运行，正在启动...${NC}"
    redis-server --daemonize yes
    sleep 1
    if redis-cli ping > /dev/null 2>&1; then
        echo -e "${GREEN}✅ Redis已启动${NC}"
    else
        echo -e "${RED}❌ Redis启动失败${NC}"
        exit 1
    fi
else
    echo -e "${GREEN}✅ Redis已运行${NC}"
fi
echo ""

# 检查API服务
echo "📋 检查API服务"
if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
    echo -e "${YELLOW}⚠️  API服务已在运行${NC}"
else
    echo "正在启动API服务..."
    mkdir -p logs
    nohup python -m uvicorn api.app.main:app --host 0.0.0.0 --port 8000 --workers 4 > logs/api.log 2>&1 &
    
    sleep 3
    
    if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
        echo -e "${GREEN}✅ API服务已启动${NC}"
    else
        echo -e "${RED}❌ API服务启动失败${NC}"
        echo "查看日志: tail -20 logs/api.log"
        exit 1
    fi
fi
echo ""

# 健康检查
echo "📋 健康检查"
sleep 1
if curl -s http://localhost:8000/health > /dev/null; then
    echo -e "${GREEN}✅ API健康检查通过${NC}"
else
    echo -e "${RED}❌ API健康检查失败${NC}"
    echo "查看日志: tail -20 logs/api.log"
    exit 1
fi
echo ""

# 完成
echo "=========================================="
echo -e "${GREEN}  🎉 启动完成！${NC}"
echo "=========================================="
echo ""
echo "📊 服务地址:"
echo "  - API服务: http://localhost:8000"
echo "  - API文档: http://localhost:8000/docs"
echo "  - 健康检查: http://localhost:8000/health"
echo ""
echo "📋 日志查看:"
echo "  - 实时日志: tail -f logs/api.log"
echo "  - 错误日志: tail -f logs/api.log | grep ERROR"
echo ""
echo "🛑 停止服务:"
echo "  - bash stop.sh"
echo ""
