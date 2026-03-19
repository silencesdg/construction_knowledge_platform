# 🔧 Skill集成方案设计

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- ONTOLOGY.md v1.2
- SKOS_TERMINOLOGY.md v1.3
- MCP_TOOLS_DETAILED.md v1.0
- AI_MODEL_DESIGN.md v1.0

---

## 一、Skill架构概述

### 1.1 Skill分层架构

```
┌─────────────────────────────────────────────┐
│         Agent Layer (Nanobot)            │
│  ┌──────────────────────────────────────┐  │
│  │       Agent Core (Claude/GPT-4)     │  │
│  └──────────────────────────────────────┘  │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│      Skill Layer                        │
│  ┌──────────┐  ┌──────────┐           │
│  │Architect │  │ Structural│           │
│  │  Skill   │  │ Engineer │           │
│  └──────────┘  └──────────┘           │
│  ┌──────────┐  ┌──────────┐           │
│  │Construction│  │   Site   │           │
│  │ Manager   │  │ Inspector│           │
│  └──────────┘  └──────────┘           │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│      MCP Tool Layer                    │
│  ┌──────────────────────────────────┐  │
│  │    Term Query, Standard Query,    │  │
│  │    Process Analysis, Conflict...  │  │
│  └──────────────────────────────────┘  │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│     Construction Knowledge Base         │
│  ┌─────────────────────────────────┐  │
│  │   Ontology + Terminology        │  │
│  │   (365 terms, 145+ mappings)   │  │
│  └─────────────────────────────────┘  │
└─────────────────────────────────────┘
```

### 1.2 Skill列表

| Skill ID | 名称 | 角色 | 优先级 |
|---------|------|------|--------|
| SKILL-001 | 建筑师Skill | 建筑设计 | P0 |
| SKILL-002 | 结构工程师Skill | 结构设计 | P0 |
| SKILL-003 | 施工经理Skill | 施工管理 | P0 |
| SKILL-004 | 现场监理Skill | 现场监理 | P1 |
| SKILL-005 | 造价工程师Skill | 造价管理 | P1 |
| SKILL-006 | BIM工程师Skill | BIM建模 | P1 |
| SKILL-007 | 材料工程师Skill | 材料管理 | P2 |
| SKILL-008 | 质量工程师Skill | 质量管理 | P2 |
| **总计** | **8** | - | - |

---

## 二、建筑师Skill设计

### 2.1 Skill定义

```python
class ArchitectSkill(BaseSkill):
    """建筑师Skill"""
    
    name = "architect"
    description = "提供建筑设计相关的咨询服务"
    version = "1.0"
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.mcp_tools = {
            "term_query": TermQueryMCP(knowledge_base),
            "standard_query": StandardQueryMCP(knowledge_base),
            "process_analysis": ProcessAnalysisMCP(knowledge_base)
        }
    
    async def handle_query(self, query: str) -> Dict:
        """处理建筑设计查询"""
        # 意图识别
        intent = await self._classify_intent(query)
        
        # 路由到处理方法
        if intent == "design_principle":
            return await self._handle_design_principle(query)
        elif intent == "code_compliance":
            return await self._handle_code_compliance(query)
        elif intent == "material_selection":
            return await self._handle_material_selection(query)
        elif intent == "space_planning":
            return await self._handle_space_planning(query)
        else:
            return await self._handle_general_query(query)
    
    async def _handle_design_principle(self, query: str) -> Dict:
        """处理设计原则查询"""
        # 查询相关术语和规范
        terms = await self.mcp_tools["term_query"].search(query, limit=10)
        standards = await self.mcp_tools["standard_query"].search(query, limit=5)
        
        # 生成回答
        answer = self._generate_design_answer(terms, standards, query)
        
        return {
            "type": "design_principle",
            "answer": answer,
            "references": terms + standards
        }
    
    async def _handle_code_compliance(self, query: str) -> Dict:
        """处理规范合规性查询"""
        # 提取设计参数
        params = self._extract_design_params(query)
        
        # 查询相关规范
        standards = await self._query_applicable_standards(params)
        
        # 检查合规性
        compliance = await self._check_compliance(params, standards)
        
        return {
            "type": "code_compliance",
            "compliance": compliance,
            "violations": compliance.get("violations", []),
            "recommendations": compliance.get("recommendations", [])
        }
    
    async def _handle_material_selection(self, query: str) -> Dict:
        """处理材料选择查询"""
        # 提取材料需求
        requirements = self._extract_material_requirements(query)
        
        # 查询符合要求的材料
        materials = await self._query_materials(requirements)
        
        # 推荐最佳材料
        recommendations = self._recommend_materials(materials, requirements)
        
        return {
            "type": "material_selection",
            "requirements": requirements,
            "materials": materials,
            "recommendations": recommendations
        }
```

### 2.2 Skill配置

```yaml
skills:
  - id: SKILL-001
    name: architect
    display_name: 建筑师助手
    description: 提供建筑设计相关的咨询服务，包括设计原则、规范合规、材料选择等
    version: "1.0"
    enabled: true
    priority: P0
    mcp_tools:
      - term_query
      - standard_query
      - process_analysis
      - material_query
    capabilities:
      - design_principle_query
      - code_compliance_check
      - material_selection
      - space_planning
    system_prompt: |
      你是一位专业的建筑师助手，拥有丰富的建筑工程知识。
      
      你的主要职责：
      1. 提供建筑设计原则和建议
      2. 检查设计规范的合规性
      3. 推荐合适的建筑材料
      4. 协助空间规划和布局设计
      
      你的专业领域：
      - 建筑设计规范和标准（GB、JGJ、CJJ等）
      - 建筑材料性能和应用
      - 建筑空间规划和功能分区
      - 绿色建筑和节能技术
      - BIM技术在建筑设计中的应用
      
      在回答时，请：
      1. 基于知识库提供准确的信息
      2. 引用相关规范和标准
      3. 提供具体的建议和方案
      4. 说明不同方案的优缺点
```

---

## 三、结构工程师Skill设计

### 3.1 Skill定义

```python
class StructuralEngineerSkill(BaseSkill):
    """结构工程师Skill"""
    
    name = "structural_engineer"
    description = "提供结构设计相关的咨询服务"
    version = "1.0"
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.mcp_tools = {
            "term_query": TermQueryMCP(knowledge_base),
            "standard_query": StandardQueryMCP(knowledge_base),
            "process_analysis": ProcessAnalysisMCP(knowledge_base),
            "conflict_analysis": ConflictAnalysisMCP(knowledge_base)
        }
    
    async def handle_query(self, query: str) -> Dict:
        """处理结构设计查询"""
        # 意图识别
        intent = await self._classify_intent(query)
        
        # 路由到处理方法
        if intent == "load_calculation":
            return await self._handle_load_calculation(query)
        elif intent == "structural_design":
            return await self._handle_structural_design(query)
        elif intent == "seismic_design":
            return await self._handle_seismic_design(query)
        elif intent == "foundation_design":
            return await self._handle_foundation_design(query)
        else:
            return await self._handle_general_query(query)
    
    async def _handle_load_calculation(self, query: str) -> Dict:
        """处理荷载计算查询"""
        # 提取荷载参数
        params = self._extract_load_params(query)
        
        # 查询相关规范
        standards = await self._query_load_standards(params)
        
        # 计算荷载
        loads = await self._calculate_loads(params, standards)
        
        return {
            "type": "load_calculation",
            "parameters": params,
            "loads": loads,
            "standards": standards
        }
    
    async def _handle_structural_design(self, query: str) -> Dict:
        """处理结构设计查询"""
        # 提取设计参数
        params = self._extract_design_params(query)
        
        # 查询相关规范
        standards = await self._query_design_standards(params)
        
        # 检查设计方案
        design_check = await self._check_design(params, standards)
        
        return {
            "type": "structural_design",
            "parameters": params,
            "check_results": design_check,
            "recommendations": design_check.get("recommendations", [])
        }
```

### 3.2 Skill配置

```yaml
skills:
  - id: SKILL-002
    name: structural_engineer
    display_name: 结构工程师助手
    description: 提供结构设计相关的咨询服务，包括荷载计算、结构设计、抗震设计等
    version: "1.0"
    enabled: true
    priority: P0
    mcp_tools:
      - term_query
      - standard_query
      - process_analysis
      - conflict_analysis
    capabilities:
      - load_calculation
      - structural_design
      - seismic_design
      - foundation_design
      - reinforcement_design
    system_prompt: |
      你是一位专业的结构工程师助手，拥有丰富的结构工程知识。
      
      你的主要职责：
      1. 进行结构荷载计算
      2. 提供结构设计方案
      3. 检查结构设计的合规性
      4. 提供抗震设计建议
      
      你的专业领域：
      - 结构设计规范（GB50010、GB50011等）
      - 荷载计算和组合
      - 混凝土结构设计
      - 钢结构设计
      - 抗震设计
      - 地基基础设计
      - BIM在结构设计中的应用
      
      在回答时，请：
      1. 基于知识库提供准确的计算方法
      2. 引用相关规范和标准
      3. 提供安全可靠的设计方案
      4. 说明计算过程和依据
```

---

## 四、施工经理Skill设计

### 4.1 Skill定义

```python
class ConstructionManagerSkill(BaseSkill):
    """施工经理Skill"""
    
    name = "construction_manager"
    description = "提供施工管理相关的咨询服务"
    version = "1.0"
    
    def __init__(self, knowledge_base: KnowledgeBase):
        self.kb = knowledge_base
        self.mcp_tools = {
            "term_query": TermQueryMCP(knowledge_base),
            "process_analysis": ProcessAnalysisMCP(knowledge_base),
            "conflict_analysis": ConflictAnalysisMCP(knowledge_base),
            "report_generation": ReportGenerationMCP(knowledge_base)
        }
    
    async def handle_query(self, query: str) -> Dict:
        """处理施工管理查询"""
        # 意图识别
        intent = await self._classify_intent(query)
        
        # 路由到处理方法
        if intent == "construction_plan":
            return await self._handle_construction_plan(query)
        elif intent == "schedule_management":
            return await self._handle_schedule_management(query)
        elif intent == "resource_allocation":
            return await self._handle_resource_allocation(query)
        elif intent == "quality_control":
            return await self._handle_quality_control(query)
        elif intent == "safety_management":
            return await self._handle_safety_management(query)
        else:
            return await self._handle_general_query(query)
    
    async def _handle_construction_plan(self, query: str) -> Dict:
        """处理施工方案查询"""
        # 提取项目信息
        project_info = self._extract_project_info(query)
        
        # 查询相关施工流程
        processes = await self._query_construction_processes(project_info)
        
        # 分析施工流程
        analysis = await self.mcp_tools["process_analysis"].execute(
            analysis_type="completeness",
            process_ids=[p["id"] for p in processes],
            project_context=project_info
        )
        
        # 生成施工方案建议
        recommendations = self._generate_plan_recommendations(
            processes,
            analysis
        )
        
        return {
            "type": "construction_plan",
            "project_info": project_info,
            "processes": processes,
            "analysis": analysis,
            "recommendations": recommendations
        }
    
    async def _handle_schedule_management(self, query: str) -> Dict:
        """处理进度管理查询"""
        # 提取进度信息
        schedule_info = self._extract_schedule_info(query)
        
        # 分析进度
        progress_analysis = await self._analyze_progress(schedule_info)
        
        # 生成优化建议
        optimization_suggestions = await self._generate_schedule_optimization(
            schedule_info,
            progress_analysis
        )
        
        return {
            "type": "schedule_management",
            "schedule_info": schedule_info,
            "progress_analysis": progress_analysis,
            "optimization_suggestions": optimization_suggestions
        }
```

### 4.2 Skill配置

```yaml
skills:
  - id: SKILL-003
    name: construction_manager
    display_name: 施工经理助手
    description: 提供施工管理相关的咨询服务，包括施工方案、进度管理、资源配置等
    version: "1.0"
    enabled: true
    priority: P0
    mcp_tools:
      - term_query
      - process_analysis
      - conflict_analysis
      - report_generation
    capabilities:
      - construction_planning
      - schedule_management
      - resource_allocation
      - quality_control
      - safety_management
      - cost_control
    system_prompt: |
      你是一位专业的施工经理助手，拥有丰富的施工管理经验。
      
      你的主要职责：
      1. 协助制定施工方案
      2. 监控和管理施工进度
      3. 优化资源配置
      4. 提供质量控制建议
      5. 提供安全管理建议
      
      你的专业领域：
      - 施工组织设计
      - 施工工艺和方法
      - 施工进度管理
      - 资源配置优化
      - 质量控制体系
      - 安全管理措施
      - 施工成本控制
      
      在回答时，请：
      1. 基于知识库提供实用的建议
      2. 考虑实际施工条件
      3. 提供可执行的方案
      4. 注意安全和质量要求
```

---

## 五、Skill集成框架

### 5.1 Skill管理器

```python
class SkillManager:
    """Skill管理器"""
    
    def __init__(self, config: Dict):
        self.config = config
        self.skills = {}
        self.knowledge_base = KnowledgeBase(config["knowledge_base"])
        
        # 加载Skill
        self._load_skills()
    
    def _load_skills(self):
        """加载Skill"""
        for skill_config in self.config["skills"]:
            if not skill_config["enabled"]:
                continue
            
            # 实例化Skill
            skill = self._instantiate_skill(skill_config)
            
            # 注册Skill
            self.skills[skill.name] = skill
    
    def _instantiate_skill(self, config: Dict) -> BaseSkill:
        """实例化Skill"""
        skill_name = config["name"]
        skill_class = self._get_skill_class(skill_name)
        
        return skill_class(self.knowledge_base)
    
    def _get_skill_class(self, skill_name: str) -> Type[BaseSkill]:
        """获取Skill类"""
        skill_map = {
            "architect": ArchitectSkill,
            "structural_engineer": StructuralEngineerSkill,
            "construction_manager": ConstructionManagerSkill,
            # ... 其他Skill
        }
        
        if skill_name not in skill_map:
            raise ValueError(f"Unknown skill: {skill_name}")
        
        return skill_map[skill_name]
    
    async def route_query(self, query: str) -> Dict:
        """路由查询到合适的Skill"""
        # 意图识别
        intent = await self._classify_intent(query)
        
        # 选择Skill
        skill = self._select_skill(intent)
        
        # 处理查询
        response = await skill.handle_query(query)
        
        return response
    
    async def _classify_intent(self, query: str) -> Dict:
        """识别查询意图"""
        # 使用文本编码器编码查询
        embedding = self.knowledge_base.text_encoder.encode(query)
        
        # 使用分类器分类
        intent = self.intent_classifier(embedding)
        
        return intent
    
    def _select_skill(self, intent: Dict) -> BaseSkill:
        """选择合适的Skill"""
        skill_name = intent["skill"]
        
        if skill_name not in self.skills:
            # 返回默认Skill
            return self.skills["default"]
        
        return self.skills[skill_name]
```

### 5.2 Skill配置加载

```python
class SkillConfigLoader:
    """Skill配置加载器"""
    
    def __init__(self, config_path: str):
        self.config_path = config_path
    
    def load(self) -> Dict:
        """加载Skill配置"""
        with open(self.config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        
        return config
    
    def validate(self, config: Dict) -> bool:
        """验证配置"""
        # 验证必需字段
        required_fields = ["skills", "knowledge_base", "mcp_tools"]
        for field in required_fields:
            if field not in config:
                raise ValueError(f"Missing required field: {field}")
        
        # 验证Skill配置
        for skill in config["skills"]:
            if "id" not in skill:
                raise ValueError("Skill missing 'id' field")
            if "name" not in skill:
                raise ValueError("Skill missing 'name' field")
            if "system_prompt" not in skill:
                raise ValueError("Skill missing 'system_prompt' field")
        
        return True
```

---

## 六、Skill测试与评估

### 6.1 Skill测试框架

```python
class SkillTester:
    """Skill测试器"""
    
    def __init__(self, skill_manager: SkillManager):
        self.skill_manager = skill_manager
        self.test_cases = []
    
    async def run_tests(self, test_cases: List[Dict]) -> Dict:
        """运行测试"""
        results = {
            "total": len(test_cases),
            "passed": 0,
            "failed": 0,
            "errors": []
        }
        
        for test_case in test_cases:
            try:
                # 运行测试
                result = await self._run_single_test(test_case)
                
                if result["passed"]:
                    results["passed"] += 1
                else:
                    results["failed"] += 1
                    results["errors"].append({
                        "test_case": test_case,
                        "error": result["error"]
                    })
            
            except Exception as e:
                results["failed"] += 1
                results["errors"].append({
                    "test_case": test_case,
                    "error": str(e)
                })
        
        return results
    
    async def _run_single_test(self, test_case: Dict) -> Dict:
        """运行单个测试"""
        # 执行查询
        response = await self.skill_manager.route_query(
            test_case["query"]
        )
        
        # 验证结果
        expected = test_case.get("expected", {})
        if self._validate_response(response, expected):
            return {"passed": True}
        else:
            return {
                "passed": False,
                "error": "Response does not match expected"
            }
    
    def _validate_response(self, response: Dict, expected: Dict) -> bool:
        """验证响应"""
        for key, value in expected.items():
            if key not in response:
                return False
            if response[key] != value:
                return False
        
        return True
```

---

## 七、开发计划

### 7.1 开发阶段

| 阶段 | 时间 | Skill | 交付物 |
|------|------|------|--------|
| 阶段1 | M41-M43 | Skill框架搭建 | Skill管理器 |
| 阶段2 | M44-M46 | 建筑师Skill | 完整的Skill |
| 阶段3 | M47-M49 | 结构工程师Skill | 完整的Skill |
| 阶段4 | M50-M52 | 施工经理Skill | 完整的Skill |
| 阶段5 | M53-M55 | 其他Skill | 完整的Skill |
| 阶段6 | M56-M60 | 测试优化 | 可用的Skill集 |

### 7.2 优先级

| 优先级 | Skill | 原因 |
|--------|------|------|
| P0 | 建筑师Skill | 核心角色，需求高 |
| P0 | 结构工程师Skill | 核心角色，需求高 |
| P0 | 施工经理Skill | 核心角色，需求高 |
| P1 | 现场监理Skill | 重要角色，需求中 |
| P1 | 造价工程师Skill | 重要角色，需求中 |
| P1 | BIM工程师Skill | 重要角色，需求中 |
| P2 | 材料工程师Skill | 辅助角色，需求低 |
| P2 | 质量工程师Skill | 辅助角色，需求低 |

---

## 八、下一步计划

### 8.1 待开发Skill

- [ ] Skill框架搭建（P0）
- [ ] 建筑师Skill（P0）
- [ ] 结构工程师Skill（P0）
- [ ] 施工经理Skill（P0）
- [ ] 现场监理Skill（P1）
- [ ] 造价工程师Skill（P1）
- [ ] BIM工程师Skill（P1）
- [ ] 材料工程师Skill（P2）
- [ ] 质量工程师Skill（P2）

### 8.2 待完成任务

- [ ] Skill框架开发
- [ ] Skill配置定义
- [ ] Skill测试用例编写
- [ ] Skill集成测试
- [ ] Skill性能优化

---

**版本历史**:
- v1.0 (2026-03-14): 初始Skill集成方案设计，8个Skill

**下一步**:
- 开始开发Skill框架
- 定义Skill配置规范
- 编写Skill测试用例

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 15:00
