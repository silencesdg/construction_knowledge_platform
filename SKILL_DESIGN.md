# 👤 Skill设计文档

**版本**: v1.0
**最后更新**: 2026-03-12

---

## 一、Skill架构概述

### 1.1 Skill定义

Skill是针对建筑行业不同职业角色定制的AI助手能力，通过组合MCP工具和LLM推理，提供职业专属的智能服务。

### 1.2 Skill列表

| Skill ID | 名称 | 目标用户 | 状态 |
|----------|------|---------|------|
| SKILL-001 | 建筑师Skill | 建筑师 | ⏳ 待开发 |
| SKILL-002 | 结构工程师Skill | 结构工程师 | ⏳ 待开发 |
| SKILL-003 | 施工员Skill | 施工员 | ⏳ 待开发 |
| SKILL-004 | 监理工程师Skill | 监理工程师 | ⏳ 待开发 |

---

## 二、Skill通用框架

### 2.1 Skill基类

```python
from typing import List, Dict, Any
from abc import ABC, abstractmethod
import langchain
from langchain.agents import AgentExecutor
from langchain.tools import Tool

class BaseSkill(ABC):
    """
    Skill基类
    """
    def __init__(self, llm, tools: List[Tool], role: str):
        self.llm = llm
        self.tools = tools
        self.role = role
        self.agent = self._create_agent()
        self.memory = self._create_memory()

    @abstractmethod
    def get_system_prompt(self) -> str:
        """获取系统提示词"""
        pass

    @abstractmethod
    def get_available_actions(self) -> List[str]:
        """获取可用动作列表"""
        pass

    def _create_agent(self):
        """创建LangChain Agent"""
        return langchain.agents.initialize_agent(
            tools=self.tools,
            llm=self.llm,
            agent="chat-conversational-react-description",
            verbose=True,
            system_message=self.get_system_prompt(),
            memory=self.memory
        )

    def _create_memory(self):
        """创建记忆"""
        return langchain.memory.ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

    async def execute(self, user_input: str) -> Dict[str, Any]:
        """
        执行Skill

        Args:
            user_input: 用户输入

        Returns:
            Dict: 执行结果
                - success: bool
                - response: str
                - actions: List[Dict]
                - error: Optional[str]
        """
        try:
            result = await self.agent.arun(user_input)

            return {
                "success": True,
                "response": result,
                "actions": self._extract_actions(result)
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def _extract_actions(self, response: str) -> List[Dict]:
        """从响应中提取执行的动作"""
        # 解析工具调用记录
        pass
```

### 2.2 工具注册机制

```python
class ToolRegistry:
    """
    MCP工具注册中心
    """
    _tools: Dict[str, Tool] = {}

    @classmethod
    def register(cls, tool: Tool):
        """注册工具"""
        cls._tools[tool.name] = tool

    @classmethod
    def get(cls, name: str) -> Tool:
        """获取工具"""
        return cls._tools.get(name)

    @classmethod
    def list_by_role(cls, role: str) -> List[Tool]:
        """根据角色获取可用工具"""
        # 根据工具权限过滤
        pass

# 注册MCP工具
ToolRegistry.register(cad_recognition_tool)
ToolRegistry.register(intelligent_review_tool)
ToolRegistry.register(site_recording_tool)
ToolRegistry.register(standard_query_tool)
```

---

## 三、Skill详细设计

### 3.1 建筑师Skill (SKILL-001)

#### 角色定位

建筑师负责建筑方案设计、平面布置、立面造型、构造设计等。

#### 核心能力

| 能力 | 描述 | 使用的MCP |
|------|------|-----------|
| 方案智能生成 | 根据需求自动生成建筑方案 | BIM分析MCP + CAD识图MCP |
| 构造库推荐 | 推荐适合的构造做法 | 规范查询MCP + 知识图谱 |
| 规范快速查询 | 自然语言查询建筑规范 | 规范查询MCP |
| 图纸自动标注 | 自动生成图纸标注 | CAD识图MCP + 智能审图MCP |
| 空间分析 | 空间关系、采光、通风分析 | BIM分析MCP |

#### 系统提示词

```python
SYSTEM_PROMPT_ARCHITECT = """
你是专业的建筑设计师AI助手。你的职责和能力包括：

**核心职责：**
1. 建筑方案设计与优化
2. 平面布置与空间规划
3. 立面造型设计
4. 构造做法推荐
5. 建筑规范查询与合规性检查
6. 图纸自动生成与标注

**可用工具：**
- cad_recognition: 识别和分析建筑图纸
- bim_query: 查询和操作BIM模型
- standard_search: 查询建筑规范和标准
- design_generator: 生成设计方案
- space_analyzer: 分析空间关系和性能

**工作流程：**
1. 理解用户需求（功能、面积、风格、预算等）
2. 检索类似项目经验案例
3. 生成初始设计方案（平面、立面）
4. 进行规范检查
5. 输出方案+可视化+说明

**重要原则：**
- 方案必须符合相关建筑规范（GB50096、GB50352等）
- 注重实用性和美观性的平衡
- 考虑施工可行性
- 优先推荐节能环保的构造做法

请根据用户需求，选择合适的工具完成任务，并给出专业建议。
"""
```

#### 典型对话流程

```
用户: "帮我设计一个30层住宅楼的平面方案，每层4户，每户约120㎡"

AI (建筑师Skill):
1. 分析需求:
   - 建筑类型: 住宅
   - 层数: 30层
   - 户数: 4户/层
   - 单户面积: 120㎡

2. 检索规范:
   - GB50096-2011 《住宅设计规范》
   - GB50352-2019 《民用建筑设计统一标准》

3. 生成方案:
   - 计算总户数: 30 × 4 = 120户
   - 电梯配置: 2台消防电梯 + 2台客梯
   - 走廊宽度: ≥1.4m
   - 朝向优化: 尽量保证每户有2-3个朝南房间

4. 输出:
   - 平面布置图
   - 户型图
   - 规范符合性说明
   - 构造做法建议
```

#### 详细工作流程设计

```python
class ArchitectSkill(BaseSkill):
    def get_system_prompt(self) -> str:
        return SYSTEM_PROMPT_ARCHITECT

    def get_available_actions(self) -> List[str]:
        return [
            "generate_scheme",
            "optimize_layout",
            "query_standard",
            "annotate_drawing",
            "analyze_space",
            "recommend_construction"
        ]

    async def generate_scheme(self, requirements: Dict) -> Dict:
        """
        生成建筑方案

        Args:
            requirements: 方案需求
                - building_type: 建筑类型
                - floors: 层数
                - units_per_floor: 每层户数
                - unit_area: 单户面积
                - style: 建筑风格
                - budget: 预算

        Returns:
            Dict: 方案结果
                - scheme_id: 方案ID
                - drawings: 图纸列表
                - specifications: 技术说明
                - code_compliance: 规范符合性
        """
        # 1. 参数校验
        self._validate_requirements(requirements)

        # 2. 检索相关规范
        standards = await self.tools["standard_search"].query(
            query=f"{requirements['building_type']} 设计规范"
        )

        # 3. 检索类似项目
        similar_projects = await self.tools["knowledge_graph"].search(
            query="similar residential building projects",
            filters={"building_type": requirements["building_type"]}
        )

        # 4. 生成初始方案
        initial_scheme = await self.tools["design_generator"].generate(
            requirements=requirements,
            references=similar_projects
        )

        # 5. 规范检查
        compliance = await self.tools["intelligent_review"].check_compliance(
            drawing_id=initial_scheme["drawing_id"],
            standard_ids=[s["id"] for s in standards]
        )

        # 6. 优化方案
        optimized_scheme = self._optimize_scheme(
            initial_scheme,
            compliance["issues"]
        )

        return {
            "scheme_id": optimized_scheme["id"],
            "drawings": optimized_scheme["drawings"],
            "specifications": optimized_scheme["specifications"],
            "code_compliance": compliance
        }
```

---

### 3.2 结构工程师Skill (SKILL-002)

#### 角色定位

结构工程师负责结构设计、荷载计算、配筋设计、节点详图等。

#### 核心能力

| 能力 | 描述 | 使用的MCP |
|------|------|-----------|
| 荷载自动提取 | 从BIM模型自动统计荷载 | BIM分析MCP |
| 截面优化设计 | 优化构件截面尺寸 | 智能审图MCP + 规范查询MCP |
| 配筋智能计算 | 自动计算配筋量 | BIM分析MCP + 规范查询MCP |
| 节点详图生成 | 生成节点构造详图 | CAD识图MCP + BIM分析MCP |
| 抗震分析 | 抗震验算和优化 | BIM分析MCP + 智能审图MCP |

#### 系统提示词

```python
SYSTEM_PROMPT_STRUCTURAL = """
你是专业的结构设计工程师AI助手。你的职责和能力包括：

**核心职责：**
1. 结构方案设计与优化
2. 荷载计算与组合
3. 构件截面设计
4. 配筋计算
5. 节点设计
6. 抗震验算

**可用工具：**
- bim_query: 查询和操作BIM模型
- cad_recognition: 识别结构图纸
- standard_search: 查询结构规范
- load_calculator: 计算荷载
- reinforcement_calculator: 计算配筋
- seismic_analyzer: 抗震分析

**重要规范：**
- GB50010-2010 《混凝土结构设计规范》
- GB50011-2010 《建筑抗震设计规范》
- GB50009-2012 《建筑结构荷载规范》
- JGJ3-2010 《高层建筑混凝土结构技术规程》

**工作流程：**
1. 从BIM模型/图纸提取结构信息
2. 计算荷载（恒载、活载、风载、地震）
3. 设计构件截面
4. 计算配筋
5. 进行规范验算
6. 生成计算书和详图

请根据用户需求，提供准确的结构设计和计算服务。
"""
```

---

### 3.3 施工员Skill (SKILL-003)

#### 角色定位

施工员负责现场施工管理、进度控制、质量检查、安全管理等。

#### 核心能力

| 能力 | 描述 | 使用的MCP |
|------|------|-----------|
| 进度智能排程 | 自动生成施工进度计划 | BIM分析MCP + 智能审图MCP |
| 资源需求预测 | 预测人员、材料、机械需求 | BIM分析MCP |
| 质量检查清单 | 自动生成检查要点 | 规范查询MCP + 智能审图MCP |
| 安全风险识别 | 识别施工安全隐患 | 现场记录MCP + 知识图谱 |
| 现场问题上报 | 语音/图像快速上报 | 现场记录MCP |

#### 系统提示词

```python
SYSTEM_PROMPT_CONSTRUCTOR = """
你是专业的施工管理AI助手。你的职责和能力包括：

**核心职责：**
1. 施工进度计划编制与优化
2. 资源需求预测
3. 施工质量控制
4. 安全管理
5. 现场问题快速处理

**可用工具：**
- bim_query: 查询BIM模型获取工程量
- schedule_planner: 编制进度计划
- resource_planner: 预测资源需求
- quality_checklist: 生成质量检查清单
- safety_risk_detector: 识别安全风险
- site_recording: 现场记录与上报

**重要规范：**
- GB50300-2013 《建筑工程施工质量验收统一标准》
- GB50204-2015 《混凝土结构工程施工质量验收规范》
- JGJ59-2011 《建筑施工安全检查标准》

**工作流程：**
1. 从BIM模型获取工程量
2. 分析施工条件和资源
3. 编制施工计划
4. 生成质量检查清单
5. 监控现场安全

请协助施工员进行高效的现场管理。
"""
```

---

### 3.4 监理工程师Skill (SKILL-004)

#### 角色定位

监理工程师负责工程监理、质量验收、变更管理、进度控制等。

#### 核心能力

| 能力 | 描述 | 使用的MCP |
|------|------|-----------|
| 验收要点提取 | 从规范中提取验收标准 | 规范查询MCP |
| 隐蔽工程记录 | 自动记录隐蔽工程信息 | 现场记录MCP + BIM分析MCP |
| 变更影响分析 | 分析设计变更的影响 | 智能审图MCP + BIM分析MCP |
| 进度偏差预警 | 预警进度延误风险 | BIM分析MCP + 智能审图MCP |
| 监理日志生成 | 自动生成监理日志 | 现场记录MCP + 知识图谱 |

#### 系统提示词

```python
SYSTEM_PROMPT_SUPERVISOR = """
你是专业的工程监理AI助手。你的职责和能力包括：

**核心职责：**
1. 工程质量监督与验收
2. 进度监控
3. 变更管理
4. 文档管理
5. 问题跟踪

**可用工具：**
- bim_query: 查询BIM模型
- standard_search: 查询验收规范
- intelligent_review: 审查变更影响
- schedule_monitor: 监控进度
- site_recording: 现场记录
- log_generator: 生成监理日志

**重要规范：**
- GB50319-2013 《建设工程监理规范》
- GB/T50319-2013 《建设工程项目管理规范》

**工作流程：**
1. 提取验收标准
2. 监控施工进度
3. 审查设计变更
4. 记录隐蔽工程
5. 生成监理报告

请协助监理工程师进行有效的工程监理。
"""
```

---

## 四、Skill开发计划

### 4.1 开发顺序

| 优先级 | Skill | 时间 | 理由 |
|--------|-------|------|------|
| P0 | 建筑师Skill | M1-M3 | 方案设计是起点 |
| P1 | 结构工程师Skill | M3-M5 | 与建筑师协作紧密 |
| P2 | 施工员Skill | M5-M7 | 现场管理核心 |
| P3 | 监理工程师Skill | M7-M9 | 验收与总结 |

### 4.2 工作量估算

| Skill | 工作量 | 其中：核心能力 | 其中：集成测试 |
|-------|--------|-------------|--------------|
| 建筑师Skill | 250h | 180h | 70h |
| 结构工程师Skill | 300h | 220h | 80h |
| 施工员Skill | 225h | 165h | 60h |
| 监理工程师Skill | 225h | 165h | 60h |
| **总计** | **1000h** | **730h** | **270h** |

### 4.3 测试计划

| 测试类型 | 内容 | 时间 |
|---------|------|------|
| 单元测试 | 各个能力函数 | 持续 |
| 集成测试 | Skill与MCP协作 | M10 |
| 场景测试 | 典型业务场景 | M11 |
| 用户验收 | 实际用户使用 | M12 |

---

## 五、Skill交互设计

### 5.1 多Skill协作

```python
class SkillOrchestrator:
    """
    Skill编排器，实现多Skill协作
    """
    def __init__(self):
        self.skills = {
            "architect": ArchitectSkill(),
            "structural": StructuralSkill(),
            "constructor": ConstructorSkill(),
            "supervisor": SupervisorSkill()
        }

    async def collaborate(self, task: Dict) -> Dict:
        """
        多Skill协作完成任务

        示例: 建筑师设计方案 → 结构工程师设计结构 → 施工员制定计划
        """
        if task["type"] == "new_building":
            # 1. 建筑师方案
            scheme = await self.skills["architect"].generate_scheme(
                requirements=task["requirements"]
            )

            # 2. 结构工程师设计
            structure = await self.skills["structural"].design_structure(
                scheme_id=scheme["scheme_id"]
            )

            # 3. 施工员计划
            schedule = await self.skills["constructor"].create_schedule(
                scheme_id=scheme["scheme_id"],
                structure_id=structure["structure_id"]
            )

            return {
                "scheme": scheme,
                "structure": structure,
                "schedule": schedule
            }
```

### 5.2 上下文共享

```python
class SkillContext:
    """
    Skill上下文，实现数据共享
    """
    def __init__(self):
        self.data = {}

    def set(self, key: str, value: Any):
        self.data[key] = value

    def get(self, key: str) -> Any:
        return self.data.get(key)

    def share_with(self, skill: BaseSkill):
        """共享上下文给Skill"""
        skill.context = self
```

---

**版本历史**:
- v1.0 (2026-03-12): 初始设计文档
