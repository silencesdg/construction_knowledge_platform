#!/bin/bash
# 建筑工程知识底座 - 状态检查脚本
# 作者: 三德子 🐈
# 日期: 2026-03-16

echo "=========================================="
echo "  建筑工程知识底座 - 服务状态"
echo "=========================================="
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查Redis
echo "📋 Redis状态"
if redis-cli ping > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Redis运行中${NC}"
    redis-cli info server | grep "redis_version"
else
    echo -e "${RED}❌ Redis未运行${NC}"
fi
echo ""

# 检查API服务
echo "📋 API服务状态"
if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
    echo -e "${GREEN}✅ API服务运行中${NC}"
    curl -s http://localhost:8000/health 2>/dev/null || echo "API无响应"
else
    echo -e "${RED}❌ API服务未运行${NC}"
fi
echo ""

# 检查端口占用
echo "📋 端口占用"
echo "  - 8000 (API): $(netstat -tln 2>/dev/null | grep :8000 | awk '{print $4}' || echo '未占用')"
echo "  - 6379 (Redis): $(netstat -tln 2>/dev/null | grep :6379 | awk '{print $4}' || echo '未占用')"
echo ""

# 系统资源
echo "📋 系统资源"
echo "  - CPU使用率: $(top -bn1 | grep "Cpu(s)" | awk '{print $2}' | cut -d'%' -f1)%"
echo "  - 内存使用: $(free -h | awk '/Mem:/ {print $3 "/" $2}')"
echo "  - 磁盘使用: $(df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 ")"}')"
echo ""

# 日志大小
echo "📋 日志大小"
if [ -f logs/api.log ]; then
    echo "  - API日志: $(du -h logs/api.log | awk '{print $1}')"
else
    echo "  - API日志: 不存在"
fi
echo ""

echo "=========================================="
