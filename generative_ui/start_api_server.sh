#!/bin/bash

# 后端API服务器启动脚本
# Phase 3.4 - 集成多Agent

echo "======================================================"
echo "后端API服务器 - 启动脚本"
echo "======================================================"
echo ""

# 进入项目目录
cd "$(dirname "$0")"

# 检查Python版本
echo "检查Python版本..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3未安装"
    exit 1
fi

PYTHON_VERSION=$(python3 --version)
echo "✅ $PYTHON_VERSION"

# 检查pip版本
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3未安装"
    exit 1
fi

PIP_VERSION=$(pip3 --version)
echo "✅ $PIP_VERSION"

# 检查依赖是否已安装
echo ""
echo "检查依赖..."
if ! python3 -c "import fastapi" 2>/dev/null; then
    echo "安装依赖..."
    pip3 install -r api_requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ 依赖安装失败"
        exit 1
    fi
    echo "✅ 依赖安装成功"
else
    echo "✅ 依赖已安装"
fi

echo ""
echo "======================================================"
echo "启动API服务器..."
echo "======================================================"
echo ""
echo "提示: API文档地址: http://localhost:8000/docs"
echo "      API地址: http://localhost:8000/api"
echo "按 Ctrl+C 停止服务器"
echo ""

# 启动服务器
python3 api_server.py
