# 🔗 数据采集管道设计方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- ONTOLOGY.md v1.2
- SKOS_TERMINOLOGY.md v1.3
- MCP_TOOLS_DETAILED.md v1.0
- TERM_MAPPING_RELATIONSHIP.md v1.1

---

## 一、数据采集管道概述

### 1.1 数据来源

建筑工程知识底座的数据来源主要包括：

| 数据类型 | 数据源 | 数据量 | 更新频率 |
|---------|--------|--------|----------|
| 术语数据 | 行业标准、规范文档 | 365+ 术语 | 季度更新 |
| 规范数据 | GB、JGJ、CJJ标准 | 100+ 规范 | 季度更新 |
| 材料数据 | 材料数据库、供应商 | 1000+ 材料 | 月度更新 |
| 构件数据 | BIM模型、图纸 | 500+ 构件 | 项目级更新 |
| 项目数据 | 项目文档、BIM模型 | 项目级 | 实时更新 |
| 市场数据 | 价格数据库、市场报告 | 10000+ 条 | 日度更新 |

### 1.2 采集管道架构

```
┌─────────────────────────────────────────────┐
│         Data Sources Layer              │
│  ┌──────────┐  ┌──────────┐  ┌──────┐  │
│  │ Standards │  │ Materials │  │ Market│  │
│  │    DB     │  │    DB     │  │  DB  │  │
│  └──────────┘  └──────────┘  └──────┘  │
│  ┌──────────┐  ┌──────────┐           │
│  │   BIM     │  │  Projects │           │
│  │  Models   │  │   Docs   │           │
│  └──────────┘  └──────────┘           │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│      Data Ingestion Layer              │
│  ┌──────────┐  ┌──────────┐           │
│  │ Standards │  │ Materials │           │
│  │ Ingestor  │  │ Ingestor  │           │
│  └──────────┘  └──────────┘           │
│  ┌──────────┐  ┌──────────┐           │
│  │    BIM    │  │ Projects  │           │
│  │ Ingestor  │  │ Ingestor  │           │
│  └──────────┘  └──────────┘           │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│     Data Processing Layer              │
│  ┌──────────┐  ┌──────────┐           │
│  │  Normalizer│  │  Validator│           │
│  └──────────┘  └──────────┘           │
│  ┌──────────┐  ┌──────────┐           │
│  │  Entity   │  │  Relation  │           │
│  │Extractor  │  │   Builder  │           │
│  └──────────┘  └──────────┘           │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│      Data Storage Layer                │
│  ┌──────────┐  ┌──────────┐           │
│  │  Graph DB │  │ Relational │           │
│  │  (Jena)   │  │  (PostgreSQL)│        │
│  └──────────┘  └──────────┘           │
│  ┌─────────────────────────────┐       │
│  │     Knowledge Base           │       │
│  │ (Ontology + Terminology)    │       │
│  └─────────────────────────────┘       │
└─────────────────────────────────────┘
```

---

## 二、数据采集管道设计

### 2.1 规范数据采集管道

#### 管道组件

```python
class StandardDataIngestor:
    """规范数据采集器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.sources = config["sources"]
        self.db_client = DatabaseClient(config["database"])
    
    async def ingest(self):
        """采集规范数据"""
        for source in self.sources:
            try:
                # 1. 从数据源获取数据
                raw_data = await self._fetch_from_source(source)
                
                # 2. 解析数据
                parsed_data = self._parse_standard(raw_data)
                
                # 3. 验证数据
                validated_data = self._validate(parsed_data)
                
                # 4. 提取实体和关系
                entities, relations = self._extract(validated_data)
                
                # 5. 存储到数据库
                await self._store(entities, relations)
                
                logger.info(f"成功采集规范数据: {source['name']}")
                
            except Exception as e:
                logger.error(f"采集失败: {source['name']}, 错误: {e}")
    
    async def _fetch_from_source(self, source: Dict) -> Dict:
        """从数据源获取数据"""
        source_type = source["type"]
        
        if source_type == "http":
            # 从HTTP接口获取
            return await self._fetch_from_http(source)
        elif source_type == "file":
            # 从文件系统获取
            return await self._fetch_from_file(source)
        elif source_type == "api":
            # 从API获取
            return await self._fetch_from_api(source)
        else:
            raise ValueError(f"不支持的数据源类型: {source_type}")
    
    def _parse_standard(self, raw_data: Dict) -> Dict:
        """解析规范数据"""
        # 解析PDF/Word/HTML格式的规范文档
        # 提取规范编号、名称、发布日期、实施日期等
        # 提取章节和条款
        
        if raw_data["format"] == "pdf":
            parser = PDFParser()
            parsed = parser.parse(raw_data["content"])
        elif raw_data["format"] == "docx":
            parser = DocxParser()
            parsed = parser.parse(raw_data["content"])
        elif raw_data["format"] == "html":
            parser = HTMLParser()
            parsed = parser.parse(raw_data["content"])
        else:
            raise ValueError(f"不支持的格式: {raw_data['format']}")
        
        return {
            "standard_id": parsed["standard_id"],
            "standard_number": parsed["standard_number"],
            "standard_name": parsed["standard_name"],
            "issue_date": parsed["issue_date"],
            "implement_date": parsed["implement_date"],
            "status": parsed["status"],
            "category": parsed["category"],
            "clauses": parsed["clauses"]
        }
    
    def _validate(self, data: Dict) -> Dict:
        """验证数据"""
        # 验证规范编号格式
        # 验证日期格式
        # 验证必填字段
        
        validator = StandardValidator()
        return validator.validate(data)
    
    def _extract(self, data: Dict) -> Tuple[List, List]:
        """提取实体和关系"""
        extractor = StandardEntityExtractor()
        return extractor.extract(data)
    
    async def _store(self, entities: List, relations: List):
        """存储到数据库"""
        # 存储到图数据库
        await self.db_client.store_graph(entities, relations)
        
        # 存储到关系数据库
        await self.db_client.store_relational(entities, relations)
```

#### 数据源配置

```yaml
standard_sources:
  - name: "国家标准全文公开系统"
    type: "http"
    url: "https://openstd.samr.gov.cn"
    format: "html"
    schedule: "0 2 * * *"
  
  - name: "住建部标准公告"
    type: "api"
    api_url: "https://api.mohurd.gov.cn/api/standards"
    api_key: "${STANDARD_API_KEY}"
    format: "json"
    schedule: "0 3 * * *"
  
  - name: "本地规范文档"
    type: "file"
    path: "/data/standards"
    format: "pdf"
    schedule: "0 4 * * *"
```

---

### 2.2 材料数据采集管道

#### 管道组件

```python
class MaterialDataIngestor:
    """材料数据采集器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.sources = config["sources"]
        self.db_client = DatabaseClient(config["database"])
    
    async def ingest(self):
        """采集材料数据"""
        for source in self.sources:
            try:
                # 1. 从数据源获取数据
                raw_data = await self._fetch_from_source(source)
                
                # 2. 解析数据
                parsed_data = self._parse_material(raw_data)
                
                # 3. 验证数据
                validated_data = self._validate(parsed_data)
                
                # 4. 标准化数据
                normalized_data = self._normalize(validated_data)
                
                # 5. 存储到数据库
                await self._store(normalized_data)
                
                logger.info(f"成功采集材料数据: {source['name']}")
                
            except Exception as e:
                logger.error(f"采集失败: {source['name']}, 错误: {e}")
    
    def _parse_material(self, raw_data: Dict) -> Dict:
        """解析材料数据"""
        # 解析Excel/CSV/JSON格式的材料数据
        # 提取材料名称、规格、性能参数、供应商等
        
        if raw_data["format"] == "excel":
            parser = ExcelParser()
            parsed = parser.parse(raw_data["content"])
        elif raw_data["format"] == "csv":
            parser = CSVParser()
            parsed = parser.parse(raw_data["content"])
        elif raw_data["format"] == "json":
            parser = JSONParser()
            parsed = parser.parse(raw_data["content"])
        else:
            raise ValueError(f"不支持的格式: {raw_data['format']}")
        
        return parsed
    
    def _normalize(self, data: Dict) -> Dict:
        """标准化数据"""
        # 标准化材料名称（同义词处理）
        # 标准化规格参数（单位统一）
        # 标准化分类体系
        
        normalizer = MaterialNormalizer()
        return normalizer.normalize(data)
    
    async def _store(self, data: Dict):
        """存储到数据库"""
        # 存储到材料数据库
        await self.db_client.store_material(data)
```

#### 材料数据结构

```python
@dataclass
class Material:
    """材料数据模型"""
    material_id: str
    material_name: str
    material_type: str  # 材料分类
    specifications: Dict  # 技术规格
    performance_params: Dict  # 性能参数
    applicable_standards: List[str]  # 适用规范
    suppliers: List[Dict]  # 供应商信息
    price_range: str  # 价格范围
    update_time: datetime  # 更新时间
```

---

### 2.3 项目数据采集管道

#### 管道组件

```python
class ProjectDataIngestor:
    """项目数据采集器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.db_client = DatabaseClient(config["database"])
    
    async def ingest(self, project_id: str):
        """采集项目数据"""
        try:
            # 1. 获取项目信息
            project_info = await self._fetch_project_info(project_id)
            
            # 2. 采集BIM模型
            bim_data = await self._ingest_bim_model(project_info["bim_models"])
            
            # 3. 采集图纸
            drawings_data = await self._ingest_drawings(project_info["drawings"])
            
            # 4. 采集文档
            docs_data = await self._ingest_documents(project_info["documents"])
            
            # 5. 整合数据
            integrated_data = self._integrate_data(
                bim_data, drawings_data, docs_data
            )
            
            # 6. 存储到数据库
            await self._store(integrated_data)
            
            logger.info(f"成功采集项目数据: {project_id}")
            
        except Exception as e:
            logger.error(f"采集失败: {project_id}, 错误: {e}")
    
    async def _ingest_bim_model(self, bim_models: List[Dict]) -> Dict:
        """采集BIM模型"""
        # 解析IFC/RVT格式的BIM模型
        # 提取构件、属性、关系等
        pass
    
    async def _ingest_drawings(self, drawings: List[Dict]) -> Dict:
        """采集图纸"""
        # 解析DWG/DXF/PDF格式的图纸
        # 提取构件、标注、尺寸等
        pass
    
    async def _ingest_documents(self, documents: List[Dict]) -> Dict:
        """采集文档"""
        # 解析Word/Excel/PDF格式的文档
        # 提取文本、表格、图片等
        pass
```

---

## 三、数据处理流程

### 3.1 数据规范化流程

```python
class DataNormalizationPipeline:
    """数据规范化管道"""
    
    def __init__(self, config: Dict):
        self.config = config
    
    async def normalize(self, raw_data: List[Dict]) -> List[Dict]:
        """规范化数据"""
        normalized_data = []
        
        for item in raw_data:
            try:
                # 1. 命名规范化
                item = self._normalize_naming(item)
                
                # 2. 单位规范化
                item = self._normalize_units(item)
                
                # 3. 分类规范化
                item = self._normalize_classification(item)
                
                # 4. 时间规范化
                item = self._normalize_datetime(item)
                
                # 5. 关联规范化
                item = self._normalize_relations(item)
                
                normalized_data.append(item)
                
            except Exception as e:
                logger.error(f"规范化失败: {e}")
        
        return normalized_data
    
    def _normalize_naming(self, item: Dict) -> Dict:
        """命名规范化"""
        # 使用同义词表统一术语
        # 使用拼音模糊匹配
        # 使用正则表达式清理
        pass
    
    def _normalize_units(self, item: Dict) -> Dict:
        """单位规范化"""
        # 统一单位（mm/cm/m, kg/t）
        # 单位转换
        pass
```

### 3.2 数据验证流程

```python
class DataValidationPipeline:
    """数据验证管道"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.validators = {
            "schema": SchemaValidator(),
            "business": BusinessRuleValidator(),
            "consistency": ConsistencyValidator()
        }
    
    async def validate(self, data: List[Dict]) -> Dict:
        """验证数据"""
        validation_results = {
            "total": len(data),
            "valid": 0,
            "invalid": 0,
            "errors": []
        }
        
        for item in data:
            try:
                # 1. Schema验证
                self.validators["schema"].validate(item)
                
                # 2. 业务规则验证
                self.validators["business"].validate(item)
                
                # 3. 一致性验证
                self.validators["consistency"].validate(item)
                
                validation_results["valid"] += 1
                
            except ValidationError as e:
                validation_results["invalid"] += 1
                validation_results["errors"].append({
                    "item_id": item.get("id"),
                    "error": str(e)
                })
        
        return validation_results
```

### 3.3 实体提取流程

```python
class EntityExtractionPipeline:
    """实体提取管道"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.extractors = {
            "process": ProcessExtractor(),
            "component": ComponentExtractor(),
            "material": MaterialExtractor(),
            "standard": StandardExtractor(),
            "equipment": EquipmentExtractor()
        }
    
    async def extract(self, data: Dict) -> Tuple[List, List]:
        """提取实体和关系"""
        entities = []
        relations = []
        
        # 1. 提取实体
        for entity_type, extractor in self.extractors.items():
            entity_results = await extractor.extract(data)
            entities.extend(entity_results)
        
        # 2. 提取关系
        relations = await self._extract_relations(data, entities)
        
        return entities, relations
    
    async def _extract_relations(self, data: Dict, 
                               entities: List) -> List:
        """提取关系"""
        relations = []
        
        # 基于术语映射关系
        mapping_extractor = MappingRelationExtractor()
        mapping_relations = await mapping_extractor.extract(entities)
        relations.extend(mapping_relations)
        
        # 基于本体关系
        ontology_extractor = OntologyRelationExtractor()
        ontology_relations = await ontology_extractor.extract(entities)
        relations.extend(ontology_relations)
        
        return relations
```

---

## 四、数据存储设计

### 4.1 图数据库设计

使用Apache Jena Fuseki作为图数据库，存储实体和关系。

#### RDF三元组存储

```turtle
@prefix con: <http://construction.org/ontology/> .
@prefix con-skos: <http://construction.org/skos/> .

# 示例：混凝土浇筑流程
con:ConcretePouring a con:Process ;
    con:requiresComponent con:Reinforcement ;
    con:requiresComponent con:Formwork ;
    con:requiresMaterial con:Concrete ;
    con:followsStandard con:GB50204 ;
    con:requiresEquipment con:ConcreteMixer ;
    con:workFlow "测量放样 → 钢筋绑扎 → 模板支设 → 混凝土浇筑 → 养护" .

# 示例：钢筋构件
con:Reinforcement a con:Component ;
    con:componentType "钢筋" ;
    con:material con:RebarSteel ;
    con:usedInProcess con:ConcretePouring .
```

#### SPARQL端点

```sparql
# 查询流程及其所需构件
PREFIX con: <http://construction.org/ontology/>

SELECT ?process ?processName ?component ?componentName
WHERE {
  ?process a con:Process ;
        con-skos:prefLabel ?processName ;
        con:requiresComponent ?component .
  ?component con-skos:prefLabel ?componentName .
}
```

### 4.2 关系数据库设计

使用PostgreSQL存储结构化数据。

#### 数据表设计

```sql
-- 术语表
CREATE TABLE terms (
    id VARCHAR(50) PRIMARY KEY,
    pref_label VARCHAR(200) NOT NULL,
    alt_labels TEXT[],
    definition TEXT,
    term_type VARCHAR(50),
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- 材料表
CREATE TABLE materials (
    id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(200) NOT NULL,
    category VARCHAR(50),
    specifications JSONB,
    performance_params JSONB,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- 规范表
CREATE TABLE standards (
    id VARCHAR(50) PRIMARY KEY,
    number VARCHAR(50) NOT NULL,
    name VARCHAR(200) NOT NULL,
    category VARCHAR(20),
    issue_date DATE,
    implement_date DATE,
    status VARCHAR(20),
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

-- 映射关系表
CREATE TABLE term_mappings (
    id SERIAL PRIMARY KEY,
    source_term_id VARCHAR(50),
    target_type VARCHAR(20),
    target_id VARCHAR(50),
    mapping_rule TEXT,
    mapping_source VARCHAR(100),
    created_at TIMESTAMP
);
```

---

## 五、管道调度与监控

### 5.1 调度系统

```python
class PipelineScheduler:
    """管道调度器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.pipelines = {
            "standard": StandardDataIngestor(config["standard"]),
            "material": MaterialDataIngestor(config["material"]),
            "project": ProjectDataIngestor(config["project"])
        }
        self.scheduler = APScheduler()
    
    def schedule(self):
        """调度采集任务"""
        for pipeline_name, pipeline in self.pipelines.items():
            # 根据配置调度
            schedule_type = pipeline.config.get("schedule", {}).get("type")
            
            if schedule_type == "cron":
                cron_expr = pipeline.config["schedule"]["expression"]
                self.scheduler.add_job(
                    self._run_pipeline,
                    trigger=CronTrigger(cron_expr),
                    args=[pipeline_name]
                )
            elif schedule_type == "interval":
                interval = pipeline.config["schedule"]["interval"]
                self.scheduler.add_job(
                    self._run_pipeline,
                    trigger=IntervalTrigger(seconds=interval),
                    args=[pipeline_name]
                )
    
    async def _run_pipeline(self, pipeline_name: str):
        """运行管道"""
        pipeline = self.pipelines[pipeline_name]
        await pipeline.ingest()
```

### 5.2 监控系统

```python
class PipelineMonitor:
    """管道监控器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.metrics = {
            "ingestion_count": 0,
            "ingestion_success": 0,
            "ingestion_failure": 0,
            "ingestion_duration": 0
        }
    
    async def monitor(self):
        """监控管道运行状态"""
        # 采集指标
        await self._collect_metrics()
        
        # 记录日志
        await self._log_metrics()
        
        # 发送告警
        await self._check_alerts()
    
    async def _collect_metrics(self):
        """采集指标"""
        # 从日志收集指标
        # 从数据库查询指标
        # 从系统监控采集指标
        pass
    
    async def _check_alerts(self):
        """检查告警"""
        # 检查失败率
        failure_rate = self.metrics["ingestion_failure"] / max(1, self.metrics["ingestion_count"])
        if failure_rate > 0.1:  # 失败率超过10%
            await self._send_alert(f"采集失败率过高: {failure_rate:.2%}")
        
        # 检查耗时
        avg_duration = self.metrics["ingestion_duration"] / max(1, self.metrics["ingestion_success"])
        if avg_duration > 3600:  # 平均耗时超过1小时
            await self._send_alert(f"采集耗时过长: {avg_duration:.0f}秒")
```

---

## 六、数据质量管理

### 6.1 数据质量检查

```python
class DataQualityChecker:
    """数据质量检查器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.checks = {
            "completeness": CompletenessCheck(),
            "accuracy": AccuracyCheck(),
            "consistency": ConsistencyCheck(),
            "timeliness": TimelinessCheck()
        }
    
    async def check(self, data: List[Dict]) -> Dict:
        """检查数据质量"""
        quality_report = {}
        
        for check_name, checker in self.checks.items():
            check_result = await checker.check(data)
            quality_report[check_name] = check_result
        
        # 计算综合质量分数
        quality_report["overall_score"] = self._calculate_score(quality_report)
        
        return quality_report
    
    def _calculate_score(self, report: Dict) -> float:
        """计算综合质量分数"""
        weights = {
            "completeness": 0.3,
            "accuracy": 0.3,
            "consistency": 0.2,
            "timeliness": 0.2
        }
        
        score = sum(
            weights[check_name] * report[check_name]["score"]
            for check_name in weights
        )
        
        return score
```

### 6.2 数据清洗规则

```python
class DataCleaner:
    """数据清洗器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.rules = config["rules"]
    
    async def clean(self, data: List[Dict]) -> List[Dict]:
        """清洗数据"""
        cleaned_data = []
        
        for item in data:
            try:
                # 应用清洗规则
                for rule in self.rules:
                    item = self._apply_rule(item, rule)
                
                cleaned_data.append(item)
                
            except Exception as e:
                logger.error(f"清洗失败: {e}")
        
        return cleaned_data
    
    def _apply_rule(self, item: Dict, rule: Dict) -> Dict:
        """应用清洗规则"""
        rule_type = rule["type"]
        
        if rule_type == "remove_duplicates":
            return self._remove_duplicates(item, rule)
        elif rule_type == "normalize_text":
            return self._normalize_text(item, rule)
        elif rule_type == "fill_missing":
            return self._fill_missing(item, rule)
        elif rule_type == "fix_format":
            return self._fix_format(item, rule)
        else:
            return item
```

---

## 七、开发计划

### 7.1 开发阶段

| 阶段 | 时间 | 任务 | 交付物 |
|------|------|------|--------|
| 阶段1 | M13-M15 | 数据采集管道开发 | 3个采集管道 |
| 阶段2 | M16-M17 | 数据处理流程开发 | 规范化、验证、提取流程 |
| 阶段3 | M18-M19 | 数据存储开发 | 图数据库、关系数据库 |
| 阶段4 | M20-M21 | 监控系统开发 | 调度、监控、告警 |
| 阶段5 | M22-M24 | 集成测试优化 | 完整的数据采集管道 |

### 7.2 优先级

| 优先级 | 管道 | 原因 |
|--------|------|------|
| P0 | 规范数据采集管道 | 基础数据，依赖度高 |
| P1 | 材料数据采集管道 | 基础数据，依赖度中 |
| P1 | 数据规范化流程 | 核心流程，依赖度高 |
| P2 | 项目数据采集管道 | 项目数据，依赖度中 |
| P2 | 数据验证流程 | 核心流程，依赖度高 |
| P3 | 监控系统 | 辅助系统，依赖度低 |

---

## 八、下一步计划

### 8.1 待开发管道

- [ ] 规范数据采集管道
- [ ] 材料数据采集管道
- [ ] 项目数据采集管道

### 8.2 待开发流程

- [ ] 数据规范化流程
- [ ] 数据验证流程
- [ ] 实体提取流程
- [ ] 数据清洗流程

### 8.3 待开发系统

- [ ] 管道调度系统
- [ ] 管道监控系统
- [ ] 数据质量管理系统

---

**版本历史**:
- v1.0 (2026-03-14): 初始数据采集管道设计方案

**下一步**:
- 开发规范数据采集管道
- 建立数据源配置
- 编写数据清洗规则

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 13:00
