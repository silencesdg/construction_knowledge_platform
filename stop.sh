#!/bin/bash
# 建筑工程知识底座 - 停止服务脚本
# 作者: 三德子 🐈
# 日期: 2026-03-16

echo "=========================================="
echo "  建筑工程知识底座 - 停止服务"
echo "=========================================="
echo ""

# 停止API服务
echo "📋 停止API服务"
echo "--------------------"
if pgrep -f "uvicorn api.app.main:app" > /dev/null; then
    pkill -f "uvicorn api.app.main:app"
    echo "✅ API服务已停止"
else
    echo "⚠️  API服务未运行"
fi
echo ""

# 完成
echo "=========================================="
echo "  ✅ 所有服务已停止"
echo "=========================================="
