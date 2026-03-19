#!/bin/bash

# React UI 安装和启动脚本
# Phase 3.4 - 生成式UI

echo "======================================================"
echo "React UI - 安装和启动脚本"
echo "======================================================"
echo ""

# 进入项目目录
cd "$(dirname "$0")"

# 检查Node.js版本
echo "检查Node.js版本..."
if ! command -v node &> /dev/null; then
    echo "❌ Node.js未安装"
    echo "请先安装Node.js: https://nodejs.org/"
    exit 1
fi

NODE_VERSION=$(node -v)
echo "✅ Node.js版本: $NODE_VERSION"

# 检查npm版本
if ! command -v npm &> /dev/null; then
    echo "❌ npm未安装"
    exit 1
fi

NPM_VERSION=$(npm -v)
echo "✅ npm版本: $NPM_VERSION"

# 检查依赖是否已安装
if [ ! -d "node_modules" ]; then
    echo ""
    echo "安装依赖..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ 依赖安装失败"
        exit 1
    fi
    echo "✅ 依赖安装成功"
else
    echo ""
    echo "✅ 依赖已安装"
fi

echo ""
echo "======================================================"
echo "启动开发服务器..."
echo "======================================================"
echo ""
echo "提示: 应用将在浏览器中打开 http://localhost:5173"
echo "按 Ctrl+C 停止应用"
echo ""

# 启动开发服务器
npm run dev
