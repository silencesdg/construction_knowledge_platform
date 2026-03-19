# IFC模型解析器设计文档

**版本**: v1.0
**创建日期**: 2026-03-14
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [概述](#概述)
2. [IFC标准分析](#IFC标准分析)
3. [技术栈选择](#技术栈选择)
4. [架构设计](#架构设计)
5. [核心组件](#核心组件)
6. [构件类型映射](#构件类型映射)
7. [属性提取](#属性提取)
8. [几何提取](#几何提取)
9. [本体映射](#本体映射)
10. [部署方案](#部署方案)
11. [测试计划](#测试计划)

---

## 概述

### 目标

IFC模型解析器用于解析IFC（Industry Foundation Classes）格式的BIM模型，提取其中的构件信息（如柱、梁、板、墙等）、材料信息、属性信息和几何信息，并将其映射到建筑工程知识本体。

### 功能特性

- ✅ IFC文件验证（格式、版本、完整性）
- ✅ 项目元数据提取（项目信息、作者、应用、单位）
- ✅ 构件提取（柱、梁、板、墙、门、窗、楼梯、屋顶等）
- ✅ 材料提取（材料名称、描述）
- ✅ 属性提取（标准属性、自定义属性）
- ✅ 几何提取（位置、形状、边界）
- ✅ 关系提取（空间包含、材料关联）
- ✅ 本体映射（输出Turtle/JSON-LD格式）

### 性能指标

- 解析速度: 50MB IFC文件 < 10秒
- 构件提取准确率: > 95%
- 属性提取准确率: > 90%
- 支持版本: IFC 2x3, IFC 4, IFC 4.3
- 支持构件类型: 8+种

---

## IFC标准分析

### IFC标准概述

| 项目 | 说明 |
|------|------|
| 全称 | Industry Foundation Classes |
| 标准 | ISO 16739:2013 |
| 版本 | IFC 2x3, IFC 4, IFC 4.3 |
| 用途 | BIM模型数据交换标准 |
| 格式 | STEP文件（.ifc, .ifcXML, .ifcZIP） |

### IFC数据模型特点

- 面向对象的数据模型
- 包含建筑构件、材料、属性、关系等信息
- 支持复杂的三维几何
- 标准化的构件类型和属性

### IFC4主要实体类别

#### 1. IfcRoot: 所有IFC实体的基类

```
IfcRoot
├── IfcObjectDefinition
│   ├── IfcObject
│   │   ├── IfcBuildingElement
│   │   │   ├── IfcColumn (柱)
│   │   │   ├── IfcBeam (梁)
│   │   │   ├── IfcSlab (板)
│   │   │   ├── IfcWall (墙)
│   │   │   ├── IfcDoor (门)
│   │   │   ├── IfcWindow (窗)
│   │   │   ├── IfcStair (楼梯)
│   │   │   └── IfcRoof (屋顶)
│   │   └── IfcElement
│   └── IfcTypeObject
│       └── IfcBuildingElementType
├── IfcRelationship
│   ├── IfcRelAggregates (聚合关系)
│   ├── IfcRelContainedInSpatialStructure (空间包含关系)
│   └── IfcRelAssociatesMaterial (材料关联关系)
└── IfcPropertyDefinition
    ├── IfcPropertySet
    │   ├── IfcPropertySingleValue (单值属性)
    │   └── IfcPropertyListValue (列表属性)
    └── IfcPropertySetDefinition
```

#### 2. IfcBuildingElement: 建筑构件

| IFC类型 | 中文 | 说明 |
|---------|------|------|
| IfcColumn | 柱 | 垂直承重构件 |
| IfcBeam | 梁 | 水平承重构件 |
| IfcSlab | 板 | 平面构件（楼板、屋面板） |
| IfcWall | 墙 | 垂直围护或分隔构件 |
| IfcDoor | 门 | 出入口构件 |
| IfcWindow | 窗 | 采光构件 |
| IfcStair | 楼梯 | 垂直交通构件 |
| IfcRoof | 屋顶 | 建筑顶部构件 |

#### 3. IfcPropertySet: 属性集

- **IfcPropertySingleValue**: 单值属性（如高度、宽度、材料）
- **IfcPropertyListValue**: 列表属性（如多行材料列表）
- **IfcPropertyBoundedValue**: 有界值（如范围值）
- **IfcPropertyEnumeratedValue**: 枚举值

#### 4. IfcRelationship: 关系

- **IfcRelAggregates**: 聚合关系（如建筑包含楼层）
- **IfcRelContainedInSpatialStructure**: 空间包含关系（如构件在楼层中）
- **IfcRelAssociatesMaterial**: 材料关联关系（如构件使用某种材料）

---

## 技术栈选择

### 开源库对比

| 库名 | 语言 | 特点 | 优势 | 劣势 | 推荐度 |
|------|------|------|------|------|--------|
| **IfcOpenShell** | C++/Python | IFC解析库 | 完整支持IFC4, 文档丰富 | 依赖多，安装复杂 | ⭐⭐⭐⭐⭐ |
| IfcPython | Python | IFC解析 | 纯Python | 功能有限 | ⭐⭐⭐ |
| BlenderBIM | Python | IFC工具 | 可视化支持 | 依赖Blender | ⭐⭐⭐ |

### 推荐方案

**IfcOpenShell (Python绑定)**

**理由**:
1. IfcOpenShell是工业级IFC解析库，完整支持IFC 2x3/IFC 4/IFC 4.3
2. 提供Python绑定，易于集成
3. 提供几何提取、属性提取等完整功能
4. 社区活跃，文档丰富

**技术栈**:
- IFC解析: IfcOpenShell 0.7+
- 几何处理: IfcOpenShell (内置)
- 属性提取: IfcOpenShell (内置)
- 本体映射: RDFlib 6.0+
- Web框架: FastAPI (提供REST API)

---

## 架构设计

### 系统架构图

```
┌─────────────────────────────────────────────────┐
│              IFC模型解析器                        │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  文件验证层   │       │  IFC解析层   │       │
│  │  - 检查IFC   │──────▶│  - IfcOpenShell │   │
│  │  - 检查版本  │       │  - 文件加载  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  元数据提取   │◀─────│  结构解析层   │       │
│  │  - 项目信息  │       │  - 构件树构建│       │
│  │  - 单位系统  │       │  - 关系提取  │       │
│  └──────────────┘       └──────────────┘       │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  构件提取层   │                               │
│  │  - 构件遍历  │                               │
│  │  - 类型识别  │                               │
│  │  - 过滤筛选  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  属性提取层   │                               │
│  │  - 标准属性  │                               │
│  │  - 自定义属性│                               │
│  │  - 材料属性  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  几何提取层   │                               │
│  │  - 位置提取  │                               │
│  │  - 形状提取  │                               │
│  │  - 边界提取  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  本体映射层   │                               │
│  │  - 类型映射  │                               │
│  │  - 属性映射  │                               │
│  │  - 几何映射  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  输出层      │                               │
│  │  - Turtle   │                               │
│  │  - JSON-LD  │                               │
│  │  - IFCAgent │                               │
│  └──────────────┘                               │
│                                                 │
└─────────────────────────────────────────────────┘
```

### 数据流向图

```
IFC文件
  │
  ├─▶ 文件验证 ──▶ [无效] ──▶ 返回错误
  │
  └─▶ [有效]
       │
       ├─▶ 加载IFC文件
       │
       └─▶ 解析结构
            │
            ├─▶ 提取元数据
            │   ├─▶ 项目信息
            │   ├─▶ 作者信息
            │   └─▶ 单位系统
            │
            ├─▶ 提取构件
            │   ├─▶ 遍历构件类型
            │   ├─▶ 提取属性
            │   └─▶ 提取几何
            │
            ├─▶ 提取材料
            │
            └─▶ 提取关系
                 │
                 ├─▶ 本体映射
                 │
                 └─▶ 输出 (Turtle/JSON-LD)
```

---

## 核心组件

### 1. IFCValidator（文件验证）

**功能**:
- 检查IFC文件是否存在
- 检查文件扩展名
- 检查IFC模式（IFC 2x3, IFC 4, IFC 4.3）
- 提取项目元数据

**接口**:
```python
class IFCValidator:
    def __init__(self, valid_schemas: List[str])
    def validate(self, file_path: str) -> Dict[str, Any]
    def _get_metadata(self, ifc_file) -> Dict[str, Any]
```

**实现要点**:
- 使用IfcOpenShell的`open()`方法加载文件
- 检查`schema`属性获取IFC模式
- 异常处理：文件损坏、格式错误、版本不支持

---

### 2. IFCParser（IFC解析）

**功能**:
- 解析IFC文件
- 提取构件信息
- 提取材料信息
- 提取关系信息
- 提取项目元数据

**接口**:
```python
class IFCParser:
    def __init__(self)
    def parse(self, ifc_path: str) -> Dict[str, Any]
    def _extract_metadata(self, ifc_file) -> Dict[str, Any]
    def _extract_components(self, ifc_file) -> List[Dict[str, Any]]
    def _extract_properties(self, element) -> Dict[str, Any]
    def _extract_geometry(self, element) -> Dict[str, Any]
    def _extract_materials(self, ifc_file) -> List[Dict[str, Any]]
    def _extract_relationships(self, ifc_file) -> List[Dict[str, Any]]
```

**构件数据格式**:
```python
{
    'ifc_type': 'IfcColumn',  # IFC类型
    'global_id': '2hW3z9Xr9AqhZl8Z0m0j5X',  # 全局ID
    'name': 'C1',  # 名称
    'description': '柱1',  # 描述
    'properties': {  # 属性
        'Height': 3000.0,
        'Width': 300.0,
        'Depth': 300.0
    },
    'geometry': {  # 几何信息
        'location': {
            'x': 1000.0,
            'y': 2000.0,
            'z': 0.0
        },
        'shape': '...',
        'boundary': '...'
    },
    'material': 'C30'  # 材料
}
```

---

### 3. ComponentTypeMapper（构件类型映射）

**功能**:
- 将IFC构件类型映射到本体类型
- 支持自定义映射规则

**接口**:
```python
class ComponentTypeMapper:
    def __init__(self)
    def map_to_ontology(self, ifc_type: str) -> Optional[str]
    def set_mapping(self, mapping: Dict[str, str])
```

**类型映射表**:
```python
{
    'IfcColumn': 'con-skos:Column',
    'IfcBeam': 'con-skos:Beam',
    'IfcSlab': 'con-skos:Slab',
    'IfcWall': 'con-skos:Wall',
    'IfcDoor': 'con-skos:Door',
    'IfcWindow': 'con-skos:Window',
    'IfcStair': 'con-skos:Stair',
    'IfcRoof': 'con-skos:Roof'
}
```

---

### 4. IFCOntologyMapper（本体映射）

**功能**:
- 将IFC数据映射到本体
- 生成Turtle/JSON-LD格式输出
- 建立构件、材料、关系之间的映射

**接口**:
```python
class IFCOntologyMapper:
    def __init__(self, ontology_graph: Graph)
    def map_to_ontology(self, ifc_data: Dict[str, Any]) -> List[str]
    def _map_component(self, component: Dict[str, Any]) -> str
    def _map_material(self, material: Dict[str, Any]) -> str
    def _map_relationship(self, relationship: Dict[str, Any])
    def save_turtle(self, output_path: str)
    def save_jsonld(self, output_path: str)
```

**输出示例（Turtle）**:
```turtle
@prefix con: <http://example.org/ontology/construction#> .
@prefix con-skos: <http://example.org/ontology/construction/skos#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

con:2hW3z9Xr9AqhZl8Z0m0j5X a con-skos:Column ;
    con:name "C1" ;
    con:Height "3000.0"^^xsd:decimal ;
    con:Width "300.0"^^xsd:decimal ;
    con:Depth "300.0"^^xsd:decimal ;
    con:hasPoint "POINT(1000.0 2000.0 0.0)" ;
    con:hasMaterial con:material_C30 .

con:material_C30 a con-skos:Material ;
    con:name "C30" .
```

---

## 构件类型映射

### 完整映射表

| IFC类型 | 本体类型 | 中文 | 说明 |
|---------|---------|------|------|
| IfcColumn | con-skos:Column | 柱 | 垂直承重构件 |
| IfcBeam | con-skos:Beam | 梁 | 水平承重构件 |
| IfcSlab | con-skos:Slab | 板 | 平面构件 |
| IfcWall | con-skos:Wall | 墙 | 垂直围护或分隔构件 |
| IfcDoor | con-skos:Door | 门 | 出入口构件 |
| IfcWindow | con-skos:Window | 窗 | 采光构件 |
| IfcStair | con-skos:Stair | 楼梯 | 垂直交通构件 |
| IfcRoof | con-skos:Roof | 屋顶 | 建筑顶部构件 |

### 子类型映射

| IFC子类型 | 本体类型 | 说明 |
|----------|---------|------|
| IfcWallStandardCase | con-skos:Wall | 标准墙 |
| IfcCurtainWall | con-skos:CurtainWall | 幕墙 |
| IfcSlabElementedCase | con-skos:Slab | 分隔板 |
| IfcColumnStandardCase | con-skos:Column | 标准柱 |

---

## 属性提取

### 标准属性

IFC构件的标准属性包括：

| 属性名 | IFC属性 | 数据类型 |
|--------|---------|----------|
| 名称 | Name | String |
| 描述 | Description | String |
| 高度 | Height | Length |
| 宽度 | Width | Length |
| 深度 | Depth | Length |
| 面积 | Area | Area |
| 体积 | Volume | Volume |
| 材料标识 | MaterialLabel | String |
| 防火等级 | FireRating | String |

### 自定义属性

通过`IfcPropertySet`定义的自定义属性：

```python
# 提取自定义属性
for prop_set in element.IsDefinedBy:
    if hasattr(prop_set, 'RelatingPropertyDefinition'):
        prop_def = prop_set.RelatingPropertyDefinition

        # 单值属性
        if hasattr(prop_def, 'HasProperties'):
            for prop in prop_def.HasProperties:
                prop_name = prop.Name
                prop_value = prop.NominalValue.wrappedValue
                # 存储到字典
                properties[prop_name] = prop_value
```

### 材料属性

通过`IfcRelAssociatesMaterial`关联的材料属性：

```python
# 提取材料关联
for rel in ifc_file.by_type('IfcRelAssociatesMaterial'):
    material = rel.RelatingMaterial
    material_name = material.Name
    # 将材料关联到构件
```

---

## 几何提取

### 位置提取

提取构件的绝对位置：

```python
def extract_location(element) -> Dict[str, float]:
    """提取构件位置"""
    placement = element.ObjectPlacement
    if placement and hasattr(placement, 'RelativePlacement'):
        rel_placement = placement.RelativePlacement
        if hasattr(rel_placement, 'Location'):
            location = rel_placement.Location
            return {
                'x': location.Coordinates[0],
                'y': location.Coordinates[1],
                'z': location.Coordinates[2]
            }
    return None
```

### 形状提取

使用IfcOpenShell的几何提取功能：

```python
def extract_shape(element) -> str:
    """提取构件形状"""
    if hasattr(element, 'Representation'):
        representation = element.Representation
        if hasattr(representation, 'Representations'):
            for rep in representation.Representations:
                if hasattr(rep, 'Items'):
                    for item in rep.Items:
                        if hasattr(item, 'Geometry'):
                            return str(item.Geometry)
    return None
```

### 边界提取

提取构件的三维边界：

```python
def extract_boundary(element) -> str:
    """提取构件边界"""
    # 使用IfcOpenShell的边界提取功能
    settings = ifcopenshell.geom.settings()
    settings.set(settings.USE_WORLD_COORDS, True)
    shape = ifcopenshell.geom.create_shape(settings, element)

    # 获取边界
    boundary = shape.bbox()
    return f'BOUNDARY({boundary.min_x} {boundary.min_y} {boundary.min_z}, {boundary.max_x} {boundary.max_y} {boundary.max_z})'
```

---

## 本体映射

### 本体命名空间

```turtle
@prefix con: <http://example.org/ontology/construction#> .
@prefix con-skos: <http://example.org/ontology/construction/skos#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
```

### 属性映射

| IFC属性 | 本体属性 | 数据类型 |
|---------|---------|----------|
| Name | con:name | xsd:string |
| Description | con:description | xsd:string |
| Height | con:height | xsd:decimal |
| Width | con:width | xsd:decimal |
| Depth | con:depth | xsd:decimal |
| Location | con:hasPoint | WKT |
| Shape | con:hasShape | xsd:string |
| Material | con:hasMaterial | URI |

### 关系映射

| IFC关系 | 本体关系 | 说明 |
|---------|---------|------|
| IfcRelContainedInSpatialStructure | con:isContainedIn | 空间包含 |
| IfcRelAssociatesMaterial | con:hasMaterial | 材料关联 |
| IfcRelAggregates | con:isPartOf | 聚合关系 |

---

## 部署方案

### 系统要求

- Python 3.8+
- IfcOpenShell 0.7+
- Redis (缓存)
- PostgreSQL (元数据存储)

### Docker部署

```dockerfile
FROM python:3.9-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    libgomp1 \
    libtbb-dev \
    libboost-dev \
    libboost-python-dev \
    && rm -rf /var/lib/apt/lists/*

# 安装IfcOpenShell
RUN pip install ifcopenshell

# 安装Python依赖
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt

# 复制代码
COPY src/ /app/src/

# 工作目录
WORKDIR /app

# 启动命令
CMD ["python", "-m", "src.main"]
```

### 环境变量

```env
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql://user:password@localhost/construction
LOG_LEVEL=INFO
MAX_WORKERS=4
```

---

## 测试计划

### 单元测试

```python
def test_ifc_validator():
    """测试IFC验证器"""
    validator = IFCValidator(['IFC4'])
    result = validator.validate('test.ifc')
    assert result['valid'] == True

def test_ifc_parser():
    """测试IFC解析器"""
    parser = IFCParser()
    result = parser.parse('test.ifc')
    assert len(result['components']) > 0

def test_type_mapper():
    """测试类型映射器"""
    mapper = ComponentTypeMapper()
    result = mapper.map_to_ontology('IfcColumn')
    assert result == 'con-skos:Column'
```

### 集成测试

```python
def test_end_to_end():
    """端到端测试"""
    # 1. 解析IFC文件
    parser = IFCParser()
    result = parser.parse('test.ifc')

    # 2. 验证结果
    assert result['success'] == True
    assert len(result['components']) > 0

    # 3. 验证本体映射
    graph = parse_turtle(result['turtle'])
    assert len(list(graph.subjects())) > 0
```

---

## 性能优化

### 缓存策略

- IFC文件缓存：避免重复解析
- 构件提取结果缓存：提高重复请求速度
- 本体映射缓存：减少内存开销

### 并行处理

```python
from concurrent.futures import ThreadPoolExecutor

def parse_batch(ifc_paths: List[str]) -> List[Dict[str, Any]]:
    """批量解析"""
    parser = IFCParser()

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(parser.parse, ifc_paths))

    return results
```

---

## 附录

### A. 完整代码框架

详见研究日志 `RESEARCH_LOG/2026-03-14-session3.md`

### B. 参考文档

- [IfcOpenShell官方文档](https://ifcopenshell.org/)
- [IFC标准文档](https://technical.buildingsmart.org/standards/ifc/)
- [ISO 16739:2013](https://www.iso.org/standard/51622.html)

### C. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-14
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
