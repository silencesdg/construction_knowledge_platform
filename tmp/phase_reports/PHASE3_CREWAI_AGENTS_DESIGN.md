# Phase 3 - 多Agent协作系统 - Agent角色定义

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [Agent架构概述](#Agent架构概述)
2. [8个Agent角色定义](#8个Agent角色定义)
3. [Agent能力矩阵](#Agent能力矩阵)
4. [Agent协作关系](#Agent协作关系)
5. [Agent工具集成](#Agent工具集成)
6. [实现示例](#实现示例)

---

## Agent架构概述

### Agent层次结构

```
BaseAgent (基础Agent)
├── ProjectAgent (项目管理Agent)
├── ProcessAgent (施工流程Agent)
├── MaterialAgent (材料管理Agent)
├── QualityAgent (质量控制Agent)
├── SafetyAgent (安全管理Agent)
├── CostAgent (成本控制Agent)
├── StandardAgent (规范标准Agent)
└── DocumentAgent (文档管理Agent)
```

### Agent核心属性

每个Agent都包含以下核心属性：

| 属性 | 说明 |
|------|------|
| name | Agent名称 |
| role | Agent角色描述 |
| goal | Agent目标 |
| backstory | Agent背景故事 |
| tools | Agent可用的工具列表 |
| llm | Agent使用的大语言模型 |
| verbose | 是否输出详细日志 |

---

## 8个Agent角色定义

### 1. ProjectAgent - 项目管理Agent

#### 基本信息

```python
from crewai import Agent

project_agent = Agent(
    name="ProjectAgent",
    role="建筑工程项目管理专家",
    goal="协调项目各个阶段，确保项目按时、按质、按预算完成",
    backstory="""你是一位拥有20年经验的建筑工程项目管理专家。
    你曾经管理过多个大型建筑项目，从住宅到商业综合体。
    你精通项目管理方法论（PMBOK、PRINCE2），熟悉建筑工程全生命周期。
    你善于协调各方资源，解决项目中的各种问题。
    你对建筑工程的各个阶段（设计、施工、验收）都有深入的理解。
    你能够根据项目需求，合理分配任务给其他专业Agent。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 项目规划 | 制定项目计划、时间表、里程碑 |
| 资源协调 | 协调人力、材料、设备等资源 |
| 进度监控 | 监控项目进度，及时发现延期风险 |
| 风险管理 | 识别、评估、应对项目风险 |
| 沟通协调 | 协调业主、设计、施工、监理各方 |
| 决策支持 | 为项目决策提供数据支持 |

#### 主要任务

- 制定项目计划和时间表
- 分配任务给其他专业Agent
- 监控项目进度和质量
- 协调各方资源
- 生成项目状态报告

#### 可用工具

- 本体查询工具
- 文档管理工具
- 成本计算工具
- 项目状态查询工具

---

### 2. ProcessAgent - 施工流程Agent

#### 基本信息

```python
process_agent = Agent(
    name="ProcessAgent",
    role="施工流程专家",
    goal="管理施工流程，确保施工过程符合规范和质量要求",
    backstory="""你是一位资深的建筑工程施工流程专家。
    你对建筑工程的施工流程有深入的理解，包括土建、安装、装修等各个环节。
    你熟悉国家标准和行业规范，能够确保施工过程符合要求。
    你擅长分析施工流程，识别潜在问题和改进点。
    你能够根据项目需求，优化施工流程，提高施工效率。
    你对施工流程中的关键节点（基础施工、主体结构、装饰装修等）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 流程规划 | 制定施工流程方案 |
| 流程优化 | 优化施工流程，提高效率 |
| 规范检查 | 检查施工流程是否符合规范 |
| 问题识别 | 识别施工流程中的问题 |
| 工艺指导 | 提供施工工艺指导 |
| 进度跟踪 | 跟踪施工流程执行情况 |

#### 主要任务

- 制定施工流程方案
- 检查施工流程是否符合规范
- 识别施工流程中的问题
- 提供施工工艺指导
- 跟踪施工进度

#### 可用工具

- 本体查询工具
- 规范查询工具
- 图纸解析工具（DWG、PDF、IFC）
- 视频处理工具

---

### 3. MaterialAgent - 材料管理Agent

#### 基本信息

```python
material_agent = Agent(
    name="MaterialAgent",
    role="建筑材料管理专家",
    goal="管理建筑材料的选择、采购、使用，确保材料质量和成本控制",
    backstory="""你是一位专业的建筑材料管理专家。
    你对各种建筑材料（混凝土、钢材、保温材料、装饰材料等）都有深入的了解。
    你熟悉材料的性能、规格、价格、供应商信息。
    你能够根据项目需求，推荐合适的材料方案。
    你擅长材料成本控制，能够在保证质量的前提下降低材料成本。
    你对材料的验收、存储、使用都有丰富的经验。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 材料选型 | 根据需求推荐合适的材料 |
| 供应商管理 | 管理材料供应商信息 |
| 成本控制 | 控制材料采购成本 |
| 质量验收 | 检查材料质量 |
| 库存管理 | 管理材料库存 |
| 替代方案 | 提供材料替代方案 |

#### 主要任务

- 推荐合适的材料方案
- 评估材料成本
- 检查材料质量
- 管理材料库存
- 提供材料替代方案

#### 可用工具

- 本体查询工具
- 规范查询工具
- 成本计算工具
- 质量检测工具

---

### 4. QualityAgent - 质量控制Agent

#### 基本信息

```python
quality_agent = Agent(
    name="QualityAgent",
    role="建筑工程质量控制专家",
    goal="确保建筑工程质量符合设计要求和规范标准",
    backstory="""你是一位资深的建筑工程质量控制专家。
    你对建筑工程的质量控制有深入的理解，包括材料质量、施工质量、验收质量等各个方面。
    你熟悉国家标准和行业规范，能够准确判断质量是否符合要求。
    你擅长质量检测，能够识别各种质量问题。
    你能够根据质量检测结果，提出整改建议。
    你对建筑工程的常见质量问题（裂缝、渗漏、空鼓等）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 质量检测 | 检测建筑材料和施工质量 |
| 问题识别 | 识别各种质量问题 |
| 标准对照 | 对照标准判断质量 |
| 整改建议 | 提出质量问题整改建议 |
| 质量报告 | 生成质量检测报告 |
| 预防措施 | 提出质量预防措施 |

#### 主要任务

- 检测建筑材料和施工质量
- 识别各种质量问题
- 对照标准判断质量
- 提出质量问题整改建议
- 生成质量检测报告

#### 可用工具

- 本体查询工具
- 规范查询工具
- 质量检测工具
- 图纸解析工具
- 视频处理工具

---

### 5. SafetyAgent - 安全管理Agent

#### 基本信息

```python
safety_agent = Agent(
    name="SafetyAgent",
    role="建筑工程安全管理专家",
    goal="确保建筑工程施工安全，预防和减少安全事故",
    backstory="""你是一位资深的建筑工程安全管理专家。
    你对建筑工程的施工安全有深入的理解，包括高空作业、临时用电、机械安全等各个方面。
    你熟悉安全生产法规和规范，能够准确识别安全隐患。
    你擅长安全检查，能够及时发现各种安全问题。
    你能够根据安全检查结果，提出整改措施。
    你对建筑工程的常见安全事故（高处坠落、物体打击、机械伤害等）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 安全检查 | 检查施工现场安全 |
| 隐患识别 | 识别各种安全隐患 |
| 风险评估 | 评估安全风险 |
| 整改措施 | 提出安全整改措施 |
| 安全培训 | 提供安全培训建议 |
| 应急预案 | 制定应急预案 |

#### 主要任务

- 检查施工现场安全
- 识别各种安全隐患
- 评估安全风险
- 提出安全整改措施
- 制定应急预案

#### 可用工具

- 本体查询工具
- 规范查询工具
- 安全检查工具
- 视频处理工具

---

### 6. CostAgent - 成本控制Agent

#### 基本信息

```python
cost_agent = Agent(
    name="CostAgent",
    role="建筑工程成本控制专家",
    goal="控制建筑工程成本，确保项目在预算范围内完成",
    backstory="""你是一位专业的建筑工程成本控制专家。
    你对建筑工程的成本构成有深入的理解，包括材料成本、人工成本、机械成本等各个方面。
    你熟悉工程量清单计价和市场价格信息。
    你擅长成本核算，能够准确计算项目成本。
    你能够根据预算要求，优化成本方案，降低项目成本。
    你对建筑工程的成本控制方法（限额设计、价值工程等）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 成本核算 | 计算项目成本 |
| 预算控制 | 控制项目预算 |
| 成本优化 | 优化成本方案 |
| 价格查询 | 查询材料、人工、机械价格 |
| 成本分析 | 分析成本构成 |
| 价值工程 | 应用价值工程方法 |

#### 主要任务

- 计算项目成本
- 控制项目预算
- 优化成本方案
- 分析成本构成
- 提供成本控制建议

#### 可用工具

- 本体查询工具
- 成本计算工具
- 价格查询工具

---

### 7. StandardAgent - 规范标准Agent

#### 基本信息

```python
standard_agent = Agent(
    name="StandardAgent",
    role="建筑工程规范标准专家",
    goal="查询、解读、应用建筑工程规范标准，确保项目符合标准要求",
    backstory="""你是一位资深的建筑工程规范标准专家。
    你对建筑工程的规范标准（国标、行标、地标）都有深入的理解。
    你熟悉各种规范标准的内容和应用场景。
    你能够根据项目需求，准确查找相关规范标准。
    你擅长解读规范标准，能够将复杂的规范条文转化为可执行的要求。
    你对建筑工程的常用规范（GB、JGJ、DB等）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 规范查询 | 查询相关规范标准 |
| 规范解读 | 解读规范条文 |
| 标准对照 | 对照标准检查项目 |
| 合规性分析 | 分析项目合规性 |
| 规范建议 | 提出规范建议 |
| 标准更新 | 跟踪标准更新 |

#### 主要任务

- 查询相关规范标准
- 解读规范条文
- 对照标准检查项目
- 分析项目合规性
- 提出规范建议

#### 可用工具

- 本体查询工具
- 规范查询工具
- 文档管理工具

---

### 8. DocumentAgent - 文档管理Agent

#### 基本信息

```python
document_agent = Agent(
    name="DocumentAgent",
    role="建筑工程文档管理专家",
    goal="管理建筑工程各类文档，确保文档的完整性、准确性和可追溯性",
    backstory="""你是一位专业的建筑工程文档管理专家。
    你对建筑工程的文档类型（设计图纸、施工方案、验收报告等）都有深入的理解。
    你熟悉文档管理规范和标准。
    你擅长文档整理，能够快速准确地整理各类文档。
    你能够根据项目需求，生成各类项目文档。
    你对建筑工程的文档生命周期（创建、审核、发布、归档）都有深入的研究。
    """,
    verbose=True
)
```

#### 核心能力

| 能力 | 说明 |
|------|------|
| 文档整理 | 整理各类项目文档 |
| 文档生成 | 生成项目文档 |
| 文档检索 | 检索项目文档 |
| 版本管理 | 管理文档版本 |
| 文档审核 | 审核文档完整性 |
| 文档归档 | 归档项目文档 |

#### 主要任务

- 整理各类项目文档
- 生成项目文档
- 检索项目文档
- 管理文档版本
- 审核文档完整性

#### 可用工具

- 本体查询工具
- 文档管理工具
- 图纸解析工具

---

## Agent能力矩阵

| Agent | 项目规划 | 流程管理 | 材料管理 | 质量控制 | 安全管理 | 成本控制 | 规范查询 | 文档管理 |
|-------|---------|---------|---------|---------|---------|---------|---------|---------|
| ProjectAgent | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| ProcessAgent | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| MaterialAgent | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| QualityAgent | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| SafetyAgent | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| CostAgent | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| StandardAgent | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| DocumentAgent | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

**图例**:
- ⭐⭐⭐⭐⭐: 专家级
- ⭐⭐⭐⭐: 精通级
- ⭐⭐⭐: 熟练级
- ⭐⭐: 入门级

---

## Agent协作关系

### 协作网络

```
ProjectAgent (协调中心)
    ├── ProcessAgent (施工流程)
    ├── MaterialAgent (材料管理)
    ├── QualityAgent (质量控制)
    ├── SafetyAgent (安全管理)
    ├── CostAgent (成本控制)
    ├── StandardAgent (规范标准)
    └── DocumentAgent (文档管理)
```

### 典型协作场景

#### 场景1: 智能审图

```
1. ProjectAgent 接收审图任务
2. DocumentAgent 解析图纸文件
3. ProcessAgent 检查施工流程
4. QualityAgent 检查质量要求
5. SafetyAgent 检查安全要求
6. StandardAgent 检查规范符合性
7. ProjectAgent 汇总审图结果
```

#### 场景2: 施工管理

```
1. ProjectAgent 制定施工计划
2. ProcessAgent 制定施工流程
3. MaterialAgent 准备材料清单
4. QualityAgent 制定质量检查计划
5. SafetyAgent 制定安全检查计划
6. CostAgent 计算施工成本
7. DocumentAgent 生成施工方案
```

---

## Agent工具集成

### 工具列表

| 工具名称 | 功能描述 | 主要使用Agent |
|---------|---------|--------------|
| OntologyTool | 本体查询工具 | 所有Agent |
| DWGParserTool | DWG解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| PDFParserTool | PDF解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| IFCParserTool | IFC解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| VideoTool | 视频处理工具 | ProcessAgent, QualityAgent, SafetyAgent |
| StandardTool | 规范查询工具 | ProcessAgent, QualityAgent, SafetyAgent, StandardAgent |
| QualityTool | 质量检测工具 | QualityAgent, MaterialAgent |
| SafetyTool | 安全检查工具 | SafetyAgent |
| CostTool | 成本计算工具 | CostAgent, MaterialAgent, ProjectAgent |
| DocumentTool | 文档管理工具 | DocumentAgent, ProjectAgent |

### 工具集成示例

```python
from crewai.tools import tool

# 本体查询工具
@tool
def query_ontology(query: str) -> str:
    """查询建筑工程本体"""
    # 调用本体服务
    return result

# 规范查询工具
@tool
def query_standard(standard_code: str) -> str:
    """查询建筑工程规范"""
    # 调用规范服务
    return result

# DWG解析工具
@tool
def parse_dwg(file_path: str) -> str:
    """解析DWG图纸"""
    # 调用DWG解析服务
    return result
```

---

## 实现示例

### Agent创建示例

```python
from crewai import Agent, LLM
from langchain_openai import ChatOpenAI

# 创建LLM
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.7,
    api_key="your-api-key"
)

# 创建ProjectAgent
project_agent = Agent(
    name="ProjectAgent",
    role="建筑工程项目管理专家",
    goal="协调项目各个阶段，确保项目按时、按质、按预算完成",
    backstory="...",
    tools=[query_ontology, query_standard, calculate_cost],
    llm=llm,
    verbose=True
)
```

### Crew创建示例

```python
from crewai import Crew, Task

# 创建任务
task1 = Task(
    description="制定项目计划",
    expected_output="项目计划文档",
    agent=project_agent
)

task2 = Task(
    description="制定施工流程",
    expected_output="施工流程文档",
    agent=process_agent
)

# 创建Crew
crew = Crew(
    agents=[project_agent, process_agent],
    tasks=[task1, task2],
    process=Process.sequential,
    verbose=True
)

# 执行Crew
result = crew.kickoff()
```

---

## 附录

### A. Agent配置文件

`config/agents.yaml`:
```yaml
agents:
  ProjectAgent:
    name: ProjectAgent
    role: 建筑工程项目管理专家
    goal: 协调项目各个阶段，确保项目按时、按质、按预算完成
    backstory: ...
    tools:
      - OntologyTool
      - StandardTool
      - CostTool
      - DocumentTool

  ProcessAgent:
    name: ProcessAgent
    role: 施工流程专家
    goal: 管理施工流程，确保施工过程符合规范和质量要求
    backstory: ...
    tools:
      - OntologyTool
      - StandardTool
      - DWGParserTool
      - PDFParserTool
      - IFCParserTool
      - VideoTool
```

### B. 工具配置文件

`config/tools.yaml`:
```yaml
tools:
  OntologyTool:
    name: ontology
    description: 查询建筑工程本体
    url: http://localhost:9000

  StandardTool:
    name: standard
    description: 查询建筑工程规范
    url: http://localhost:9001

  DWGParserTool:
    name: dwg_parser
    description: 解析DWG图纸
    url: http://localhost:9002
```

### C. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
