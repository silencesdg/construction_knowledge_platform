# 🏗️ 系统架构设计

**版本**: v1.0
**最后更新**: 2026-03-12

---

## 一、整体架构

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           用户接入层                                    │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │ Web管理端  │ │ 移动端App  │ │ BIM插件    │ │ 第三方集成 │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           职业Skill层                                   │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │建筑师Skill  │ │结构工程师   │ │施工员Skill │ │监理Skill   │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           MCP工具层                                      │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │CAD识图MCP  │ │智能审图MCP  │ │现场记录MCP │ │规范查询MCP │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐                        │
│  │BIM分析MCP  │ │模型对比MCP  │ │数据导出MCP │                        │
│  └────────────┘ └────────────┘ └────────────┘                        │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           AI推理引擎层                                  │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │多模态理解   │ │知识图谱    │ │本体推理    │ │智能问答    │            │
│  │Vision/Text │ │Neo4j       │ │Jena/OWL    │ │RAG+LLM    │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           数据底座层                                     │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │图纸库      │ │BIM模型库   │ │规范库      │ │案例经验库  │            │
│  │MinIO       │ │Neo4j+3D    │ │ES+PG      │ │向量DB      │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐                        │
│  │视频音频库  │ │施工记录库   │ │用户权限库  │                        │
│  │对象存储    │ │PostgreSQL  │ │RBAC       │                        │
│  └────────────┘ └────────────┘ └────────────┘                        │
└─────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           基础设施层                                     │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐            │
│  │计算资源    │ │存储资源    │ │网络        │ │安全        │            │
│  │GPU集群    │ │分布式存储  │ │VPC/CDN    │ │加密/审计   │            │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘            │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 二、技术栈选型

### 2.1 前端层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| Web管理端 | Vue 3 + TypeScript | 响应式管理界面 |
| 移动端 | Flutter | 跨平台移动应用 |
| BIM插件 | Revit API / C# | Revit深度集成 |
| 可视化 | Three.js / WebGL | 3D模型渲染 |

### 2.2 后端层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| 框架 | FastAPI / Python | 高性能异步API |
| 任务队列 | Celery + Redis | 异步任务处理 |
| API网关 | Kong | 统一API入口 |
| 认证授权 | OAuth2 + JWT | 安全认证 |

### 2.3 数据存储层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| 图数据库 | Neo4j | 知识图谱存储 |
| 向量数据库 | Milvus / Weaviate | 嵌入向量检索 |
| 关系数据库 | PostgreSQL | 结构化数据 |
| 文档搜索 | Elasticsearch | 全文检索 |
| 对象存储 | MinIO | 大文件存储 |
| 缓存 | Redis | 高速缓存 |

### 2.4 AI模型层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| LLM | GLM-4 / GPT-4V | 大语言模型 |
| 视觉模型 | ViT / YOLOv8 | 图像理解 |
| OCR | TrOCR / PaddleOCR | 文字识别 |
| 3D模型 | PointNet / PCT | 点云处理 |
| 多模态 | CLIP / Flamingo | 跨模态理解 |

### 2.5 推理引擎层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| 本体推理 | Apache Jena / Pellet | OWL推理 |
| 规则引擎 | Drools / PyKE | 业务规则 |
| Agent框架 | LangChain / AutoGPT | 智能代理 |
| RAG框架 | LlamaIndex / Haystack | 检索增强 |

### 2.6 基础设施层

| 组件 | 技术选型 | 说明 |
|------|---------|------|
| 容器化 | Docker + Kubernetes | 容器编排 |
| 监控 | Prometheus + Grafana | 系统监控 |
| 日志 | ELK Stack | 日志管理 |
| CI/CD | GitLab CI | 持续集成 |
| 部署 | Helm / ArgoCD | 应用部署 |

---

## 三、核心模块详解

### 3.1 多模态理解模块

```python
class MultimodalUnderstanding:
    """
    多模态数据统一理解模块
    """
    def __init__(self):
        self.vision_encoder = VisionEncoder()  # ViT
        self.text_encoder = TextEncoder()      # BERT
        self.point_cloud_encoder = PointCloudEncoder()  # PointNet
        self.fusion_layer = CrossModalFusion()  # 跨模态融合

    def encode(self, inputs: Dict[str, Any]) -> np.ndarray:
        """
        编码多模态输入为统一向量
        """
        if 'image' in inputs:
            vision_emb = self.vision_encoder(inputs['image'])
        if 'text' in inputs:
            text_emb = self.text_encoder(inputs['text'])
        if 'point_cloud' in inputs:
            pc_emb = self.point_cloud_encoder(inputs['point_cloud'])

        # 跨模态融合
        fused_emb = self.fusion_layer([
            vision_emb,
            text_emb,
            pc_emb
        ])

        return fused_emb
```

### 3.2 知识图谱模块

```cypher
// Neo4j 示例查询

// 1. 查询某个梁的所有相关规范
MATCH (b:Beam {id: 'IFC_GUID_12345'})-[:COMPLIES_WITH]->(s:Standard)
RETURN b, s

// 2. 查询可能存在的碰撞
MATCH (e1:BuildingElement)-[:LOCATED_AT]->(loc:Location)
MATCH (e2:BuildingElement)-[:LOCATED_AT]->(loc)
WHERE e1.id <> e2.id AND e1.category <> e2.category
RETURN e1, e2, loc

// 3. 查询构件的完整组成关系
MATCH path = (c:Component)<-[:MADE_OF*]-(m:Material)
RETURN path
```

### 3.3 本体推理模块

```python
from rdflib import Graph, URIRef, Literal
from rdflib.namespace import RDF, OWL

class OntologyReasoner:
    def __init__(self, ontology_file: str):
        self.ontology = Graph()
        self.ontology.parse(ontology_file, format="xml")

    def check_compliance(self, element: Dict, rule: URIRef):
        """
        检查构件是否符合规范规则
        """
        # 构建查询
        query = f"""
        PREFIX con: <http://construction.org/ontology#>
        ASK {{
            ?element con:hasProperty ?property ;
                    con:meetsRequirement ?rule .
            ?rule con:hasMinValue ?min ;
                  con:hasMaxValue ?max .
            FILTER (?property >= ?min && ?property <= ?max)
        }}
        """

        result = self.ontology.query(query)
        return bool(result)
```

---

## 四、数据流设计

### 4.1 图纸处理流程

```
DWG/PDF文件上传
  ↓
文件格式检测
  ↓
转换为SVG/PNG
  ↓
构件检测 (YOLO)
  ↓
OCR识别文字 (TrOCR)
  ↓
几何信息提取
  ↓
语义标注
  ↓
与BIM模型关联
  ↓
存入知识图谱
```

### 4.2 智能审图流程

```
输入: 图纸 + BIM模型 + 规范库
  ↓
图模一致性检查
  ↓
规范合规性检查
  ↓
跨专业冲突检查
  ↓
生成审查报告
  ↓
在图纸上标注问题
  ↓
推送到相关角色
```

---

## 五、部署架构

### 5.1 开发环境

```
本地开发 (Docker Compose)
├── Frontend (localhost:3000)
├── Backend (localhost:8000)
├── Neo4j (localhost:7474)
├── PostgreSQL (localhost:5432)
├── Redis (localhost:6379)
├── MinIO (localhost:9000)
└── Milvus (localhost:19530)
```

### 5.2 生产环境

```
Kubernetes集群
├── Frontend (ReplicaSet: 3)
├── Backend (ReplicaSet: 5)
├── Neo4j Cluster (3 nodes)
├── PostgreSQL (Primary + 2 Replicas)
├── Redis Cluster (6 nodes)
├── MinIO (Distributed Mode)
├── Milvus Cluster (3 nodes)
└── GPU Pool (for AI inference)
```

---

## 六、安全架构

### 6.1 数据安全

- 传输加密: TLS 1.3
- 存储加密: AES-256
- 敏感数据: 脱敏处理
- 备份: 异地多副本

### 6.2 访问控制

- 认证: OAuth2 + 多因素
- 授权: RBAC + ABAC
- 审计: 完整日志记录
- 隔离: 多租户数据隔离

---

**版本历史**:
- v1.0 (2026-03-12): 初始架构设计
