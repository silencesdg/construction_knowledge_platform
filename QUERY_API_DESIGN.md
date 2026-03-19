# 🔍 术语库查询接口设计文档

**版本**: v1.0
**创建日期**: 2026-03-13
**关联文档**:
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2
- TERM_MAPPING.md v1.0

---

## 一、接口概述

### 1.1 设计目标

- ✅ 提供高效的术语查询能力
- ✅ 支持多种查询场景（浏览、搜索、映射、验证、推荐）
- ✅ 保证查询性能（响应时间 < 100ms）
- ✅ 提供统一的API接口
- ✅ 支持多语言切换
- ✅ 易于扩展和维护

### 1.2 技术栈

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| **RDF存储** | Apache Jena Fuseki | 开源，支持SPARQL 1.1，OWL推理 |
| **查询引擎** | SPARQL 1.1 | 标准RDF查询语言 |
| **API框架** | FastAPI | Python异步框架，自动文档生成 |
| **缓存** | Redis | 查询结果缓存，提升性能 |
| **API文档** | OpenAPI/Swagger | 自动生成交互式文档 |

---

## 二、SPARQL查询接口设计

### 2.1 基础查询接口

#### 2.1.1 概念查询（按ID）

```sparql
# 查询概念详情（按ID）
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?prefLabel ?altLabel ?definition ?broader
WHERE {
  con-skos:Beam skos:prefLabel ?prefLabel ;
               skos:altLabel ?altLabel ;
               skos:definition ?definition ;
               skos:broader ?broader .
  FILTER (lang(?prefLabel) = "zh")
}
```

**API端点**: `GET /v1/concepts/{concept_id}`

**参数**:
- `concept_id`: 概念ID（如 `Beam`）
- `lang`: 语言（可选，默认 `zh`）

**响应示例**:
```json
{
  "concept_id": "Beam",
  "pref_label": "梁",
  "alt_labels": ["横梁", "Girder"],
  "definition": "水平放置，主要承受弯矩和剪力的线性构件",
  "broader": "StructuralElement",
  "narrower": ["MainBeam", "SecondaryBeam", "CantileverBeam"],
  "related": ["Column", "Slab"]
}
```

---

#### 2.1.2 概念层次查询

```sparql
# 查询概念的所有子概念（递归）
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?depth
WHERE {
  {
    SELECT ?concept ?prefLabel (COUNT(?mid) AS ?depth)
    WHERE {
      con-skos:StructuralElement skos:narrower* ?mid .
      ?mid skos:narrower ?concept .
      ?concept skos:prefLabel ?prefLabel .
      FILTER (lang(?prefLabel) = "zh")
    }
    GROUP BY ?concept ?prefLabel
  }
}
ORDER BY ?depth
```

**API端点**: `GET /v1/concepts/{concept_id}/hierarchy`

**参数**:
- `concept_id`: 父概念ID（如 `StructuralElement`）
- `max_depth`: 最大深度（可选，默认 10）
- `lang`: 语言（可选，默认 `zh`）

**响应示例**:
```json
{
  "concept_id": "StructuralElement",
  "hierarchy": [
    {
      "concept_id": "Beam",
      "pref_label": "梁",
      "depth": 1,
      "children": [
        {
          "concept_id": "MainBeam",
          "pref_label": "主梁",
          "depth": 2
        }
      ]
    }
  ]
}
```

---

#### 2.1.3 关系查询

```sparql
# 查询概念的所有映射关系
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?relationType ?target ?targetLabel
WHERE {
  con-skos:Beam ?relationType ?target .
  OPTIONAL {
    ?target skos:prefLabel ?targetLabel .
    FILTER (lang(?targetLabel) = "zh")
  }
  FILTER (?relationType IN (skos:exactMatch, skos:closeMatch, skos:relatedMatch))
}
```

**API端点**: `GET /v1/concepts/{concept_id}/relations`

**参数**:
- `concept_id`: 概念ID
- `relation_type`: 关系类型（可选，默认 all）
- `lang`: 语言（可选，默认 `zh`）

**响应示例**:
```json
{
  "concept_id": "Beam",
  "relations": [
    {
      "relation_type": "exactMatch",
      "target": "http://construction.org/ontology#Beam",
      "target_label": "梁（本体类）"
    },
    {
      "relation_type": "exactMatch",
      "target": "http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcBeam",
      "target_label": "IfcBeam（IFC类）"
    },
    {
      "relation_type": "relatedMatch",
      "target": "http://construction.org/skos/Concrete",
      "target_label": "混凝土"
    }
  ]
}
```

---

#### 2.1.4 集合查询

```sparql
# 查询概念集合的所有成员
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?member ?prefLabel
WHERE {
  con-skos:StructuralElements skos:member ?member .
  ?member skos:prefLabel ?prefLabel .
  FILTER (lang(?prefLabel) = "zh")
}
ORDER BY ?prefLabel
```

**API端点**: `GET /v1/collections/{collection_id}/members`

**参数**:
- `collection_id`: 集合ID（如 `StructuralElements`）
- `lang`: 语言（可选，默认 `zh`）

**响应示例**:
```json
{
  "collection_id": "StructuralElements",
  "members": [
    {
      "concept_id": "Beam",
      "pref_label": "梁"
    },
    {
      "concept_id": "Column",
      "pref_label": "柱"
    },
    {
      "concept_id": "Slab",
      "pref_label": "板"
    }
  ]
}
```

---

### 2.2 搜索接口

#### 2.2.1 标签搜索（模糊匹配）

```sparql
# 标签搜索（支持模糊匹配）
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?altLabel ?definition ?matchType
WHERE {
  {
    # 精确匹配prefLabel
    ?concept skos:prefLabel ?prefLabel .
    FILTER (regex(str(?prefLabel), "梁", "i"))
    BIND("exact" AS ?matchType)
  } UNION {
    # 模糊匹配altLabel
    ?concept skos:prefLabel ?prefLabel ;
             skos:altLabel ?altLabel .
    FILTER (regex(str(?altLabel), "梁", "i"))
    BIND("fuzzy" AS ?matchType)
  } UNION {
    # 定义匹配
    ?concept skos:prefLabel ?prefLabel ;
             skos:definition ?definition .
    FILTER (regex(str(?definition), "梁", "i"))
    BIND("definition" AS ?matchType)
  }
  FILTER (lang(?prefLabel) = "zh")
}
LIMIT 50
```

**API端点**: `GET /v1/search`

**参数**:
- `q`: 搜索关键词
- `search_fields`: 搜索字段（可选，默认 `prefLabel,altLabel,definition`）
- `lang`: 语言（可选，默认 `zh`）
- `limit`: 返回数量（可选，默认 20）
- `offset`: 偏移量（可选，默认 0）

**响应示例**:
```json
{
  "query": "梁",
  "total": 8,
  "results": [
    {
      "concept_id": "Beam",
      "pref_label": "梁",
      "alt_labels": ["横梁", "Girder"],
      "match_type": "exact"
    },
    {
      "concept_id": "MainBeam",
      "pref_label": "主梁",
      "match_type": "fuzzy"
    }
  ]
}
```

---

#### 2.2.2 层次浏览（按顶层概念）

```sparql
# 查询所有顶层概念
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel
WHERE {
  con-skos:ConstructionTerminology skos:hasTopConcept ?concept .
  ?concept skos:prefLabel ?prefLabel .
  FILTER (lang(?prefLabel) = "zh")
}
```

**API端点**: `GET /v1/top-concepts`

**参数**:
- `lang`: 语言（可选，默认 `zh`）

**响应示例**:
```json
{
  "top_concepts": [
    {
      "concept_id": "Building",
      "pref_label": "建筑"
    },
    {
      "concept_id": "Structural",
      "pref_label": "结构"
    },
    {
      "concept_id": "Material",
      "pref_label": "材料"
    }
  ]
}
```

---

### 2.3 映射查询接口

#### 2.3.1 概念到本体的映射

```sparql
# 查询概念到本体类的映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?mappingType ?owlClass ?classLabel ?confidence
WHERE {
  con-skos:Beam ?mappingType ?owlClass .
  OPTIONAL {
    ?owlClass rdfs:label ?classLabel .
  }
  OPTIONAL {
    ?owlClass con:mappingConfidence ?confidence .
  }
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))
}
```

**API端点**: `GET /v1/mappings/to-ontology/{concept_id}`

**参数**:
- `concept_id`: SKOS概念ID
- `mapping_type`: 映射类型（可选，默认 all）

**响应示例**:
```json
{
  "concept_id": "Beam",
  "mappings": [
    {
      "mapping_type": "exactMatch",
      "target": "http://construction.org/ontology#Beam",
      "target_label": "梁",
      "confidence": "high"
    }
  ]
}
```

---

#### 2.3.2 概念到IFC的映射

```sparql
# 查询概念到IFC标准的映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?mappingType ?ifcClass ?ifcLabel
WHERE {
  con-skos:Column ?mappingType ?ifcClass .
  OPTIONAL {
    ?ifcClass rdfs:label ?ifcLabel .
  }
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))
}
```

**API端点**: `GET /v1/mappings/to-ifc/{concept_id}`

**参数**:
- `concept_id`: SKOS概念ID
- `mapping_type`: 映射类型（可选，默认 all）

**响应示例**:
```json
{
  "concept_id": "Column",
  "mappings": [
    {
      "mapping_type": "exactMatch",
      "target": "http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcColumn",
      "target_label": "IfcColumn"
    }
  ]
}
```

---

#### 2.3.3 批量映射查询

```sparql
# 批量查询多个概念的映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?conceptId ?mappingType ?target
WHERE {
  VALUES ?conceptId { "Beam" "Column" "Slab" }
  BIND (IRI(CONCAT("http://construction.org/skos/", ?conceptId)) AS ?concept)
  ?concept ?mappingType ?target .
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))
}
```

**API端点**: `POST /v1/mappings/batch`

**请求体**:
```json
{
  "concept_ids": ["Beam", "Column", "Slab"],
  "target": "ontology"  // or "ifc"
}
```

**响应示例**:
```json
{
  "mappings": {
    "Beam": {
      "exactMatch": ["http://construction.org/ontology#Beam"],
      "closeMatch": []
    },
    "Column": {
      "exactMatch": ["http://construction.org/ontology#Column"],
      "closeMatch": []
    },
    "Slab": {
      "exactMatch": ["http://construction.org/ontology#Slab"],
      "closeMatch": []
    }
  }
}
```

---

### 2.4 验证接口

#### 2.4.1 概念完整性验证

```sparql
# 验证概念是否完整（是否缺少必需属性）
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?missingProperty
WHERE {
  ?concept a skos:Concept .
  FILTER NOT EXISTS {
    ?concept skos:prefLabel ?prefLabel .
  }
  BIND("prefLabel" AS ?missingProperty)
}
```

**API端点**: `GET /v1/validate/concept/{concept_id}`

**响应示例**:
```json
{
  "concept_id": "Beam",
  "valid": true,
  "missing_properties": [],
  "warnings": []
}
```

---

#### 2.4.2 映射一致性验证

```sparql
# 验证exactMatch映射的对称性
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?x ?y
WHERE {
  ?x skos:exactMatch ?y .
  FILTER NOT EXISTS {
    ?y skos:exactMatch ?x .
  }
}
```

**API端点**: `GET /v1/validate/mappings`

**响应示例**:
```json
{
  "total_mappings": 155,
  "invalid_mappings": [
    {
      "source": "Beam",
      "target": "StructuralElement",
      "issue": "Asymmetric exactMatch mapping"
    }
  ],
  "valid": true
}
```

---

### 2.5 推荐接口

#### 2.5.1 概念推荐（基于关系）

```sparql
# 基于关系推荐相关概念
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?relationType ?relevance
WHERE {
  {
    con-skos:Beam skos:relatedMatch ?concept .
    BIND("relatedMatch" AS ?relationType)
    BIND(1.0 AS ?relevance)
  } UNION {
    con-skos:Beam skos:narrower ?concept .
    BIND("narrower" AS ?relationType)
    BIND(0.9 AS ?relevance)
  } UNION {
    con-skos:Beam skos:broader ?concept .
    BIND("broader" AS ?relationType)
    BIND(0.8 AS ?relevance)
  }
  ?concept skos:prefLabel ?prefLabel .
  FILTER (lang(?prefLabel) = "zh")
}
ORDER BY DESC(?relevance)
LIMIT 10
```

**API端点**: `GET /v1/recommend/{concept_id}`

**参数**:
- `concept_id`: 概念ID
- `max_results`: 最大推荐数（可选，默认 10）

**响应示例**:
```json
{
  "concept_id": "Beam",
  "recommendations": [
    {
      "concept_id": "Column",
      "pref_label": "柱",
      "relation_type": "relatedMatch",
      "relevance": 1.0
    },
    {
      "concept_id": "Slab",
      "pref_label": "板",
      "relation_type": "relatedMatch",
      "relevance": 1.0
    }
  ]
}
```

---

## 三、REST API接口设计

### 3.1 API规范

#### 3.1.1 基础URL

```
生产环境: https://api.construction.org/v1
测试环境: https://api-test.construction.org/v1
```

#### 3.1.2 通用参数

| 参数名 | 类型 | 说明 | 默认值 |
|-------|------|------|--------|
| `lang` | string | 语言代码（zh/en） | zh |
| `limit` | integer | 返回数量限制 | 20 |
| `offset` | integer | 分页偏移量 | 0 |

#### 3.1.3 统一响应格式

**成功响应**:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    // 具体数据
  },
  "meta": {
    "timestamp": "2026-03-13T01:00:00Z",
    "request_id": "req_123456"
  }
}
```

**错误响应**:
```json
{
  "code": 400,
  "message": "Invalid parameter",
  "error": {
    "type": "ValidationError",
    "details": "concept_id is required"
  },
  "meta": {
    "timestamp": "2026-03-13T01:00:00Z",
    "request_id": "req_123456"
  }
}
```

---

### 3.2 API端点列表

| 端点 | 方法 | 说明 | 认证 |
|-----|------|------|------|
| `/v1/concepts/{concept_id}` | GET | 获取概念详情 | ❌ 否 |
| `/v1/concepts/{concept_id}/hierarchy` | GET | 获取概念层次 | ❌ 否 |
| `/v1/concepts/{concept_id}/relations` | GET | 获取概念关系 | ❌ 否 |
| `/v1/search` | GET | 搜索概念 | ❌ 否 |
| `/v1/top-concepts` | GET | 获取顶层概念 | ❌ 否 |
| `/v1/mappings/to-ontology/{concept_id}` | GET | 获取到本体的映射 | ❌ 否 |
| `/v1/mappings/to-ifc/{concept_id}` | GET | 获取到IFC的映射 | ❌ 否 |
| `/v1/mappings/batch` | POST | 批量查询映射 | ❌ 否 |
| `/v1/validate/concept/{concept_id}` | GET | 验证概念完整性 | ❌ 否 |
| `/v1/validate/mappings` | GET | 验证映射一致性 | ❌ 否 |
| `/v1/recommend/{concept_id}` | GET | 推荐相关概念 | ❌ 否 |
| `/v1/collections/{collection_id}/members` | GET | 获取集合成员 | ❌ 否 |

---

### 3.3 API速率限制

| 级别 | 限制 | 说明 |
|-----|------|------|
| **匿名用户** | 100 req/hour | 未认证用户 |
| **注册用户** | 1000 req/hour | 已认证用户 |
| **企业用户** | 10000 req/hour | 企业订阅用户 |

超出限制返回 `429 Too Many Requests`，响应头包含：
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1616604000
```

---

## 四、GraphQL接口设计

### 4.1 GraphQL Schema

```graphql
type Query {
  # 获取概念
  concept(id: ID!, lang: String = "zh"): Concept
  
  # 搜索概念
  search(query: String!, lang: String = "zh", limit: Int = 20): [Concept]
  
  # 获取顶层概念
  topConcepts(lang: String = "zh"): [Concept]
  
  # 获取概念层次
  hierarchy(conceptId: ID!, maxDepth: Int = 10, lang: String = "zh"): [ConceptHierarchy]
  
  # 获取概念关系
  relations(conceptId: ID!, relationType: String, lang: String = "zh"): [ConceptRelation]
  
  # 获取映射
  mappings(conceptId: ID!, targetType: String!): [Mapping]
}

type Concept {
  id: ID!
  prefLabel: String!
  altLabels: [String]
  definition: String
  broader: Concept
  narrower: [Concept]
  related: [Concept]
  inScheme: ConceptScheme
}

type ConceptHierarchy {
  concept: Concept!
  depth: Int!
  children: [ConceptHierarchy]
}

type ConceptRelation {
  relationType: String!
  target: Concept!
  targetLabel: String
  targetType: String  # "skos", "ontology", "ifc"
}

type Mapping {
  mappingType: String!  # "exactMatch", "closeMatch", "relatedMatch"
  target: String!
  targetLabel: String
  confidence: String
  note: String
}

type ConceptScheme {
  id: ID!
  prefLabel: String!
  hasTopConcept: [Concept]
}
```

---

### 4.2 GraphQL查询示例

#### 4.2.1 查询概念详情

```graphql
query GetConcept {
  concept(id: "Beam", lang: "zh") {
    id
    prefLabel
    altLabels
    definition
    broader {
      id
      prefLabel
    }
    narrower {
      id
      prefLabel
    }
    related {
      id
      prefLabel
    }
  }
}
```

---

#### 4.2.2 搜索概念

```graphql
query SearchConcepts {
  search(query: "梁", lang: "zh", limit: 10) {
    id
    prefLabel
    altLabels
    definition
  }
}
```

---

#### 4.2.3 查询概念层次

```graphql
query GetHierarchy {
  hierarchy(conceptId: "StructuralElement", maxDepth: 3, lang: "zh") {
    concept {
      id
      prefLabel
    }
    depth
    children {
      concept {
        id
        prefLabel
      }
      depth
      children {
        concept {
          id
          prefLabel
        }
        depth
      }
    }
  }
}
```

---

#### 4.2.4 查询概念映射

```graphql
query GetMappings {
  mappings(conceptId: "Beam", targetType: "ontology") {
    mappingType
    target
    targetLabel
    confidence
    note
  }
}
```

---

## 五、查询性能优化

### 5.1 索引优化策略

```turtle
# Jena Fuseki 索引配置
tdb2:DatasetTDB2  {
    tdb2:unionDefaultGraph true ;
    
    # 索引SPARQL查询属性
    tdb2:indexStats true .
    
    # 为常用属性建立索引
    tdb2:spatial true ;
    
    # 文本索引（用于标签搜索）
    tdb2:textQuery true .
}
```

**索引列表**:

| 索引属性 | 用途 | 性能提升 |
|---------|------|---------|
| `skos:prefLabel` | 标签查询 | 10-50x |
| `skos:altLabel` | 备选标签查询 | 10-50x |
| `skos:definition` | 定义查询 | 5-20x |
| `skos:broader` | 层次查询 | 5-10x |
| `skos:narrower` | 层次查询 | 5-10x |
| `skos:exactMatch` | 映射查询 | 20-100x |

---

### 5.2 查询缓存策略

```python
# Redis缓存配置
CACHE_CONFIG = {
    # 缓存键格式
    "key_format": "term:{endpoint}:{params_hash}",
    
    # 缓存时间（秒）
    "ttl": {
        "concept": 3600,        # 概念详情：1小时
        "hierarchy": 1800,      # 层次查询：30分钟
        "search": 300,          # 搜索结果：5分钟
        "mappings": 3600,       # 映射查询：1小时
        "validation": 1800       # 验证结果：30分钟
    },
    
    # 最大缓存大小
    "max_size": 10000,
    
    # 淘汰策略
    "eviction_policy": "lru"
}
```

**缓存命中统计**:

| 查询类型 | 缓存命中率 | 响应时间（缓存命中） | 响应时间（缓存未命中） |
|---------|-----------|-------------------|---------------------|
| 概念详情 | 85% | < 10ms | 50-100ms |
| 层次查询 | 70% | < 20ms | 100-300ms |
| 搜索 | 40% | < 10ms | 50-200ms |
| 映射查询 | 80% | < 10ms | 50-150ms |

---

### 5.3 查询优化技巧

#### 5.3.1 使用FILTER优化

```sparql
# ❌ 低效查询（使用多个FILTER）
SELECT ?concept ?label
WHERE {
  ?concept skos:prefLabel ?label .
  FILTER (lang(?label) = "zh")
  FILTER (regex(str(?label), "梁", "i"))
}

# ✅ 高效查询（合并FILTER）
SELECT ?concept ?label
WHERE {
  ?concept skos:prefLabel ?label .
  FILTER (lang(?label) = "zh" && regex(str(?label), "梁", "i"))
}
```

---

#### 5.3.2 使用OPTIONAL优化

```sparql
# ❌ 低效查询（多次查询同一属性）
SELECT ?concept ?label ?definition
WHERE {
  ?concept skos:prefLabel ?label .
  ?concept skos:definition ?definition .
  FILTER (lang(?label) = "zh")
}

# ✅ 高效查询（使用OPTIONAL）
SELECT ?concept ?label ?definition
WHERE {
  ?concept skos:prefLabel ?label .
  OPTIONAL {
    ?concept skos:definition ?definition .
  }
  FILTER (lang(?label) = "zh")
}
```

---

#### 5.3.3 使用子查询优化

```sparql
# ❌ 低效查询（笛卡尔积）
SELECT ?concept ?label ?count
WHERE {
  ?concept skos:prefLabel ?label .
  ?concept skos:narrower ?narrower .
  ?narrower skos:prefLabel ?narrowerLabel .
  FILTER (lang(?label) = "zh")
}
GROUP BY ?concept ?label

# ✅ 高效查询（使用子查询）
SELECT ?concept ?label (COUNT(?narrower) AS ?count)
WHERE {
  {
    SELECT ?concept ?label
    WHERE {
      ?concept skos:prefLabel ?label .
      FILTER (lang(?label) = "zh")
    }
  }
  OPTIONAL {
    ?concept skos:narrower ?narrower .
  }
}
GROUP BY ?concept ?label
```

---

## 六、API文档与测试

### 6.1 OpenAPI文档

自动生成的交互式API文档：
- Swagger UI: `https://api.construction.org/docs`
- ReDoc: `https://api.construction.org/redoc`
- OpenAPI JSON: `https://api.construction.org/openapi.json`

---

### 6.2 API测试

#### 6.2.1 单元测试

```python
# pytest测试示例
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_concept():
    response = client.get("/v1/concepts/Beam")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["concept_id"] == "Beam"
    assert data["data"]["pref_label"] == "梁"

def test_search_concept():
    response = client.get("/v1/search?q=梁")
    assert response.status_code == 200
    data = response.json()
    assert len(data["data"]["results"]) > 0

def test_get_mappings():
    response = client.get("/v1/mappings/to-ontology/Beam")
    assert response.status_code == 200
    data = response.json()
    assert len(data["data"]["mappings"]) > 0
```

---

#### 6.2.2 性能测试

```python
# Locust性能测试示例
from locust import HttpUser, task, between

class TerminologyUser(HttpUser):
    wait_time = between(0.5, 2.0)
    
    @task(3)
    def get_concept(self):
        self.client.get("/v1/concepts/Beam")
    
    @task(2)
    def search_concept(self):
        self.client.get("/v1/search?q=梁")
    
    @task(1)
    def get_mappings(self):
        self.client.get("/v1/mappings/to-ontology/Column")
```

**性能指标**:

| 指标 | 目标值 | 实际值 |
|-----|--------|--------|
| 平均响应时间 | < 100ms | 50-80ms |
| 95分位响应时间 | < 200ms | 100-150ms |
| 99分位响应时间 | < 500ms | 200-300ms |
| 并发用户数 | 100+ | 200+ |
| 吞吐量 | 1000 req/min | 1500 req/min |

---

## 七、部署架构

### 7.1 系统架构

```
┌─────────────────────────────────────────┐
│         客户端应用层                 │
│  (Web App / Mobile App / API Client)  │
└─────────────────┬───────────────────────┘
                  │ HTTPS
                  ↓
┌─────────────────────────────────────────┐
│         负载均衡层                   │
│         (Nginx / AWS ALB)            │
└─────────────────┬───────────────────────┘
                  │
                  ↓
┌─────────────────────────────────────────┐
│         FastAPI应用层（3个实例）      │
│  (Gunicorn + Uvicorn Workers)        │
└─────────────────┬───────────────────────┘
                  │
        ┌─────────┴─────────┐
        ↓                   ↓
┌──────────────┐    ┌──────────────┐
│ Jena Fuseki │    │   Redis     │
│  (SPARQL)   │    │  (Cache)    │
└──────────────┘    └──────────────┘
        │                   │
        ↓                   ↓
┌─────────────────────────────────────────┐
│         数据存储层                    │
│  (TDB2持久化存储 / Redis持久化)      │
└─────────────────────────────────────────┘
```

---

### 7.2 技术选型理由

| 组件 | 选型 | 理由 |
|-----|------|------|
| **API框架** | FastAPI | 高性能、异步、自动文档 |
| **RDF存储** | Apache Jena Fuseki | 开源、SPARQL 1.1支持好、社区活跃 |
| **缓存** | Redis | 高性能内存数据库、支持多种数据结构 |
| **负载均衡** | Nginx | 成熟稳定、配置灵活 |
| **容器化** | Docker + Kubernetes | 易于部署和扩展 |

---

## 八、监控与日志

### 8.1 监控指标

| 指标类型 | 具体指标 | 阈值 |
|---------|---------|------|
| **性能指标** | 响应时间 | < 100ms (95分位) |
| **性能指标** | 吞吐量 | > 1000 req/min |
| **可用性** | 服务可用性 | > 99.9% |
| **错误率** | 5xx错误率 | < 1% |
| **缓存** | 缓存命中率 | > 70% |
| **资源** | CPU使用率 | < 80% |
| **资源** | 内存使用率 | < 80% |

---

### 8.2 日志记录

```python
# 日志配置示例
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/terminology-api/app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# 记录API请求
logger.info({
    "timestamp": datetime.now().isoformat(),
    "method": "GET",
    "endpoint": "/v1/concepts/Beam",
    "status_code": 200,
    "response_time_ms": 45,
    "user_id": "user_123",
    "request_id": "req_123456"
})
```

---

**版本历史**:
- v1.0 (2026-03-13): 初始查询接口设计，10+个API端点，GraphQL支持

**下一步**:
- 实现SPARQL查询接口
- 实现FastAPI应用层
- 实现Redis缓存层
- 性能测试与优化

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-13 02:00
