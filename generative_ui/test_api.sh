#!/bin/bash

# Phase 3.4 UI交互测试 - API自动化测试脚本
# 测试所有后端API端点的功能

BASE_URL="http://localhost:8000"
FAILED=0
PASSED=0

echo "======================================"
echo "Phase 3.4 UI交互测试 - API测试"
echo "======================================"
echo ""

# 颜色定义
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 测试函数
test_api() {
    local test_name="$1"
    local url="$2"
    local method="$3"
    local data="$4"
    
    echo -n "测试: $test_name ... "
    
    if [ -z "$data" ]; then
        response=$(curl -s -X "$method" "$url" -w "\n%{http_code}")
    else
        response=$(curl -s -X "$method" "$url" -H "Content-Type: application/json" -d "$data" -w "\n%{http_code}")
    fi
    
    http_code=$(echo "$response" | tail -n1)
    body=$(echo "$response" | sed '$d')
    
    if [ "$http_code" == "200" ]; then
        echo -e "${GREEN}✅ 通过${NC}"
        ((PASSED++))
        return 0
    else
        echo -e "${RED}❌ 失败 (HTTP $http_code)${NC}"
        echo "  响应: $body"
        ((FAILED++))
        return 1
    fi
}

# 1. 健康检查
test_api "健康检查" "$BASE_URL/health" "GET" ""

# 2. 系统状态
test_api "系统状态" "$BASE_URL/status" "GET" ""

# 3. 获取所有Agent
test_api "获取所有Agent" "$BASE_URL/agents" "GET" ""

# 4. 获取特定Agent
test_api "获取项目Agent" "$BASE_URL/agents/project" "GET" ""

# 5. 启动Agent
test_api "启动项目Agent" "$BASE_URL/agents/project/start" "POST" ""

# 6. 查询Agent状态
test_api "查询Agent状态" "$BASE_URL/agents/project/status" "GET" ""

# 7. 停止Agent
test_api "停止项目Agent" "$BASE_URL/agents/project/stop" "POST" ""

# 8. 聊天API - 文本模式
echo -n "测试: 聊天API（文本模式） ... "
response=$(curl -s -X POST "$BASE_URL/chat" \
  -F "agent_id=project" \
  -F "content=你好" \
  -F "mode=text" -w "\n%{http_code}")
http_code=$(echo "$response" | tail -n1)
if [ "$http_code" == "200" ]; then
    echo -e "${GREEN}✅ 通过${NC}"
    ((PASSED++))
else
    echo -e "${RED}❌ 失败 (HTTP $http_code)${NC}"
    ((FAILED++))
fi

# 9. CrewAI执行
test_api "CrewAI执行" "$BASE_URL/crewai/execute" "POST" '{"crew_name":"TestCrew","tasks":[],"agents":["project"]}'

# 10. LangGraph执行
test_api "LangGraph执行" "$BASE_URL/langgraph/execute" "POST" '{"graph_name":"TestGraph","input":{},"config":{}}'

echo ""
echo "======================================"
echo "测试结果"
echo "======================================"
echo -e "通过: ${GREEN}$PASSED${NC}"
echo -e "失败: ${RED}$FAILED${NC}"
echo "总计: $((PASSED + FAILED))"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✅ 所有测试通过！${NC}"
    exit 0
else
    echo -e "${RED}❌ 有 $FAILED 个测试失败${NC}"
    exit 1
fi
