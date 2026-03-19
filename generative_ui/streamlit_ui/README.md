# Streamlit UI - 使用说明

**项目**: 建筑工程知识底座
**组件**: Streamlit UI
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 简介

Streamlit UI是建筑工程知识底座的Web界面原型，支持：
- 多Agent交互
- 多模态输入（文本、图像、文档）
- 实时对话
- 消息历史管理

---

## 🚀 快速开始

### 安装依赖

```bash
cd generative_ui/streamlit_ui
pip install -r requirements.txt
```

### 运行UI

```bash
cd generative_ui/streamlit_ui
streamlit run app.py
```

浏览器会自动打开 `http://localhost:8501`

---

## 🎯 功能特性

### 1. 多Agent选择

支持8个专业Agent：
- ProjectAgent（项目管理）
- ProcessAgent（施工流程）
- MaterialAgent（材料管理）
- QualityAgent（质量控制）
- SafetyAgent（安全管理）
- CostAgent（成本管理）
- StandardAgent（标准规范）
- DocumentAgent（文档管理）

### 2. 多模态输入

- **文本输入**: 纯文本查询
- **图像输入**: 上传图纸或照片
- **多模态输入**: 同时上传图像和文档

### 3. 实时对话

- 显示历史消息
- 支持Markdown格式
- 显示详细元数据

### 4. 系统状态

- 显示总消息数
- 显示当前Agent
- 支持重置对话

---

## 📋 文件结构

```
generative_ui/streamlit_ui/
├── app.py                    # Streamlit应用
├── requirements.txt          # Python依赖
└── README.md                # 使用说明
```

---

## 🎨 界面截图

### 主界面

```
┌─────────────────────────────────────────┐
│  🏗️ 建筑工程知识底座                    │
├─────────────────────────────────────────┤
│  [侧边栏]          [主对话区域]          │
│  - 选择Agent       - 消息历史          │
│  - 输入模式         - 输入区域          │
│  - 系统状态                              │
├─────────────────────────────────────────┤
│  📝 输入您的查询                        │
│  [文本输入框]        [发送按钮]          │
└─────────────────────────────────────────┘
```

---

## 🔧 配置选项

### 修改可用Agent

编辑 `app.py` 中的 `get_available_agents()` 函数：

```python
def get_available_agents():
    return [
        "ProjectAgent",
        "ProcessAgent",
        # 添加更多Agent...
    ]
```

### 修改Agent信息

编辑 `app.py` 中的 `agent_info` 字典：

```python
agent_info = {
    "ProjectAgent": {
        "name": "项目管理Agent",
        "description": "负责项目整体规划、进度控制、资源协调",
        "skills": ["项目规划", "进度管理", "资源协调", "风险控制"]
    },
    # 添加更多信息...
}
```

---

## 🧪 测试

### 测试文本输入

1. 选择"项目管理Agent"
2. 输入模式选择"文本输入"
3. 输入："混凝土施工需要注意什么？"
4. 点击"发送"

### 测试图像输入

1. 选择"质量控制Agent"
2. 输入模式选择"图像输入"
3. 上传一张图纸
4. 输入："这张图纸中的结构是什么？"
5. 点击"发送"

### 测试多模态输入

1. 选择"施工流程Agent"
2. 输入模式选择"多模态输入"
3. 上传图纸和文档
4. 输入问题
5. 点击"发送"

---

## 🚀 下一步

### 集成多Agent

修改 `process_user_query()` 函数，集成实际的Agent系统：

```python
def process_user_query(query: str, agent_name: str) -> tuple[str, dict]:
    # 集成CrewAI
    if agent_name in CREW_AGENTS:
        crew = create_crew(agent_name)
        result = crew.kickoff({"query": query})
        return str(result), {"agent": agent_name, "framework": "CrewAI"}

    # 集成LangGraph
    elif agent_name in LANGGRAPH_AGENTS:
        graph = create_graph(agent_name)
        result = graph.invoke({"query": query})
        return str(result), {"agent": agent_name, "framework": "LangGraph"}

    else:
        return "Agent not found", {"agent": agent_name}
```

### 集成多模态

修改图像处理逻辑，集成实际的OCR和多模态模型：

```python
if uploaded_file:
    # 使用OCR识别图像
    ocr_result = ocr_service.recognize(uploaded_file)

    # 使用多模态模型理解图像
    image_understanding = multimodal_service.analyze(uploaded_file, user_input)

    # 结合图像理解和查询
    response = f"{image_understanding}\n\n{user_input}"
```

---

## 📋 已知限制

- 当前版本使用模拟响应
- 多Agent集成待完成
- 多模态集成待完成
- 图像识别功能待实现

---

## 🎯 未来计划

### v1.1

- 集成CrewAI Agent系统
- 集成LangGraph Agent系统
- 实现ACP协议通信

### v1.2

- 集成OCR图像识别
- 集成多模态模型
- 支持文档上传和解析

### v2.0

- 重构为React版本
- 实现生成式UI
- 支持更丰富的交互

---

## 📋 参考资料

- [Streamlit文档](https://docs.streamlit.io/)
- [CrewAI文档](https://docs.crewai.com/)
- [LangGraph文档](https://langchain-ai.github.io/langgraph/)

---

**文档版本**: 1.0
**创建时间**: 2026-03-15
**状态**: 🟢 正常
