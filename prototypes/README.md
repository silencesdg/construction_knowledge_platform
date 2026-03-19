# 🔧 MCP工具原型实现

## 概述

本目录包含建筑工程知识底座MCP工具的原型实现代码。

## 当前原型

### 1. Term Query MCP Tool (`term_query_mcp.py`)

**功能**:
- 查询术语详情
- 查询术语层次结构
- 查询关联术语（构件、材料、规范、设备）
- 搜索术语

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 2. Standard Query MCP Tool (`standard_query_mcp.py`)

**功能**:
- 查询规范详情
- 搜索规范（支持中文）
- 查询规范条款
- 按分类浏览规范

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 3. Material Query MCP Tool (`material_query_mcp.py`)

**功能**:
- 查询材料详情
- 搜索材料（支持中文）
- 按类型查询材料
- 按性能参数查询材料

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 4. Process Analysis MCP Tool (`process_analysis_mcp.py`)

**功能**:
- 分析流程流转路径
- 分析流程所需构件
- 分析流程所需材料
- 分析流程遵循规范
- 综合流程分析

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 5. Conflict Analysis MCP Tool (`conflict_analysis_mcp.py`)

**功能**:
- 分析规范冲突
- 分析材料冲突
- 分析流程冲突
- 分析顺序冲突
- 综合冲突分析

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 6. File Processing MCP Tool (`file_processing_mcp.py`)

**功能**:
- 解析文件（DWG/PDF/IFC）
- 提取数据（构件、材料、规范）
- 验证文件（错误和警告）
- 转换文件（格式转换）
- 索引文件（实体和关系）

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 7. Report Generation MCP Tool (`report_generation_mcp.py`)

**功能**:
- 生成项目摘要报告
- 生成流程报告
- 生成材料报告
- 生成规范报告
- 生成冲突报告
- 生成综合报告

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 8. Component Query MCP Tool (`component_query_mcp.py`)

**功能**:
- 查询构件详情
- 搜索构件（支持中文）
- 按类别查询构件
- 查询关联流程
- 查询关联材料
- 查询关联规范

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 9. Device Query MCP Tool (`device_query_mcp.py`)

**功能**:
- 查询设备详情
- 搜索设备（支持中文）
- 按类别查询设备
- 查询关联流程
- 查询设备规格
- 查询维护周期

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

### 10. Standard Clause Query MCP Tool (`standard_clause_query_mcp.py`)

**功能**:
- 查询规范条款详情
- 搜索规范条款（支持中文）
- 按规范ID查询条款
- 按条款类型查询
- 查询条款要求
- 查询验收标准

**版本**: 0.1.0

**实现状态**: ✅ 原型完成

---

## 快速开始

### 环境要求

- Python 3.8+
- 无需额外依赖（使用标准库）

### 运行测试

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/prototypes
python term_query_mcp.py
```

### 测试输出

```
============================================================
Testing Term Query MCP Tool
============================================================

[Test 1] Query term detail: con-skos:ConcretePouring
Success: True
Pref Label: 混凝土浇筑
Definition: 将混凝土浇筑到模板中，形成混凝土结构的过程
Required Components: ['钢筋', '模板']
Required Materials: ['混凝土']
Followed Standards: ['混凝土结构工程施工质量验收规范']

[Test 2] Search terms: 混凝土
Success: True
Total: 2
  - 混凝土浇筑 (Process)
  - 混凝土 (Material)

[Test 3] Query related components: con-skos:ConcretePouring
Success: True
  - 钢筋 (Component)
  - 模板 (Component)

[Test 4] Query related materials: con-skos:ConcretePouring
Success: True
  - 混凝土 (Material)

[Test 5] Query followed standards: con-skos:ConcretePouring
Success: True
  - 混凝土结构工程施工质量验收规范 (GB50204)

============================================================
All tests completed!
============================================================
```

---

### Standard Query MCP Tool 测试输出

```
============================================================
Testing Standard Query MCP Tool
============================================================

[Test 1] Query standard detail: con:GB50204
Success: True
Standard Name: 混凝土结构工程施工质量验收规范
Standard Number: GB50204-2015
Category: GB
Clauses: 4
  - 4.1: 模板工程
  - 4.2: 钢筋工程
  - 7.1: 一般规定
  - 7.2: 原材料

[Test 2] Search standards: 混凝土
Success: True
Total: 3
  - GB50204-2015: 混凝土结构工程施工质量验收规范
  - JGJ55-2011: 普通混凝土配合比设计规程
  - GB50010-2010: 混凝土结构设计规范

[Test 3] Query clause: con:GB50204:4.1
Success: True
Standard: GB50204-2015
Clause: 4.1 - 模板工程
Content: 模板及其支架应根据工程结构形式、荷载大小、地基土类别...

[Test 4] Browse category: GB
Success: True
Total: 2
  - GB50204-2015: 混凝土结构工程施工质量验收规范
  - GB50010-2010: 混凝土结构设计规范

[Test 5] Browse category: JGJ
Success: True
Total: 1
  - JGJ55-2011: 普通混凝土配合比设计规程

============================================================
All tests completed!
============================================================
```

---

### Material Query MCP Tool 测试输出

```
============================================================
Testing Material Query MCP Tool
============================================================

[Test 1] Query material detail: mat:C30_Concrete
Success: True
Material Name: C30混凝土
Material Type: concrete
Description: 强度等级为C30的混凝土，适用于一般钢筋混凝土结构
Properties: {'compressive_strength': '30', 'unit': 'MPa', 'density': '2400', 'water_cement_ratio': '0.55'}
Standards: ['GB/T 50081', 'GB 50204']
Applications: ['梁板柱结构', '基础', '楼板']

[Test 2] Search materials: 混凝土
Success: True
Total: 3
  - C30混凝土 (concrete)
  - C40混凝土 (concrete)
  - HRB400钢筋 (steel)

[Test 3] Query materials by type: steel
Success: True
Total: 2
  - HRB400钢筋
  - HRB500钢筋

[Test 4] Query materials by property: compressive_strength=40
Success: True
Total: 1
  - C40混凝土 (strength: 40 MPa)

[Test 5] Search materials for application: 钢筋混凝土
Success: True
Total: 3
  - C30混凝土 - 强度等级为C30的混凝土，适用于一般钢筋混凝土结构...
  - C40混凝土 - 强度等级为C40的混凝土，适用于重要钢筋混凝土结构...
  - HRB400钢筋 - 屈服强度标准值为400MPa的热轧带肋钢筋...

============================================================
All tests completed!
============================================================
```

---

### Process Analysis MCP Tool 测试输出

```
============================================================
Testing Process Analysis MCP Tool
============================================================

[Test 1] Analyze process flow: Survey -> ConcretePouring
Success: True
Total Processes: 4
Process Flow:
  1. 测量放样: 确定建筑物各部分的位置、标高和尺寸...
  2. 钢筋绑扎: 按设计要求绑扎钢筋骨架...
  3. 模板支设: 安装和固定模板系统...
  4. 混凝土浇筑: 将混凝土浇筑到模板中，形成混凝土结构...

[Test 2] Analyze components: ReinforcementBinding
Success: True
Process: 钢筋绑扎
Total Components: 1
  - 钢筋 (Component)

[Test 3] Analyze materials: ConcretePouring
Success: True
Process: 混凝土浇筑
Total Materials: 1
  - 混凝土 (Material)

[Test 4] Analyze standards: FormworkInstallation
Success: True
Process: 模板支设
Total Standards: 1
  - GB50204-2015: 混凝土结构工程施工质量验收规范

[Test 5] Comprehensive analysis: ConcreteCuring
Success: True
Process: 养护
Description: 对混凝土进行养护，保证其强度增长
Sequence: 5
Predecessors: ['con-skos:ConcretePouring']
Successors: []
Total Components: 0
Total Materials: 2
Total Standards: 1
Materials: ['养护用水', '养护材料']

============================================================
All tests completed!
============================================================
```

---

## API使用示例

### 查询术语详情

```python
from term_query_mcp import TermQueryMCP, MockKnowledgeBase
import asyncio

async def example_term_detail():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = TermQueryMCP(kb)
    
    # 查询术语详情
    result = await mcp.execute(
        query_type="term_detail",
        term_id="con-skos:ConcretePouring"
    )
    
    print(result)
```

### 搜索术语

```python
async def example_search():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = TermQueryMCP(kb)
    
    # 搜索术语
    result = await mcp.execute(
        query_type="search",
        keyword="混凝土",
        limit=10
    )
    
    print(result)
```

### 查询关联术语

```python
async def example_related():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = TermQueryMCP(kb)
    
    # 查询所需构件
    result = await mcp.execute(
        query_type="related",
        term_id="con-skos:ConcretePouring",
        relation_type="requiresComponent"
    )
    
    print(result)
```

---

### 查询规范详情

```python
from standard_query_mcp import StandardQueryMCP, MockKnowledgeBase
import asyncio

async def example_standard_detail():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = StandardQueryMCP(kb)
    
    # 查询规范详情
    result = await mcp.execute(
        query_type="standard_detail",
        standard_id="con:GB50204"
    )
    
    print(result)
```

### 搜索规范

```python
async def example_standard_search():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = StandardQueryMCP(kb)
    
    # 搜索规范
    result = await mcp.execute(
        query_type="standard_search",
        keyword="混凝土",
        limit=10
    )
    
    print(result)
```

### 查询规范条款

```python
async def example_clause_query():
    # 初始化
    kb = MockKnowledgeBase()
    mcp = StandardQueryMCP(kb)
    
    # 查询条款
    result = await mcp.execute(
        query_type="clause_query",
        standard_id="con:GB50204",
        clause_number="4.1"
    )
    
    print(result)
```

---

## Material Query MCP Tool 数据模型

### Material (材料)

```python
@dataclass
class Material:
    material_id: str               # 材料ID
    material_name: str             # 材料名称
    material_type: str             # 材料类型
    description: str               # 描述
    properties: Dict[str, Any]     # 性能参数
    standards: List[str]            # 执行标准
    applications: List[str]        # 应用场景
```

---

## Material Query MCP Tool 查询类型

### material_detail
查询材料详情，包括基本信息、性能参数、执行标准、应用场景。

**参数**:
- `query_type`: "material_detail"
- `material_id`: 材料ID

**返回**:
- `material_id`: 材料ID
- `material_name`: 材料名称
- `material_type`: 材料类型
- `description`: 描述
- `properties`: 性能参数
- `standards`: 执行标准
- `applications`: 应用场景

### material_search
搜索材料。

**参数**:
- `query_type`: "material_search"
- `keyword`: 搜索关键词
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `keyword`: 搜索关键词
- `limit`: 最大结果数
- `total`: 总数
- `materials`: 材料列表

### material_by_type
按类型查询材料。

**参数**:
- `query_type`: "material_by_type"
- `material_type`: 材料类型（concrete/steel/wood/brick/glass/coating/insulation/waterproof）
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `material_type`: 材料类型
- `limit`: 最大结果数
- `total`: 总数
- `materials`: 材料列表

### material_by_property
按性能参数查询材料。

**参数**:
- `query_type`: "material_by_property"
- `property_name`: 性能参数名称
- `property_value`: 性能参数值
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `property_name`: 性能参数名称
- `property_value`: 性能参数值
- `limit`: 最大结果数
- `total`: 总数
- `materials`: 材料列表

---

## Standard Query MCP Tool 数据模型

### Standard (规范)

```python
@dataclass
class Standard:
    standard_id: str               # 规范ID
    standard_name: str             # 规范名称
    standard_number: str           # 规范编号
    standard_category: str         # 规范分类（GB/JGJ/CJJ等）
    issue_date: Optional[datetime]  # 发布日期
    implement_date: Optional[datetime]  # 实施日期
    status: str                    # 状态（current/obsolete）
    clauses: Optional[List[Clause]]  # 条款列表
```

### Clause (条款)

```python
@dataclass
class Clause:
    clause_number: str               # 条款编号
    clause_title: str               # 条款标题
    clause_content: str             # 条款内容
```

---

## Standard Query MCP Tool 查询类型

### standard_detail
查询规范详情，包括基本信息和条款。

**参数**:
- `query_type`: "standard_detail"
- `standard_id`: 规范ID

**返回**:
- `standard_id`: 规范ID
- `standard_name`: 规范名称
- `standard_number`: 规范编号
- `standard_category`: 规范分类
- `issue_date`: 发布日期
- `implement_date`: 实施日期
- `status`: 状态
- `clauses`: 条款列表

### standard_search
搜索规范。

**参数**:
- `query_type`: "standard_search"
- `keyword`: 搜索关键词
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `keyword`: 搜索关键词
- `limit`: 最大结果数
- `total`: 总数
- `standards`: 规范列表

### clause_query
查询规范条款。

**参数**:
- `query_type`: "clause_query"
- `standard_id`: 规范ID
- `clause_number`: 条款编号

**返回**:
- `standard_id`: 规范ID
- `standard_name`: 规范名称
- `standard_number`: 规范编号
- `clause_number`: 条款编号
- `clause_title`: 条款标题
- `clause_content`: 条款内容

### category_browse
按分类浏览规范。

**参数**:
- `query_type`: "category_browse"
- `standard_category`: 规范分类（GB/JGJ/CJJ/GB-T/JG-T）
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `standard_category`: 规范分类
- `limit`: 最大结果数
- `total`: 总数
- `standards`: 规范列表

---

## 数据模型

### Term (术语)

```python
@dataclass
class Term:
    term_id: str                    # 术语ID
    pref_label: str                 # 首选标签
    alt_labels: List[str]           # 备选标签
    definition: str                 # 定义
    term_type: str                  # 术语类型
    work_flow: Optional[str]        # 工作流程
    construction_standard: Optional[str]  # 建筑规范
```

### Component (构件)

```python
@dataclass
class Component:
    component_id: str               # 构件ID
    component_name: str             # 构件名称
    component_type: str             # 构件类型
```

### Material (材料)

```python
@dataclass
class Material:
    material_id: str               # 材料ID
    material_name: str             # 材料名称
    material_type: str             # 材料类型
```

### Standard (规范)

```python
@dataclass
class Standard:
    standard_id: str               # 规范ID
    standard_name: str             # 规范名称
    standard_number: str           # 规范编号
```

---

## 查询类型

### term_detail
查询术语详情，包括基本信息、层次关系、关联关系。

**参数**:
- `query_type`: "term_detail"
- `term_id`: 术语ID

**返回**:
- `term_id`: 术语ID
- `pref_label`: 首选标签
- `alt_labels`: 备选标签
- `definition`: 定义
- `term_type`: 术语类型
- `work_flow`: 工作流程（如果有）
- `construction_standard`: 建筑规范（如果有）
- `required_components`: 所需构件列表
- `required_materials`: 所需材料列表
- `followed_standards`: 遵循规范列表

### hierarchy
查询术语层次结构。

**参数**:
- `query_type`: "hierarchy"
- `term_id`: 术语ID
- `max_depth`: 最大深度（可选，默认3）

**返回**:
- `term_id`: 术语ID
- `pref_label`: 首选标签
- `max_depth`: 最大深度
- `broader_terms`: 上级术语列表
- `narrower_terms`: 下级术语列表

### related
查询关联术语。

**参数**:
- `query_type`: "related"
- `term_id`: 术语ID
- `relation_type`: 关系类型

**关系类型**:
- `broader`: 上级术语
- `narrower`: 下级术语
- `related`: 相关术语
- `requiresComponent`: 所需构件
- `requiresMaterial`: 所需材料
- `followsStandard`: 遵循规范
- `requiresEquipment`: 所需设备

**返回**:
- `term_id`: 术语ID
- `relation_type`: 关系类型
- `related_terms`: 关联术语列表

### search
搜索术语。

**参数**:
- `query_type`: "search"
- `keyword`: 搜索关键词
- `limit`: 最大结果数（可选，默认20）

**返回**:
- `keyword`: 搜索关键词
- `limit`: 最大结果数
- `total`: 总数
- `terms`: 术语列表

---

## 待办事项

### Phase 1: 原型完善
- [ ] 扩展测试用例
- [ ] 增加更多示例术语
- [ ] 完善错误处理
- [ ] 添加日志记录

### Phase 2: 真实知识库集成
- [ ] 集成真实的RDF知识库
- [ ] 实现SPARQL查询
- [ ] 连接图数据库（Jena Fuseki）
- [ ] 性能优化

### Phase 3: 其他MCP工具
- [ ] Standard Query MCP
- [ ] Material Query MCP
- [ ] Process Analysis MCP
- [ ] Conflict Analysis MCP

---

## 技术栈

- **语言**: Python 3.8+
- **框架**: 无框架（纯Python）
- **数据存储**: 内存（Mock知识库）
- **未来**: PostgreSQL + Jena Fuseki

---

## 文件结构

```
prototypes/
├── term_query_mcp.py           # Term Query MCP Tool原型
├── README.md                   # 本文档
├── tests/                      # 测试目录（待创建）
│   ├── test_term_query.py
│   └── test_standard_query.py
└── data/                       # 数据目录（待创建）
    ├── sample_terms.json
    └── sample_standards.json
```

---

## 贡献指南

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 许可证

本项目采用 MIT 许可证 - 详见 LICENSE 文件

---

**作者**: 三德子 🐈
**最后更新**: 2026-03-14
**版本**: 0.1.0
