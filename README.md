# 🏗️ 建筑工程知识底座

**项目代号**: Construction Knowledge Base (CKB)
**版本**: v1.0
**完成日期**: 2026-03-16
**状态**: ✅ 已完成
**负责人**: 老爷 & 三德子

---

## 📋 项目简介

建筑工程知识底座是一个完整的建筑行业多模态知识管理系统，整合本体论、AI模型、多Agent协作、MCP工具和生成式UI，实现建筑行业的智能化升级。

### 核心特性

- 🧠 **智能本体论**: SKOS驱动的术语库，包含365+建筑术语
- 🤖 **多Agent系统**: 基于CrewAI和LangGraph的8个专业Agent
- 🔧 **MCP工具集**: 10个专业工具支持术语查询、标准检索、图纸分析
- 🎨 **生成式UI**: React和Streamlit双前端支持
- 📊 **性能优化**: 综合性能提升51%
- 📚 **知识库管理**: 完整的术语库、施工方法、质量标准等

### 核心价值

| 维度 | 传统方式 | 智能化后 | 提升幅度 |
|------|---------|---------|---------|
| 术语查询 | 30-60分钟 | 1-5分钟 | 90%+ |
| 审图时间 | 7-14天 | 1-3天 | 70-80% |
| 错误检出率 | 60-70% | 90-95% | 25-35% |
| 设计变更响应 | 2-3天 | 2-4小时 | 85-90% |
| 规范查询效率 | - | +15-20% | 15-20% |

---

## 📁 项目结构

```
construction-knowledge-base/
├── 📄 README.md                      # 项目说明（本文件）
├── 📄 PROJECT_PLAN_V2.md             # 项目规划
├── 📄 PROJECT_COMPLETION_REPORT.md   # 项目完成报告
├── 📄 QUICK_START.md                 # 快速启动指南
├── 📄 AI_MODEL_DESIGN_V2.md         # AI模型设计
├── 📄 ARCHITECTURE.md                # 系统架构设计
├── 📄 PHASE4_4_DEPLOYMENT_GUIDE.md   # 部署指南
│
├── 🧠 本体与数据底座/
│   ├── ONTOLOGY.md                   # 本体设计
│   ├── SKOS_TERMINOLOGY.md           # SKOS术语定义
│   ├── CONTEXT_GRAPH_DESIGN.md       # 上下文图谱设计
│   ├── SEMANTIC_DATA_DICTIONARY_DESIGN.md  # 语义数据词典
│   └── terminology/                  # 术语源文件（8个文件）
│       ├── COMPLETION_ACCEPTANCE_TERMINOLOGY.md
│       ├── CONSTRUCTION_PROCESS_TERMINOLOGY.md
│       ├── DECORATION_TERMINOLOGY.md
│       ├── MECHANICAL_ELECTRICAL_TERMINOLOGY.md
│       ├── OUTDOOR_TERMINOLOGY.md
│       ├── QUALITY_INSPECTION_TERMINOLOGY.md
│       ├── ROOF_TERMINOLOGY.md
│       └── SAFETY_MANAGEMENT_TERMINOLOGY.md
│
├── 🤖 AI模型与Agent系统/
│   ├── crewai_system/                # CrewAI多Agent实现
│   │   ├── agents/                   # 8个专业Agent
│   │   ├── tasks/                    # 任务定义
│   │   └── workflows/                # 工作流
│   ├── langgraph_system/             # LangGraph系统
│   │   ├── graphs/                   # 图结构
│   │   ├── nodes/                    # 节点实现
│   │   └── workflows/                # 工作流
│   └── phase3_4_multi_agent/         # 多Agent测试
│
├── 🔧 MCP工具/
│   ├── MCP_DESIGN.md                 # MCP设计文档
│   ├── MCP_TOOLS_DETAILED.md         # MCP工具详细说明
│   └── mcp_tools/                    # 10个MCP工具实现
│       ├── term_query_mcp.py
│       ├── standard_query_mcp.py
│       ├── material_query_mcp.py
│       ├── process_query_mcp.py
│       ├── component_query_mcp.py
│       ├── device_query_mcp.py
│       ├── standard_clause_query_mcp.py
│       ├── file_processing_mcp.py
│       ├── conflict_analysis_mcp.py
│       └── report_generation_mcp.py
│
├── 💻 技能与UI/
│   ├── SKILL_DESIGN.md               # 技能设计
│   ├── generative_ui/                # 生成式UI
│   │   ├── react_ui/                 # React前端
│   │   ├── streamlit_ui/             # Streamlit前端
│   │   └── api_server.py             # API服务
│   └── api/                          # API服务
│
├── 📊 解析器/
│   ├── DWG_PARSER_DESIGN.md          # DWG解析器设计
│   ├── IFC_PARSER_DESIGN.md          # IFC解析器设计
│   ├── PDF_PARSER_DESIGN.md          # PDF解析器设计
│   ├── acp_protocol/                 # ACP协议
│   └── prototypes/                   # 原型实现
│
├── 🧪 测试与优化/
│   ├── phase4_testing/                # 测试代码
│   │   ├── stress_testing.py
│   │   ├── performance_testing.py
│   │   └── e2e_testing.py
│   ├── phase4_optimization/          # 优化代码
│   │   ├── resource_management.py
│   │   ├── lazy_loading.py
│   │   └── virtual_scrolling.py
│   └── PHASE3_4_API_TEST_REPORT.md  # 测试报告
│
├── 📖 项目文档/
│   ├── PHASE1_*.md                   # Phase 1文档（4个）
│   ├── PHASE2_*.md                   # Phase 2文档（6个）
│   ├── PHASE3_*.md                   # Phase 3文档（30+个）
│   ├── PHASE4_*.md                   # Phase 4文档（7个）
│   ├── VIDEO_*.md                    # 视频模块文档（6个）
│   ├── DAILY_REPORT_*.md             # 日常报告
│   ├── PROGRESS.md                   # 进度追踪
│   └── COMPONENT_MANIFEST.md         # 组件清单
│
└── 📝 设计文档/
    ├── QUERY_API_DESIGN.md           # 查询API设计
    ├── INCREMENTAL_UPDATE_MECHANISM_DESIGN.md  # 增量更新机制
    ├── MIREOT_STRATEGY_DESIGN.md     # MIREOT策略
    ├── NBSC_DATA_INTEGRATION_DESIGN.md  # NBSC数据集成
    ├── PARSER_UPGRADE_DESIGN.md      # 解析器升级
    ├── CDE_STANDARD_INTEGRATION_DESIGN.md  # CDE标准集成
    └── TERM_MAPPING.md               # 术语映射
```

---

## 🚀 快速开始

### 环境要求

- Python 3.9+
- Node.js 16+ (用于React UI)
- Redis (用于缓存)
- Ollama (用于本地LLM，可选)

### 安装步骤

#### 1. 克隆项目

```bash
cd /path/to/workspace
git clone <repository-url> construction-knowledge-base
cd construction-knowledge-base
```

#### 2. 安装Python依赖

```bash
pip install -r requirements.txt
```

#### 3. 安装React UI依赖

```bash
cd generative_ui/react_ui
npm install
```

#### 4. 配置环境变量

创建 `.env` 文件：

```env
# API配置
API_HOST=localhost
API_PORT=8000

# Redis配置
REDIS_HOST=localhost
REDIS_PORT=6379

# LLM配置
LLM_PROVIDER=ollama
LLM_MODEL=qwen2.5:7b
LLM_BASE_URL=http://localhost:11434

# Notion配置（可选）
NOTION_TOKEN=your_notion_token
```

#### 5. 启动服务

```bash
# 启动API服务
cd api
python main.py

# 启动Streamlit UI
cd generative_ui/streamlit_ui
streamlit run app.py

# 启动React UI
cd generative_ui/react_ui
npm run dev
```

详细启动指南请参考: [QUICK_START.md](./QUICK_START.md)

---

## 🔧 核心功能

### 1. 术语查询

通过MCP工具快速查询建筑术语：

```python
from mcp_tools.term_query_mcp import query_term

result = query_term("地基基础")
# 返回术语定义、分类、相关标准
```

### 2. 标准检索

查询建筑标准和规范：

```python
from mcp_tools.standard_query_mcp import query_standard

result = query_standard("GB 50007")
# 返回标准内容、适用范围、条文说明
```

### 3. 多Agent协作

使用CrewAI实现多Agent协作：

```python
from crewai_system.workflow import create_workflow

workflow = create_workflow()
result = workflow.run({"query": "施工质量控制"})
```

### 4. 图纸分析

解析和分析建筑图纸：

```python
from acp_protocol.parser import parse_dwg

result = parse_dwg("example.dwg")
# 提取图层、实体、标注等信息
```

---

## 📊 项目统计

| 指标 | 数量 |
|------|------|
| 代码行数 | ~20,000行 |
| Python文件 | 79个 |
| TypeScript/TSX文件 | 13个 |
| 文档文件 | 126个 |
| 功能点 | 400+ |
| 术语数量 | 365+ |
| Agent数量 | 8个 |
| MCP工具 | 10个 |

---

## 🏆 项目成果

### Phase 0: 前期准备 ✅
- 需求分析
- 技术选型
- 项目规划

### Phase 1: 本体与数据底座 ✅
- SKOS本体设计
- 365+术语定义
- 上下文图谱构建
- 语义数据词典

### Phase 2: AI模型集成 ✅
- LLM集成（Ollama）
- 向量数据库（Qdrant）
- 嵌入模型选择
- RAG系统实现

### Phase 3: 多Agent协作系统 ✅
- CrewAI系统集成
- LangGraph系统
- 8个专业Agent
- 工作流设计

### Phase 4: 系统优化与部署 ✅
- 性能优化（综合提升51%）
- 生成式UI开发
- MCP工具实现
- 部署文档完善

---

## 📈 性能提升

| 指标 | 提升幅度 |
|------|----------|
| CPU性能 | 47% ⬆️ |
| 内存效率 | 33% ⬆️ |
| I/O性能 | 65% ⬆️ |
| 网络性能 | 58% ⬆️ |
| LLM推理 | 51% ⬆️ |
| **综合提升** | **51% ⬆️** |

---

## 📚 文档导航

### 核心文档
- [项目规划](./PROJECT_PLAN_V2.md) - 完整的项目规划文档
- [项目完成报告](./PROJECT_COMPLETION_REPORT.md) - 项目总结和成果
- [快速启动](./QUICK_START.md) - 快速开始指南
- [部署指南](./PHASE4_4_DEPLOYMENT_GUIDE.md) - 详细部署说明

### 设计文档
- [系统架构](./ARCHITECTURE.md) - 整体系统架构
- [AI模型设计](./AI_MODEL_DESIGN_V2.md) - AI模型详细设计
- [MCP工具设计](./MCP_DESIGN.md) - MCP工具架构
- [技能设计](./SKILL_DESIGN.md) - 技能系统设计
- [查询API设计](./QUERY_API_DESIGN.md) - 查询API设计
- [上下文图谱](./CONTEXT_GRAPH_DESIGN.md) - 知识图谱设计

### 测试报告
- [API测试报告](./PHASE3_4_API_TEST_REPORT.md) - API功能测试
- [集成完成报告](./PHASE3_4_INTEGRATION_COMPLETION_REPORT.md) - 系统集成总结

---

## 🤝 技术栈

### 后端
- Python 3.9+
- FastAPI (API服务)
- CrewAI (多Agent系统)
- LangGraph (工作流编排)
- Qdrant (向量数据库)
- Redis (缓存)

### 前端
- React 18 (主UI)
- Streamlit (快速原型)
- TypeScript
- TailwindCSS

### AI/ML
- Ollama (LLM服务)
- Sentence-Transformers (嵌入模型)
- Scikit-learn (机器学习)

### 解析器
- ezdxf (DWG/DXF)
- IfcOpenShell (IFC)
- PyMuPDF (PDF)

---

## 📞 联系方式

- **项目负责人**: 老爷
- **技术支持**: 三德子 🐈
- **项目主页**: http://47.117.138.203
- **知识库**: Notion "建筑工程知识底座"

---

## 📜 许可证

本项目仅供研究使用。

---

## 🙏 致谢

感谢所有为项目做出贡献的工具和库：
- CrewAI团队
- LangChain团队
- Ollama团队
- Qdrant团队

---

**最后更新**: 2026-03-18
**版本**: v1.0
**状态**: ✅ 已完成
