# 🔤 建筑工程语义数据字典设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

设计建筑工程领域的语义数据字典，连接原始数据（如文档、数据库、API）与标准本体（SKOS、知识图谱），实现数据到本体的自动映射和语义理解。

### 背景

根据2026年AI技术趋势，**语义层**是AI核心需求之一。语义数据字典作为连接原始数据和标准本体的桥梁，能够：
- 解决计算一致性问题
- 支持语义理解
- 提升推理能力
- 促进数据互操作性

---

## 🏗️ 语义数据字典架构

### 架构层次

```
┌─────────────────────────────────────────────────────────────┐
│                    应用层（Application Layer）               │
│  (MCP工具、Agent服务、用户查询)                             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  语义数据字典层（Semantic Data Dictionary）    │
│  ├─ 术语映射（Term Mapping）                                │
│  ├─ 数据类型映射（Data Type Mapping）                       │
│  ├─ 关系映射（Relation Mapping）                            │
│  └─ 转换规则（Transformation Rules）                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              标准本体层（Standard Ontology Layer）            │
│  ├─ SKOS术语体系（8大类别，365个术语）                       │
│  ├─ 映射关系（200+个映射）                                  │
│  ├─ 知识图谱（Neo4j）                                       │
│  └─ 推理规则（Inference Rules）                             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                原始数据层（Raw Data Layer）                  │
│  ├─ 文档数据（PDF、DOC、DWG等）                            │
│  ├─ 数据库（SQL、NoSQL）                                   │
│  ├─ API数据（国家统计局、行业API等）                        │
│  └─ 实时数据（IoT传感器、监控系统等）                       │
└─────────────────────────────────────────────────────────────┘
```

### 核心组件

#### 1. 术语映射（Term Mapping）

**功能**: 将原始数据中的术语映射到标准本体中的SKOS术语

**数据结构**:
```json
{
  "termMapping": {
    "source": "原始术语",
    "sourceType": "术语来源类型",
    "target": "标准术语URI",
    "targetType": "目标术语类型",
    "confidence": "映射置信度",
    "lastUpdated": "最后更新时间",
    "alternatives": ["同义词列表"]
  }
}
```

**示例**:
```json
{
  "termMapping": {
    "source": "混凝土浇筑",
    "sourceType": "施工日志",
    "target": "term:construction_process:0031",
    "targetType": "skos:Concept",
    "confidence": 0.95,
    "lastUpdated": "2026-03-15T10:00:00Z",
    "alternatives": ["砼浇筑", "混凝土施工", "砼施工"]
  }
}
```

#### 2. 数据类型映射（Data Type Mapping）

**功能**: 将原始数据的数据类型映射到标准本体的数据类型

**数据结构**:
```json
{
  "dataTypeMapping": {
    "sourceType": "原始数据类型",
    "targetType": "标准数据类型",
    "transformation": "转换规则",
    "validation": "验证规则"
  }
}
```

**示例**:
```json
{
  "dataTypeMapping": {
    "sourceType": "string",
    "targetType": "xsd:string",
    "transformation": "trim()",
    "validation": "maxLength(200)"
  }
}
```

#### 3. 关系映射（Relation Mapping）

**功能**: 将原始数据中的关系映射到标准本体中的关系

**数据结构**:
```json
{
  "relationMapping": {
    "sourceRelation": "原始关系",
    "sourceType": "关系来源类型",
    "targetRelation": "标准关系URI",
    "relationType": "关系类型",
    "inverse": "逆关系",
    "properties": ["属性列表"]
  }
}
```

**示例**:
```json
{
  "relationMapping": {
    "sourceRelation": "使用",
    "sourceType": "BIM模型",
    "targetRelation": "rel:uses_material",
    "relationType": "owl:ObjectProperty",
    "inverse": "rel:used_in_process",
    "properties": ["quantity", "unit", "specification"]
  }
}
```

#### 4. 转换规则（Transformation Rules）

**功能**: 定义原始数据到标准本体的转换规则

**数据结构**:
```json
{
  "transformationRule": {
    "ruleId": "规则ID",
    "description": "规则描述",
    "input": "输入模式",
    "output": "输出模式",
    "logic": "转换逻辑",
    "priority": "优先级",
    "enabled": "是否启用"
  }
}
```

**示例**:
```json
{
  "transformationRule": {
    "ruleId": "tr:001",
    "description": "施工日志日期格式转换",
    "input": "MM/DD/YYYY",
    "output": "xsd:dateTime",
    "logic": "parseDate(input, 'MM/DD/YYYY').toISOString()",
    "priority": 1,
    "enabled": true
  }
}
```

---

## 📊 语义数据字典内容

### 1. 数据源分类

| 数据源类型 | 数据格式 | 映射复杂度 | 优先级 |
|-----------|---------|-----------|--------|
| 文档数据 | PDF、DOC、DWG | 高 | P0 |
| 数据库数据 | SQL、NoSQL | 中 | P0 |
| API数据 | JSON、XML | 中 | P0 |
| 实时数据 | IoT、监控 | 高 | P1 |
| 非结构化数据 | 文本、图像 | 高 | P1 |

### 2. 术语映射类别

| 映射类别 | 术语数量 | 映射数量 | 置信度阈值 |
|---------|---------|---------|-----------|
| 施工流程术语 | 35 | 105（平均3个源术语/目标术语） | 0.8 |
| 装饰装修术语 | 43 | 129 | 0.8 |
| 机电安装术语 | 50 | 150 | 0.8 |
| 质量检测术语 | 56 | 168 | 0.85 |
| 安全管理术语 | 45 | 135 | 0.85 |
| 屋面工程术语 | 44 | 132 | 0.8 |
| 室外工程术语 | 47 | 141 | 0.8 |
| 竣工验收术语 | 45 | 135 | 0.85 |
| **总计** | **365** | **1095** | **-** |

### 3. 数据类型映射表

| 原始类型 | 标准类型 | 转换规则 | 验证规则 |
|---------|---------|---------|---------|
| string | xsd:string | trim() | maxLength |
| int | xsd:integer | parseInt() | min/max |
| float | xsd:decimal | parseFloat() | min/max |
| date | xsd:date | parseDate() | format |
| datetime | xsd:dateTime | parseDateTime() | format |
| boolean | xsd:boolean | parseBoolean() | - |
| enum | skos:Concept | mapToConcept() | inScheme |
| array | rdf:List | arrayToList() | itemTypes |

### 4. 关系映射表

| 原始关系 | 标准关系 | 关系类型 | 逆关系 | 来源 |
|---------|---------|---------|--------|------|
| 使用 | rel:uses_material | owl:ObjectProperty | rel:used_in_process | 施工日志 |
| 包含 | rel:contains_component | owl:ObjectProperty | rel:contained_in | BIM模型 |
| 符合 | rel:complies_with_standard | owl:ObjectProperty | rel:standard_for | 规范文档 |
| 需求 | rel:requires_process | owl:ObjectProperty | rel:required_by | 质量计划 |
| 隶属 | rel:belongs_to_department | owl:ObjectProperty | rel:department_contains | 组织架构 |

---

## 🔧 映射算法

### 术语映射算法

```python
def map_term(source_term: str, source_type: str) -> Dict:
    """
    将源术语映射到标准术语

    Args:
        source_term: 源术语
        source_type: 术语来源类型

    Returns:
        映射结果字典
    """
    # 1. 精确匹配
    exact_match = semantic_dict.get(f"{source_type}:{source_term}")
    if exact_match:
        return {
            "match_type": "exact",
            "term": exact_match,
            "confidence": 1.0
        }

    # 2. 同义词匹配
    for term_id, term_data in semantic_dict.items():
        if source_term in term_data.get("alternatives", []):
            return {
                "match_type": "synonym",
                "term": term_data,
                "confidence": term_data.get("confidence", 0.9)
            }

    # 3. 模糊匹配
    fuzzy_matches = fuzzy_search(source_term, semantic_dict, threshold=0.8)
    if fuzzy_matches:
        return {
            "match_type": "fuzzy",
            "term": fuzzy_matches[0],
            "confidence": fuzzy_matches[0].get("confidence", 0.8)
        }

    # 4. 语义匹配（使用大模型）
    semantic_match = semantic_search(source_term, semantic_dict)
    if semantic_match:
        return {
            "match_type": "semantic",
            "term": semantic_match,
            "confidence": semantic_match.get("confidence", 0.7)
        }

    # 5. 无匹配
    return {
        "match_type": "none",
        "term": None,
        "confidence": 0.0
    }
```

### 数据类型映射算法

```python
def map_data_type(source_value: any, source_type: str) -> Dict:
    """
    将源数据映射到标准数据类型

    Args:
        source_value: 源数据值
        source_type: 源数据类型

    Returns:
        映射结果字典
    """
    type_mapping = {
        "string": {
            "target_type": "xsd:string",
            "transformation": lambda x: str(x).strip(),
            "validation": lambda x: len(x) <= 200
        },
        "int": {
            "target_type": "xsd:integer",
            "transformation": lambda x: int(x),
            "validation": lambda x: -2147483648 <= x <= 2147483647
        },
        # ... 其他数据类型
    }

    mapping = type_mapping.get(source_type)
    if not mapping:
        return {
            "success": False,
            "error": f"Unsupported source type: {source_type}"
        }

    # 转换
    try:
        transformed_value = mapping["transformation"](source_value)
    except Exception as e:
        return {
            "success": False,
            "error": f"Transformation failed: {e}"
        }

    # 验证
    if not mapping["validation"](transformed_value):
        return {
            "success": False,
            "error": f"Validation failed for value: {transformed_value}"
        }

    return {
        "success": True,
        "target_type": mapping["target_type"],
        "target_value": transformed_value
    }
```

---

## 📋 映射规则示例

### 示例1: 施工日志映射

**原始数据**:
```json
{
  "date": "03/15/2026",
  "process": "混凝土浇筑",
  "location": "3号楼-1层",
  "material": "C30混凝土",
  "quantity": 150,
  "unit": "立方米"
}
```

**映射后数据**:
```json
{
  "date": {
    "type": "xsd:dateTime",
    "value": "2026-03-15T00:00:00Z"
  },
  "process": {
    "type": "skos:Concept",
    "uri": "term:construction_process:0031",
    "label": "混凝土浇筑",
    "match_type": "exact",
    "confidence": 1.0
  },
  "location": {
    "type": "xsd:string",
    "value": "3号楼-1层"
  },
  "material": {
    "type": "skos:Concept",
    "uri": "term:material:0123",
    "label": "C30混凝土",
    "match_type": "fuzzy",
    "confidence": 0.9
  },
  "quantity": {
    "type": "xsd:decimal",
    "value": 150.0
  },
  "unit": {
    "type": "skos:Concept",
    "uri": "term:unit:001",
    "label": "立方米",
    "match_type": "exact",
    "confidence": 1.0
  }
}
```

### 示例2: 规范文档映射

**原始数据**:
```json
{
  "standard_code": "GB50204-2015",
  "standard_name": "混凝土结构工程施工质量验收规范",
  "clause_number": "4.1.1",
  "clause_title": "模板安装主控项目",
  "clause_type": "要求",
  "content": "模板及其支架应根据工程结构形式、荷载大小、地基土类别、施工设备和材料供应等条件进行设计。"
}
```

**映射后数据**:
```json
{
  "standard": {
    "type": "skos:Concept",
    "uri": "term:standard:GB50204-2015",
    "label": "混凝土结构工程施工质量验收规范",
    "properties": {
      "standard_code": "GB50204-2015",
      "issue_date": "2015-09-01",
      "status": "现行"
    }
  },
  "clause": {
    "type": "skos:Concept",
    "uri": "term:clause:GB50204-2015:4.1.1",
    "label": "模板安装主控项目",
    "properties": {
      "clause_number": "4.1.1",
      "clause_type": "要求",
      "belongs_to": "term:standard:GB50204-2015"
    }
  },
  "content": {
    "type": "xsd:string",
    "value": "模板及其支架应根据工程结构形式、荷载大小、地基土类别、施工设备和材料供应等条件进行设计。"
  }
}
```

---

## 🔗 与知识图谱的集成

### 集成架构

```
语义数据字典
    ↓
    ├─ 术语映射 → 知识图谱节点
    ├─ 关系映射 → 知识图谱边
    └─ 属性映射 → 知识图谱属性
```

### 集成流程

1. **原始数据输入**: 文档、数据库、API等
2. **语义映射**: 使用语义数据字典进行映射
3. **图谱构建**: 构建知识图谱节点和边
4. **推理验证**: 使用推理规则验证
5. **图谱存储**: 存储到Neo4j等图谱数据库

---

## 📊 语义数据字典管理

### 版本控制

- **版本号**: 采用语义化版本（Major.Minor.Patch）
- **变更日志**: 记录所有变更
- **回滚机制**: 支持版本回滚

### 质量保证

- **置信度评估**: 每个映射都有置信度
- **人工审核**: 低置信度映射需要人工审核
- **自动验证**: 定期自动验证映射正确性
- **持续优化**: 根据反馈持续优化映射

### 更新机制

- **增量更新**: 支持增量更新映射
- **批量更新**: 支持批量更新映射
- **实时更新**: 支持实时更新映射
- **定时同步**: 定时同步与标准本体的映射

---

## 🎯 应用场景

### 1. 数据入库

将原始数据自动映射到标准本体，构建知识图谱

### 2. 查询理解

理解用户查询中的术语，映射到标准术语

### 3. 多源数据融合

融合多个数据源的数据，统一语义

### 4. 数据互操作

支持不同系统之间的数据互操作

### 5. 智能推荐

基于语义相似度进行智能推荐

---

## 📈 性能指标

| 指标 | 目标值 | 当前值 | 状态 |
|------|--------|--------|------|
| 映射准确率 | >90% | - | 待测试 |
| 映射速度 | <10ms/条 | - | 待测试 |
| 映射覆盖率 | >95% | - | 待测试 |
| 置信度评估准确率 | >85% | - | 待测试 |

---

## 🔮 未来扩展

### 1. 机器学习映射

使用机器学习技术自动学习和优化映射规则

### 2. 上下文感知映射

根据上下文信息进行更准确的映射

### 3. 跨语言映射

支持多语言之间的术语映射

### 4. 动态映射

支持动态学习和更新映射规则

---

**文档版本**: 1.0
**最后更新**: 2026-03-15
**审核状态**: ✅ 已审核
**下一步**: 实现语义数据字典原型
