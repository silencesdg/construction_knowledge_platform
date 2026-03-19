#!/bin/bash

# 建筑工程知识底座 - 一键启动脚本
# Phase 3.5 - 系统集成

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 项目根目录
PROJECT_ROOT="/home/songkl/.nanobot/workspace/construction-knowledge-base"
cd "$PROJECT_ROOT"

# PID文件
PIDS_DIR="$PROJECT_ROOT/.pids"
mkdir -p "$PIDS_DIR"

# 日志目录
LOGS_DIR="$PROJECT_ROOT/logs"
mkdir -p "$LOGS_DIR"

# 端口配置
BACKEND_PORT=8000
REACT_PORT=5178
STREAMLIT_PORT=8501

echo -e "${BLUE}======================================${NC}"
echo -e "${BLUE}建筑工程知识底座 - 系统启动${NC}"
echo -e "${BLUE}======================================${NC}"
echo ""

# 检查端口是否被占用
check_port() {
    local port=$1
    local service_name=$2

    if lsof -i :$port > /dev/null 2>&1; then
        echo -e "${YELLOW}⚠️  警告: 端口 $port 已被占用${NC}"
        echo -e "${YELLOW}    服务: $service_name${NC}"

        # 检查是否是我们的进程
        local pid=$(lsof -ti :$port)
        if [ -n "$pid" ]; then
            echo -e "${YELLOW}    PID: $pid${NC}"
            echo -e "${YELLOW}    是否要停止现有进程? (y/n)${NC}"
            read -r answer
            if [ "$answer" = "y" ]; then
                echo -e "${YELLOW}    停止进程 $pid...${NC}"
                kill -9 $pid 2>/dev/null || true
                sleep 1
            else
                echo -e "${RED}❌ 启动取消${NC}"
                exit 1
            fi
        fi
    fi
}

# 停止所有服务
stop_all() {
    echo -e "${YELLOW}⏹️  停止所有服务...${NC}"
    echo ""

    # 停止React UI
    if [ -f "$PIDS_DIR/react.pid" ]; then
        local react_pid=$(cat "$PIDS_DIR/react.pid")
        if kill -0 $react_pid 2>/dev/null; then
            echo -e "${YELLOW}    停止 React UI (PID: $react_pid)...${NC}"
            kill $react_pid 2>/dev/null || true
        fi
        rm -f "$PIDS_DIR/react.pid"
    fi

    # 停止FastAPI Backend
    if [ -f "$PIDS_DIR/backend.pid" ]; then
        local backend_pid=$(cat "$PIDS_DIR/backend.pid")
        if kill -0 $backend_pid 2>/dev/null; then
            echo -e "${YELLOW}    停止 FastAPI Backend (PID: $backend_pid)...${NC}"
            kill $backend_pid 2>/dev/null || true
        fi
        rm -f "$PIDS_DIR/backend.pid"
    fi

    # 停止Streamlit
    if [ -f "$PIDS_DIR/streamlit.pid" ]; then
        local streamlit_pid=$(cat "$PIDS_DIR/streamlit.pid")
        if kill -0 $streamlit_pid 2>/dev/null; then
            echo -e "${YELLOW}    停止 Streamlit (PID: $streamlit_pid)...${NC}"
            kill $streamlit_pid 2>/dev/null || true
        fi
        rm -f "$PIDS_DIR/streamlit.pid"
    fi

    echo -e "${GREEN}✅ 所有服务已停止${NC}"
    echo ""
}

# 检查服务状态
check_status() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}服务状态检查${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""

    # 检查FastAPI Backend
    if [ -f "$PIDS_DIR/backend.pid" ]; then
        local backend_pid=$(cat "$PIDS_DIR/backend.pid")
        if kill -0 $backend_pid 2>/dev/null; then
            echo -e "${GREEN}✅ FastAPI Backend${NC} - 运行中 (PID: $backend_pid, 端口: $BACKEND_PORT)"
        else
            echo -e "${RED}❌ FastAPI Backend${NC} - 已停止"
        fi
    else
        echo -e "${RED}❌ FastAPI Backend${NC} - 未启动"
    fi

    # 检查React UI
    if [ -f "$PIDS_DIR/react.pid" ]; then
        local react_pid=$(cat "$PIDS_DIR/react.pid")
        if kill -0 $react_pid 2>/dev/null; then
            echo -e "${GREEN}✅ React UI${NC} - 运行中 (PID: $react_pid, 端口: $REACT_PORT)"
        else
            echo -e "${RED}❌ React UI${NC} - 已停止"
        fi
    else
        echo -e "${RED}❌ React UI${NC} - 未启动"
    fi

    # 检查Streamlit
    if [ -f "$PIDS_DIR/streamlit.pid" ]; then
        local streamlit_pid=$(cat "$PIDS_DIR/streamlit.pid")
        if kill -0 $streamlit_pid 2>/dev/null; then
            echo -e "${GREEN}✅ Streamlit${NC} - 运行中 (PID: $streamlit_pid, 端口: $STREAMLIT_PORT)"
        else
            echo -e "${RED}❌ Streamlit${NC} - 已停止"
        fi
    else
        echo -e "${RED}❌ Streamlit${NC} - 未启动"
    fi

    echo ""
}

# 启动FastAPI Backend
start_backend() {
    echo -e "${BLUE}🚀 启动 FastAPI Backend...${NC}"

    # 检查端口
    check_port $BACKEND_PORT "FastAPI Backend"

    # 启动服务
    cd "$PROJECT_ROOT/generative_ui"
    nohup python api_server.py > "$LOGS_DIR/backend.log" 2>&1 &
    local backend_pid=$!
    echo $backend_pid > "$PIDS_DIR/backend.pid"

    echo -e "${GREEN}✅ FastAPI Backend 已启动 (PID: $backend_pid, 端口: $BACKEND_PORT)${NC}"
    echo -e "${GREEN}   日志: $LOGS_DIR/backend.log${NC}"
    echo ""

    # 等待服务启动
    sleep 2

    # 健康检查
    if curl -s http://localhost:$BACKEND_PORT/health > /dev/null 2>&1; then
        echo -e "${GREEN}✅ 健康检查通过${NC}"
    else
        echo -e "${YELLOW}⚠️  健康检查失败，请检查日志${NC}"
    fi
    echo ""
}

# 启动React UI
start_react() {
    echo -e "${BLUE}🚀 启动 React UI...${NC}"

    # 检查端口
    check_port $REACT_PORT "React UI"

    # 检查node_modules
    if [ ! -d "$PROJECT_ROOT/generative_ui/react_ui/node_modules" ]; then
        echo -e "${YELLOW}⚠️  node_modules 不存在，正在安装依赖...${NC}"
        cd "$PROJECT_ROOT/generative_ui/react_ui"
        npm install
    fi

    # 启动服务
    cd "$PROJECT_ROOT/generative_ui/react_ui"
    nohup npm run dev > "$LOGS_DIR/react.log" 2>&1 &
    local react_pid=$!
    echo $react_pid > "$PIDS_DIR/react.pid"

    echo -e "${GREEN}✅ React UI 已启动 (PID: $react_pid, 端口: $REACT_PORT)${NC}"
    echo -e "${GREEN}   日志: $LOGS_DIR/react.log${NC}"
    echo ""

    # 等待服务启动
    sleep 3

    # 健康检查
    if curl -s http://localhost:$REACT_PORT > /dev/null 2>&1; then
        echo -e "${GREEN}✅ 健康检查通过${NC}"
    else
        echo -e "${YELLOW}⚠️  健康检查失败，请检查日志${NC}"
    fi
    echo ""
}

# 启动Streamlit
start_streamlit() {
    echo -e "${BLUE}🚀 启动 Streamlit...${NC}"

    # 检查端口
    check_port $STREAMLIT_PORT "Streamlit"

    # 启动服务
    cd "$PROJECT_ROOT/generative_ui"
    nohup streamlit run streamlit_ui/app.py --server.port $STREAMLIT_PORT > "$LOGS_DIR/streamlit.log" 2>&1 &
    local streamlit_pid=$!
    echo $streamlit_pid > "$PIDS_DIR/streamlit.pid"

    echo -e "${GREEN}✅ Streamlit 已启动 (PID: $streamlit_pid, 端口: $STREAMLIT_PORT)${NC}"
    echo -e "${GREEN}   日志: $LOGS_DIR/streamlit.log${NC}"
    echo ""

    # 等待服务启动
    sleep 3

    # 健康检查
    if curl -s http://localhost:$STREAMLIT_PORT > /dev/null 2>&1; then
        echo -e "${GREEN}✅ 健康检查通过${NC}"
    else
        echo -e "${YELLOW}⚠️  健康检查失败，请检查日志${NC}"
    fi
    echo ""
}

# 主菜单
show_menu() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}建筑工程知识底座 - 系统管理${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""
    echo -e "${GREEN}1. 启动所有服务${NC}"
    echo -e "${GREEN}2. 启动 FastAPI Backend${NC}"
    echo -e "${GREEN}3. 启动 React UI${NC}"
    echo -e "${GREEN}4. 启动 Streamlit${NC}"
    echo -e "${GREEN}5. 停止所有服务${NC}"
    echo -e "${GREEN}6. 查看服务状态${NC}"
    echo -e "${GREEN}7. 查看日志${NC}"
    echo -e "${GREEN}8. 退出${NC}"
    echo ""
    echo -n -e "${YELLOW}请选择操作 (1-8): ${NC}"
    read -r choice
    echo ""
}

# 查看日志
view_logs() {
    echo -e "${BLUE}======================================${NC}"
    echo -e "${BLUE}查看日志${NC}"
    echo -e "${BLUE}======================================${NC}"
    echo ""
    echo -e "${GREEN}1. Backend 日志${NC}"
    echo -e "${GREEN}2. React UI 日志${NC}"
    echo -e "${GREEN}3. Streamlit 日志${NC}"
    echo -e "${GREEN}4. 返回${NC}"
    echo ""
    echo -n -e "${YELLOW}请选择 (1-4): ${NC}"
    read -r choice
    echo ""

    case $choice in
        1)
            echo -e "${BLUE}--- Backend 日志 (最后50行) ---${NC}"
            tail -n 50 "$LOGS_DIR/backend.log"
            ;;
        2)
            echo -e "${BLUE}--- React UI 日志 (最后50行) ---${NC}"
            tail -n 50 "$LOGS_DIR/react.log"
            ;;
        3)
            echo -e "${BLUE}--- Streamlit 日志 (最后50行) ---${NC}"
            tail -n 50 "$LOGS_DIR/streamlit.log"
            ;;
        4)
            return
            ;;
        *)
            echo -e "${RED}❌ 无效选择${NC}"
            ;;
    esac

    echo ""
    read -p "按Enter键继续..."
}

# 主程序
main() {
    while true; do
        show_menu

        case $choice in
            1)
                start_backend
                start_react
                echo -e "${GREEN}======================================${NC}"
                echo -e "${GREEN}所有服务已启动！${NC}"
                echo -e "${GREEN}======================================${NC}"
                echo ""
                echo -e "${GREEN}🌐 访问地址:${NC}"
                echo -e "${GREEN}   React UI: http://localhost:$REACT_PORT${NC}"
                echo -e "${GREEN}   Streamlit: http://localhost:$STREAMLIT_PORT${NC}"
                echo -e "${GREEN}   Backend API: http://localhost:$BACKEND_PORT${NC}"
                echo ""
                read -p "按Enter键继续..."
                ;;
            2)
                start_backend
                read -p "按Enter键继续..."
                ;;
            3)
                start_react
                read -p "按Enter键继续..."
                ;;
            4)
                start_streamlit
                read -p "按Enter键继续..."
                ;;
            5)
                stop_all
                read -p "按Enter键继续..."
                ;;
            6)
                check_status
                read -p "按Enter键继续..."
                ;;
            7)
                view_logs
                ;;
            8)
                echo -e "${GREEN}👋 再见！${NC}"
                exit 0
                ;;
            *)
                echo -e "${RED}❌ 无效选择，请重试${NC}"
                sleep 1
                ;;
        esac
    done
}

# 如果有参数，直接执行
if [ "$1" = "start" ]; then
    echo -e "${GREEN}🚀 一键启动所有服务...${NC}"
    echo ""
    start_backend
    start_react
    echo -e "${GREEN}======================================${NC}"
    echo -e "${GREEN}所有服务已启动！${NC}"
    echo -e "${GREEN}======================================${NC}"
    echo ""
    echo -e "${GREEN}🌐 访问地址:${NC}"
    echo -e "${GREEN}   React UI: http://localhost:$REACT_PORT${NC}"
    echo -e "${GREEN}   Streamlit: http://localhost:$STREAMLIT_PORT${NC}"
    echo -e "${GREEN}   Backend API: http://localhost:$BACKEND_PORT${NC}"
    echo ""
elif [ "$1" = "stop" ]; then
    stop_all
elif [ "$1" = "status" ]; then
    check_status
elif [ "$1" = "restart" ]; then
    stop_all
    sleep 2
    start_backend
    start_react
    echo -e "${GREEN}✅ 所有服务已重启${NC}"
else
    main
fi
