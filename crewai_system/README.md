# 🏗️ 建筑工程知识底座 - 多Agent协作系统

基于CrewAI框架的建筑工程智能知识底座多Agent协作系统

**版本**: 2.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 系统概述

### 技术栈

| 层次 | 技术选型 | 说明 |
|------|---------|------|
| Agent框架 | CrewAI（主）+ LangGraph（辅） | 多Agent协作 |
| 大模型 | DeepSeek V3 / Qwen 2.5 | 中文大模型 |
| 向量数据库 | FAISS | 向量检索 |
| 图数据库 | Neo4j | 知识图谱 |
| 多模态 | Qwen2.5-VL | 图像理解 |
| OCR | PaddleOCR | 文档识别 |

### 系统架构

```
┌─────────────────────────────────────────────────┐
│              用户界面（Streamlit/React）          │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│              CrewAI多Agent协作层                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │Project   │  │Process   │  │Material  │      │
│  │ Agent    │  │ Agent    │  │ Agent    │      │
│  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │Quality   │  │Safety    │  │Cost      │      │
│  │ Agent    │  │ Agent    │  │ Agent    │      │
│  └──────────┘  └──────────┘  └──────────┘      │
│  ┌──────────┐  ┌──────────┐                      │
│  │Standard  │  │Document  │                      │
│  │ Agent    │  │ Agent    │                      │
│  └──────────┘  └──────────┘                      │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│              MCP工具层（10个工具）               │
│  mcp_query_ontology  mcp_search_terms          │
│  mcp_query_nbsc      mcp_ocr_image             │
│  mcp_query_graphrag   mcp_multimodal_analyze   │
│  ...                                          │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│            AI服务层（Phase 2云端API）            │
│  中文大模型  多模态模型  OCR  GraphRAG          │
└─────────────────┬───────────────────────────────┘
                  │
┌─────────────────▼───────────────────────────────┐
│           数据层（本体 + 知识图谱）               │
│  本体库  SKOS术语  GraphRAG  国家统计局        │
└─────────────────────────────────────────────────┘
```

---

## 👥 Agent列表

### 1. ProjectAgent - 项目管理Agent

**角色**: 项目管理专家
**目标**: 管理建筑工程项目的全生命周期
**工具**:
- mcp_query_ontology - 查询本体
- mcp_search_terms - 搜索术语
- mcp_llm_generate - 大模型生成

**任务**:
- 项目规划
- 进度跟踪
- 风险管理
- 资源调配

### 2. ProcessAgent - 施工流程Agent

**角色**: 施工流程专家
**目标**: 提供建筑工程施工流程指导
**工具**:
- mcp_query_graphrag - GraphRAG查询
- mcp_search_terms - 搜索术语
- mcp_multimodal_analyze - 多模态分析

**任务**:
- 流程设计
- 工艺指导
- 质量控制
- 安全管理

### 3. MaterialAgent - 材料管理Agent

**角色**: 材料管理专家
**目标**: 管理建筑工程材料采购、库存、使用
**工具**:
- mcp_query_nbsc - 查询国家统计局数据
- mcp_search_nbsc - 搜索国家统计局数据
- mcp_llm_generate - 大模型生成

**任务**:
- 材料选型
- 价格查询
- 供应商管理
- 库存管理

### 4. QualityAgent - 质量检测Agent

**角色**: 质量检测专家
**目标**: 进行建筑工程质量检测和评估
**工具**:
- mcp_query_graphrag - GraphRAG查询
- mcp_ocr_image - OCR识别
- mcp_multimodal_analyze - 多模态分析

**任务**:
- 质量检查
- 缺陷识别
- 验收管理
- 报告生成

### 5. SafetyAgent - 安全管理Agent

**角色**: 安全管理专家
**目标**: 进行建筑工程安全管理
**工具**:
- mcp_query_graphrag - GraphRAG查询
- mcp_multimodal_analyze - 多模态分析
- mcp_llm_generate - 大模型生成

**任务**:
- 安全评估
- 隐患识别
- 预防措施
- 应急管理

### 6. CostAgent - 成本控制Agent

**角色**: 成本控制专家
**目标**: 控制建筑工程项目成本
**工具**:
- mcp_query_nbsc - 查询国家统计局数据
- mcp_search_nbsc - 搜索国家统计局数据
- mcp_llm_generate - 大模型生成

**任务**:
- 成本估算
- 预算管理
- 造价分析
- 优化建议

### 7. StandardAgent - 规范查询Agent

**角色**: 建筑规范专家
**目标**: 查询和解读建筑工程相关规范
**工具**:
- mcp_query_ontology - 查询本体
- mcp_search_terms - 搜索术语
- mcp_query_graphrag - GraphRAG查询

**任务**:
- 规范查询
- 标准解读
- 合规检查
- 更新提醒

### 8. DocumentAgent - 文档管理Agent

**角色**: 文档管理专家
**目标**: 管理建筑工程相关文档
**工具**:
- mcp_ocr_image - OCR识别
- mcp_query_graphrag - GraphRAG查询
- mcp_llm_generate - 大模型生成

**任务**:
- 文档归档
- 文档检索
- 版本管理
- 文档生成

---

## 🚀 快速开始

### 1. 环境配置

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置大模型

创建`.env`文件：

```bash
# DeepSeek V3
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 或使用其他大模型
OPENAI_API_KEY=your_api_key_here
```

### 3. 运行系统

```bash
# 显示系统信息
python -m crewai.main --info

# 列出所有Agent
python -m crewai.main --list-agents

# 列出所有Crew
python -m crewai.main --list-crews

# 执行项目规划任务
python -m crewai.main --task project-planning \
  --project-info "住宅建筑项目，建筑面积10000平方米，工期18个月"

# 执行流程设计任务
python -m crewai.main --task process-design \
  --project-type "住宅建筑" \
  --requirements "满足质量、安全、环保要求"

# 执行全流程任务（多Agent协作）
python -m crewai.main --task full \
  --project-info "住宅建筑项目，建筑面积10000平方米" \
  --project-type "住宅建筑" \
  --requirements "满足质量、安全、环保要求"
```

### 4. 使用Python API

```python
from crewai import ConstructionCrewAISystem

# 初始化系统
system = ConstructionCrewAISystem()

# 显示系统信息
system.show_info()

# 执行项目规划任务
project_info = "住宅建筑项目，建筑面积10000平方米，工期18个月"
result = system.run_project_planning(project_info)

# 执行流程设计任务
result = system.run_process_design(
    project_type="住宅建筑",
    requirements="满足质量、安全、环保要求"
)

# 执行质量检测任务
result = system.run_quality_inspection(
    construction_area="主体结构",
    inspection_items=["结构", "装饰", "机电"]
)

# 执行全流程任务（多Agent协作）
input_data = {
    "project_info": "住宅建筑项目，建筑面积10000平方米",
    "project_type": "住宅建筑",
    "requirements": "满足质量、安全、环保要求"
}
result = system.run_full_process(input_data)
```

---

## 📁 项目结构

```
construction-knowledge-base/
├── crewai/                          # CrewAI多Agent系统
│   ├── __init__.py                  # 包初始化
│   ├── agents.py                    # Agent配置（8个Agent）
│   ├── tasks.py                     # 任务配置（8类任务）
│   ├── main.py                      # 主程序
│   ├── requirements.txt             # 依赖列表
│   └── README.md                    # 使用说明
├── mcp_tools/                       # MCP工具（10个）
│   ├── ontology_tools.py            # 本体查询工具
│   ├── nbsc_tools.py                # 国家统计局工具
│   ├── graphrag_tools.py            # GraphRAG工具
│   ├── ocr_tools.py                 # OCR工具
│   └── ...
├── outputs/                         # 输出目录
├── logs/                            # 日志目录
└── venv/                            # 虚拟环境
```

---

## 🔧 MCP工具集成

### 工具清单（10个）

| 工具名称 | 功能 | 集成状态 |
|---------|------|---------|
| mcp_query_ontology | 查询本体 | ⏳ 待集成 |
| mcp_search_terms | 搜索术语 | ⏳ 待集成 |
| mcp_get_ontology_stats | 获取本体统计 | ⏳ 待集成 |
| mcp_query_nbsc | 查询国家统计局数据 | ⏳ 待集成 |
| mcp_search_nbsc | 搜索国家统计局数据 | ⏳ 待集成 |
| mcp_query_graphrag | GraphRAG查询 | ⏳ 待集成 |
| mcp_graphrag_search | GraphRAG搜索 | ⏳ 待集成 |
| mcp_ocr_image | OCR识别 | ⏳ 待集成 |
| mcp_multimodal_analyze | 多模态分析 | ⏳ 待集成 |
| mcp_llm_generate | 大模型生成 | ⏳ 待集成 |

---

## 📋 下一步计划

### Phase 3.1 - CrewAI快速原型（进行中）

- [x] 1.1 安装配置CrewAI（进行中）
- [ ] 1.2 定义8个Agent角色（已完成）
- [ ] 1.3 实现CrewAI工作流（已完成）
- [ ] 1.4 集成10个MCP工具
- [ ] 1.5 测试验证

### Phase 3.2 - LangGraph复杂工作流

- [ ] 2.1 安装配置LangGraph
- [ ] 2.2 设计Agent图
- [ ] 2.3 实现条件逻辑
- [ ] 2.4 集成GraphRAG
- [ ] 2.5 测试验证

### Phase 3.3 - ACP通信协议

- [ ] 3.1 设计ACP协议
- [ ] 3.2 实现消息传递
- [ ] 3.3 实现错误处理
- [ ] 3.4 实现重试机制
- [ ] 3.5 测试验证

### Phase 3.4 - 生成式UI

- [ ] 4.1 Streamlit原型
- [ ] 4.2 React生产版
- [ ] 4.3 集成多Agent
- [ ] 4.4 测试验证

---

## 📚 参考文档

| 文档 | 说明 |
|------|------|
| PHASE3_TASK_PLANNING.md | Phase 3任务规划 |
| AGENT_FRAMEWORK_COMPARISON.md | 多Agent框架对比 |
| PROJECT_PLAN_V2.md | 项目规划 |
| HEARTBEAT.md | 心跳任务 |

---

## 💡 使用示例

### 示例1：项目规划

```python
from crewai import ConstructionCrewAISystem

system = ConstructionCrewAISystem()

project_info = """
项目名称：某某住宅小区
项目类型：住宅建筑
建筑面积：10000平方米
建筑高度：地上15层，地下2层
结构类型：框架-剪力墙结构
工期要求：18个月
质量要求：符合国家现行建筑工程施工质量验收规范
安全要求：零事故
环保要求：符合绿色建筑标准
"""

result = system.run_project_planning(project_info)
print(result)
```

### 示例2：流程设计

```python
from crewai import ConstructionCrewAISystem

system = ConstructionCrewAISystem()

result = system.run_process_design(
    project_type="住宅建筑",
    requirements="""
    1. 满足国家现行建筑工程施工质量验收规范
    2. 确保施工安全，零事故
    3. 符合绿色建筑标准
    4. 优化施工工艺，提高施工效率
    """
)
print(result)
```

### 示例3：多Agent协作

```python
from crewai import ConstructionCrewAISystem

system = ConstructionCrewAISystem()

input_data = {
    "project_info": "住宅建筑项目，建筑面积10000平方米",
    "project_type": "住宅建筑",
    "requirements": "满足质量、安全、环保要求"
}

result = system.run_full_process(input_data)
print(result)
```

---

**文档版本**: 2.0
**最后更新**: 2026-03-15
**状态**: 🟡 Phase 3.1 进行中
**下一步**: 完成CrewAI安装，开始MCP工具集成
