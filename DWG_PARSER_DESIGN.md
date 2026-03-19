# DWG图纸解析器设计文档

**版本**: v1.0
**创建日期**: 2026-03-14
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [概述](#概述)
2. [技术栈选择](#技术栈选择)
3. [架构设计](#架构设计)
4. [核心组件](#核心组件)
5. [构件识别策略](#构件识别策略)
6. [本体映射](#本体映射)
7. [部署方案](#部署方案)
8. [测试计划](#测试计划)

---

## 概述

### 目标

DWG图纸解析器用于解析AutoCAD DWG格式的建筑图纸，提取其中的构件信息（如柱、梁、板、墙等），并将其映射到建筑工程知识本体。

### 功能特性

- ✅ DWG文件验证（格式、版本、完整性）
- ✅ DWG→DXF格式转换
- ✅ 图层信息提取
- ✅ 实体解析（线段、圆、弧、多段线、文字、尺寸标注）
- ✅ 构件智能识别（基于图层、几何特征、标注文本）
- ✅ 本体映射（输出Turtle/JSON-LD格式）

### 性能指标

- 解析速度: 10MB图纸 < 5秒
- 识别准确率: 柱/梁/板 > 90%，门/窗 > 85%
- 支持版本: R2013/R2018/R2021

---

## 技术栈选择

### 开源库对比

| 库名 | 语言 | 特点 | 优势 | 劣势 | 推荐度 |
|------|------|------|------|------|--------|
| **Open Design Alliance (ODA)** | C++/Python | 工业级CAD解析 | 完整支持DWG/DXF, 文档丰富 | 商业授权（有免费版本） | ⭐⭐⭐⭐⭐ |
| LibreDWG | C | 开源DWG解析 | 纯开源, 社区活跃 | 支持特性有限 | ⭐⭐⭐ |
| ezdxf | Python | DXF解析 | 纯Python, 易用 | 仅支持DXF, 不支持DWG | ⭐⭐⭐⭐ |
| Python-DWG | Python | DWG解析 | 轻量级 | 功能有限 | ⭐⭐ |

### 推荐方案

**ODA SDK (Python绑定) + ezdxf**

**理由**:
1. ODA SDK提供工业级DWG解析能力，支持最新版本
2. 使用Teigha File Converter免费版进行格式转换
3. 转换后的DXF使用ezdxf解析，纯Python易于维护
4. 成本可控：Teigha File Converter免费版足够使用

**技术栈**:
- 格式转换: Teigha File Converter (命令行)
- DXF解析: ezdxf 1.0+
- 图像处理: OpenCV (用于辅助识别)
- 本体映射: RDFlib 6.0+
- Web框架: FastAPI (提供REST API)

---

## 架构设计

### 系统架构图

```
┌─────────────────────────────────────────────────┐
│              DWG图纸解析器                        │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  文件验证层   │       │  格式转换层   │       │
│  │  - 检查DWG   │──────▶│  - DWG→DXF   │       │
│  │  - 检查版本  │       │  - 版本转换  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  元数据提取   │◀─────│  DXF解析层   │       │
│  │  - 图层信息  │       │  - ezdxf     │       │
│  │  - 坐标范围  │       │  - 实体提取  │       │
│  └──────────────┘       └──────────────┘       │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  实体解析层   │                               │
│  │  - 线段(LINE)│                               │
│  │  - 圆(CIRCLE)│                               │
│  │  - 弧(ARC)   │                               │
│  │  - 多段线    │                               │
│  │  - 文字(TEXT)│                               │
│  │  - 尺寸标注  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  构件识别层   │                               │
│  │  - 图层识别  │                               │
│  │  - 几何识别  │                               │
│  │  - 文本识别  │                               │
│  │  - 规则推理  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  本体映射层   │                               │
│  │  - 类型映射  │                               │
│  │  - 属性映射  │                               │
│  │  - 关系建立  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  输出层      │                               │
│  │  - Turtle   │                               │
│  │  - JSON-LD  │                               │
│  │  - IFC映射  │                               │
│  └──────────────┘                               │
│                                                 │
└─────────────────────────────────────────────────┘
```

### 数据流向图

```
DWG文件
  │
  ├─▶ 文件验证 ──▶ [无效] ──▶ 返回错误
  │
  └─▶ [有效]
       │
       ├─▶ 格式转换 (DWG→DXF)
       │
       └─▶ DXF解析
            │
            ├─▶ 提取元数据
            ├─▶ 提取实体
            └─▶ 提取块定义
                 │
                 ├─▶ 实体解析
                 │
                 └─▶ 构件识别
                      │
                      ├─▶ 图层识别
                      ├─▶ 几何识别
                      └─▶ 文本识别
                           │
                           ├─▶ 本体映射
                           │
                           └─▶ 输出 (Turtle/JSON-LD)
```

---

## 核心组件

### 1. DWGValidator（文件验证）

**功能**:
- 检查DWG文件是否存在
- 检查文件扩展名
- 检查文件大小
- 检查DWG版本

**接口**:
```python
class DWGValidator:
    def __init__(self, valid_versions: List[str])
    def validate(self, file_path: str) -> Dict[str, Any]
    def _get_dwg_version(self, file_path: str) -> Optional[str]
    def _get_metadata(self, file_path: str) -> Dict[str, Any]
```

**实现要点**:
- 使用ODA SDK的DwgReader检查版本
- 异常处理：文件损坏、格式错误、版本不支持

---

### 2. DWGConverter（格式转换）

**功能**:
- 将DWG转换为DXF
- 支持版本转换
- 批量转换支持

**接口**:
```python
class DWGConverter:
    def __init__(self, teigha_path: str)
    def convert(self, dwg_path: str, output_dir: str) -> str
    def convert_batch(self, dwg_paths: List[str], output_dir: str) -> List[str]
```

**实现要点**:
- 调用Teigha File Converter命令行工具
- 设置输出版本（推荐ACAD2018）
- 进度监控和超时处理

---

### 3. DXFParser（DXF解析）

**功能**:
- 解析DXF文件
- 提取图层信息
- 提取块定义
- 提取模型空间实体

**接口**:
```python
class DXFParser:
    def __init__(self)
    def parse(self, dxf_path: str) -> Dict[str, Any]
    def _parse_entities(self, space) -> List[Dict[str, Any]]
    def _parse_line(self, entity) -> Dict[str, Any]
    def _parse_circle(self, entity) -> Dict[str, Any]
    def _parse_arc(self, entity) -> Dict[str, Any]
    def _parse_polyline(self, entity) -> Dict[str, Any]
    def _parse_text(self, entity) -> Dict[str, Any]
    def _parse_dimension(self, entity) -> Dict[str, Any]
```

**实体解析格式**:
```python
{
    'type': 'LINE',  # 实体类型
    'layer': '柱',  # 图层名称
    'handle': '1A3',  # 实体句柄
    'coordinates': [[x1, y1], [x2, y2]],  # 坐标
    'color': 1,  # 颜色索引
    'properties': {...}  # 其他属性
}
```

---

### 4. LayerBasedRecognizer（基于图层的识别）

**功能**:
- 根据图层名称识别构件类型
- 支持图层名称模糊匹配

**接口**:
```python
class LayerBasedRecognizer:
    def __init__(self)
    def recognize(self, entity: Dict[str, Any]) -> Optional[str]
    def set_layer_mapping(self, mapping: Dict[str, str])
```

**图层映射规则**:
```python
{
    '柱': 'con-skos:Column',
    '梁': 'con-skos:Beam',
    '板': 'con-skos:Slab',
    '墙': 'con-skos:Wall',
    '门': 'con-skos:Door',
    '窗': 'con-skos:Window'
}
```

---

### 5. GeometryBasedRecognizer（基于几何特征的识别）

**功能**:
- 根据几何特征识别构件类型
- 支持自定义识别规则

**接口**:
```python
class GeometryBasedRecognizer:
    def __init__(self)
    def recognize(self, entity: Dict[str, Any]) -> Optional[str]
    def _is_column(self, entity: Dict[str, Any]) -> bool
    def _is_beam(self, entity: Dict[str, Any]) -> bool
    def _is_slab(self, entity: Dict[str, Any]) -> bool
```

**识别规则**:
- 柱: 闭合矩形，长宽比 < 3
- 梁: 闭合矩形，长宽比 > 5
- 板: 大面积闭合区域 (>10㎡)

---

### 6. TextBasedRecognizer（基于标注文本的识别）

**功能**:
- 根据标注文本识别构件类型
- 支持正则表达式匹配

**接口**:
```python
class TextBasedRecognizer:
    def __init__(self)
    def recognize(self, entity: Dict[str, Any]) -> Optional[str]
```

**文本模式**:
```python
{
    r'Z\d+': 'con-skos:Column',  # 柱编号
    r'L\d+': 'con-skos:Beam',  # 梁编号
    r'B\d+': 'con-skos:Slab',  # 板编号
    r'Q\d+': 'con-skos:Wall',  # 墙编号
    r'M\d+': 'con-skos:Door',  # 门编号
    r'C\d+': 'con-skos:Window'  # 窗编号
}
```

---

### 7. OntologyMapper（本体映射）

**功能**:
- 将构件映射到本体
- 生成Turtle/JSON-LD格式输出

**接口**:
```python
class OntologyMapper:
    def __init__(self, ontology_graph: Graph)
    def map_to_ontology(self, entity: Dict[str, Any], component_type: str) -> str
    def _add_geometry_properties(self, entity_uri: str, entity: Dict[str, Any])
    def _add_material_properties(self, entity_uri: str, entity: Dict[str, Any])
    def save_turtle(self, output_path: str)
    def save_jsonld(self, output_path: str)
```

**输出示例（Turtle）**:
```turtle
@prefix con: <http://example.org/ontology/construction#> .
@prefix con-skos: <http://example.org/ontology/construction/skos#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

con:abc123 a con-skos:Column ;
    con:hasPoint "POINT(1000.0 2000.0)" ;
    con:hasBoundary "POLYGON((950 1950, 1050 1950, 1050 2050, 950 2050, 950 1950))" ;
    con:height "3000"^^xsd:decimal ;
    con:material "C30" ;
    con:layerName "柱" .
```

---

## 构件识别策略

### 多策略融合

采用三种识别策略的融合，提高识别准确率：

1. **基于图层的识别**: 根据图层名称快速识别
2. **基于几何特征的识别**: 根据几何形状和尺寸识别
3. **基于标注文本的识别**: 根据构件编号识别

### 识别流程

```
实体输入
  │
  ├─▶ 图层识别 ──▶ [识别成功] ──▶ 返回构件类型
  │
  ├─▶ 几何识别 ──▶ [识别成功] ──▶ 返回构件类型
  │
  └─▶ 文本识别 ──▶ [识别成功] ──▶ 返回构件类型
       │
       └─▶ [识别失败] ──▶ 返回"Unknown"
```

### 置信度评估

为每个识别策略分配置信度权重：

| 识别策略 | 权重 | 说明 |
|---------|------|------|
| 图层识别 | 0.5 | 快速准确，但依赖图层规范 |
| 几何识别 | 0.3 | 通用性强，但可能误判 |
| 文本识别 | 0.2 | 最准确，但需要标注文本 |

### 冲突解决

当多种策略识别结果不一致时，采用加权投票：

```python
def resolve_conflict(recognizers: List[Dict[str, Any]]) -> str:
    """解决识别冲突"""
    votes = {}
    for recognizer in recognizers:
        component_type = recognizer['type']
        confidence = recognizer['confidence']
        weight = recognizer['weight']
        score = confidence * weight

        if component_type not in votes:
            votes[component_type] = 0
        votes[component_type] += score

    # 返回得分最高的构件类型
    return max(votes, key=votes.get)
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

### 构件类型映射

| DXF实体 | 本体类型 | 说明 |
|---------|---------|------|
| 闭合矩形（长宽比<3） | con-skos:Column | 柱 |
| 闭合矩形（长宽比>5） | con-skos:Beam | 梁 |
| 大面积闭合区域 | con-skos:Slab | 板 |
| 闭合多边形 | con-skos:Wall | 墙 |
| 门符号 | con-skos:Door | 门 |
| 窗符号 | con-skos:Window | 窗 |

### 属性映射

| DXF属性 | 本体属性 | 数据类型 |
|---------|---------|----------|
| 坐标 | con:hasPoint | WKT |
| 边界 | con:hasBoundary | WKT |
| 高度 | con:height | xsd:decimal |
| 宽度 | con:width | xsd:decimal |
| 材料标识 | con:material | xsd:string |
| 图层名称 | con:layerName | xsd:string |

---

## 部署方案

### 系统要求

- Python 3.8+
- Teigha File Converter
- Redis（缓存）
- PostgreSQL（元数据存储）

### Docker部署

```dockerfile
FROM python:3.9-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# 安装Teigha File Converter
COPY TeighaFileConverter /usr/local/bin/
RUN chmod +x /usr/local/bin/TeighaFileConverter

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
TEIGHA_PATH=/usr/local/bin/TeighaFileConverter
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql://user:password@localhost/construction
LOG_LEVEL=INFO
MAX_WORKERS=4
```

---

## 测试计划

### 单元测试

```python
def test_dwg_validator():
    """测试DWG验证器"""
    validator = DWGValidator(['R2018'])
    result = validator.validate('test.dwg')
    assert result['valid'] == True

def test_dxf_parser():
    """测试DXF解析器"""
    parser = DXFParser()
    result = parser.parse('test.dxf')
    assert len(result['entities']) > 0

def test_layer_recognizer():
    """测试图层识别器"""
    recognizer = LayerBasedRecognizer()
    entity = {'layer': '柱', 'type': 'LWPOLYLINE'}
    result = recognizer.recognize(entity)
    assert result == 'con-skos:Column'
```

### 集成测试

```python
def test_end_to_end():
    """端到端测试"""
    # 1. 解析DWG文件
    parser = DWGParser()
    result = parser.parse('test.dwg')

    # 2. 验证结果
    assert result['success'] == True
    assert len(result['components']) > 0

    # 3. 验证本体映射
    graph = parse_turtle(result['turtle'])
    assert len(list(graph.subjects())) > 0
```

### 准确率测试

- 准备100个标注好的DWG图纸
- 使用解析器解析并识别构件
- 计算准确率、召回率、F1分数

---

## 性能优化

### 缓存策略

- DXF文件缓存：避免重复解析
- 识别结果缓存：提高重复请求速度
- 本体映射缓存：减少内存开销

### 并行处理

```python
from concurrent.futures import ThreadPoolExecutor

def parse_batch(dwg_paths: List[str]) -> List[Dict[str, Any]]:
    """批量解析"""
    parser = DWGParser()

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(parser.parse, dwg_paths))

    return results
```

### 内存优化

- 使用生成器处理大型文件
- 及时释放不再使用的对象
- 使用内存映射处理超大文件

---

## 附录

### A. 完整代码框架

详见研究日志 `RESEARCH_LOG/2026-03-14-session2.md`

### B. 参考文档

- [ezdxf官方文档](https://ezdxf.readthedocs.io/)
- [RDFlib官方文档](https://rdflib.readthedocs.io/)
- [IFC标准文档](https://technical.buildingsmart.org/standards/ifc/)

### C. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-14
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
