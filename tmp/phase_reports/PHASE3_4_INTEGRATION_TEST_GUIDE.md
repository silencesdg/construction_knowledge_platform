# 🧪 Phase 3.4 集成测试指南

**项目**: 建筑工程知识底座
**阶段**: Phase 3.4 - 生成式UI（集成多Agent）
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 测试概述

Phase 3.4的集成测试包括：
1. 后端API服务器测试
2. React UI测试
3. 端到端集成测试

---

## 🚀 测试环境准备

### 1. 安装Python依赖

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui
pip3 install -r api_requirements.txt
```

### 2. 安装Node.js依赖

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui/react_ui
npm install
```

---

## 🧪 测试1: 后端API服务器

### 启动服务器

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui
chmod +x start_api_server.sh
./start_api_server.sh
```

### 测试API端点

#### 1. 健康检查

```bash
curl http://localhost:8000/health
```

**预期输出**:
```json
{
  "status": "healthy",
  "timestamp": "2026-03-15T11:45:00.000000",
  "version": "1.0.0"
}
```

#### 2. 获取所有Agent

```bash
curl http://localhost:8000/agents
```

**预期输出**:
```json
[
  {
    "id": "project",
    "name": "项目管理Agent",
    "description": "负责项目整体规划、进度控制、资源协调",
    "skills": ["项目规划", "进度管理", "资源协调", "风险控制"],
    "status": "idle"
  },
  ...
]
```

#### 3. 获取Agent详情

```bash
curl http://localhost:8000/agents/project
```

**预期输出**:
```json
{
  "id": "project",
  "name": "项目管理Agent",
  "description": "负责项目整体规划、进度控制、资源协调",
  "skills": ["项目规划", "进度管理", "资源协调", "风险控制"],
  "status": "idle"
}
```

#### 4. 聊天API（文本）

```bash
curl -X POST http://localhost:8000/chat \
  -F "agent_id=project" \
  -F "content=如何进行项目规划？" \
  -F "mode=text"
```

**预期输出**:
```json
{
  "message": "✅ 收到您的问题：**如何进行项目规划？**\n\n...",
  "metadata": {
    "agent": "project",
    "agent_name": "项目管理Agent",
    "mode": "text",
    "query_length": 9,
    "timestamp": "2026-03-15T11:45:00.000000",
    "capabilities": ["项目规划", "进度管理", "资源协调", "风险控制"]
  }
}
```

#### 5. CrewAI API

```bash
curl -X POST http://localhost:8000/crewai/execute \
  -H "Content-Type: application/json" \
  -d '{
    "crew_name": "ProjectManagementCrew",
    "tasks": [{"description": "制定项目计划"}],
    "agents": ["project"]
  }'
```

**预期输出**:
```json
{
  "result": "CrewAI执行完成\n\nCrew: ProjectManagementCrew\nTasks: 1\nAgents: 1",
  "metadata": {
    "crew_name": "ProjectManagementCrew",
    "tasks_count": 1,
    "agents": ["project"],
    "timestamp": "2026-03-15T11:45:00.000000"
  }
}
```

#### 6. LangGraph API

```bash
curl -X POST http://localhost:8000/langgraph/execute \
  -H "Content-Type: application/json" \
  -d '{
    "graph_name": "ConstructionGraph",
    "input": {"query": "如何进行质量控制？"},
    "config": {}
  }'
```

**预期输出**:
```json
{
  "result": "LangGraph执行完成\n\nGraph: ConstructionGraph\nInput: {\"query\": \"如何进行质量控制？\"}\nConfig: {}",
  "metadata": {
    "graph_name": "ConstructionGraph",
    "input": {"query": "如何进行质量控制？"},
    "config": {},
    "timestamp": "2026-03-15T11:45:00.000000"
  }
}
```

---

## 🧪 测试2: React UI

### 启动React UI

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui/react_ui
chmod +x start.sh
./start.sh
```

浏览器会自动打开 http://localhost:5173

### 测试功能

#### 1. Agent选择

- [ ] 选择不同的Agent
- [ ] 检查Agent信息显示
- [ ] 检查Agent能力标签

#### 2. 文本输入

- [ ] 输入文本消息
- [ ] 按Enter发送
- [ ] 按Shift+Enter换行
- [ ] 检查消息显示

#### 3. 图像输入

- [ ] 上传图像
- [ ] 预览图像
- [ ] 移除图像
- [ ] 发送图像消息

#### 4. 多模态输入

- [ ] 上传图像
- [ ] 上传文档
- [ ] 输入文本
- [ ] 发送多模态消息

#### 5. 消息显示

- [ ] 检查用户消息（右侧，蓝色）
- [ ] 检查Assistant消息（左侧，灰色）
- [ ] 检查Markdown渲染
- [ ] 检查元数据显示

#### 6. 重置对话

- [ ] 点击重置按钮
- [ ] 确认清空
- [ ] 检查消息清空

---

## 🧪 测试3: 端到端集成

### 测试流程

1. **启动后端服务器**
   ```bash
   cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui
   ./start_api_server.sh
   ```

2. **启动React UI**
   ```bash
   cd /home/songkl/.nanobot/workspace/construction-knowledge-base/generative_ui/react_ui
   ./start.sh
   ```

3. **测试Agent通信**
   - [ ] 选择Project Agent
   - [ ] 发送文本消息
   - [ ] 检查响应
   - [ ] 检查元数据

4. **测试CrewAI集成**
   - [ ] 选择Process Agent
   - [ ] 发送任务请求
   - [ ] 检查CrewAI响应

5. **测试LangGraph集成**
   - [ ] 选择Quality Agent
   - [ ] 发送查询
   - [ ] 检查LangGraph响应

6. **测试多模态功能**
   - [ ] 上传图像
   - [ ] 上传文档
   - [ ] 发送多模态消息
   - [ ] 检查响应

---

## 📋 测试清单

### 功能测试

- [ ] Agent选择
- [ ] 文本输入
- [ ] 图像上传
- [ ] 文档上传
- [ ] 多模态输入
- [ ] 消息显示
- [ ] Markdown渲染
- [ ] 重置对话

### API测试

- [ ] 健康检查
- [ ] 获取所有Agent
- [ ] 获取Agent详情
- [ ] 聊天API（文本）
- [ ] CrewAI API
- [ ] LangGraph API
- [ ] Agent状态API

### 集成测试

- [ ] React UI ↔ 后端API
- [ ] CrewAI集成
- [ ] LangGraph集成
- [ ] 多模态集成

### 用户体验测试

- [ ] 响应式设计
- [ ] 深色主题
- [ ] 流畅动画
- [ ] 错误处理
- [ ] 加载状态

---

## 🐛 已知问题

### 当前限制

1. **后端API使用模拟响应**
   - 问题: 当前版本使用模拟响应，未集成真实的CrewAI和LangGraph
   - 解决: 后续版本集成真实的Agent系统

2. **WebSocket未完全实现**
   - 问题: WebSocket服务已创建但未完全集成
   - 解决: 后续版本完善WebSocket功能

3. **文件上传未持久化**
   - 问题: 上传的文件未保存到服务器
   - 解决: 后续版本实现文件存储

4. **无认证机制**
   - 问题: API无认证机制
   - 解决: 后续版本添加JWT认证

---

## 🎯 测试结果

### 测试日期

- **测试人员**: 三德子 🐈
- **测试日期**: 2026-03-15
- **测试版本**: v1.0

### 测试通过率

| 测试类别 | 通过 | 失败 | 待测试 | 通过率 |
|---------|------|------|--------|--------|
| 功能测试 |  |  |  | - |
| API测试 |  |  |  | - |
| 集成测试 |  |  |  | - |
| 用户体验测试 |  |  |  | - |
| **总计** | **0** | **0** | **30+** | **-** |

---

## 🚀 下一步

### Phase 3.4 继续

1. ✅ 集成多Agent（完成）
2. ⏳ 测试验证（待开始）

### Phase 3.5: 系统集成

1. 整合所有组件
2. 端到端测试
3. 性能优化
4. 文档完善

---

**文档版本**: 1.0
**创建时间**: 2026-03-15
**状态**: 🟡 测试中
**下一步**: 执行测试
