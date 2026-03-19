# 🛡️ 安全管理术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- DECORATION_TERMINOLOGY.md v1.0
- MECHANICAL_ELECTRICAL_TERMINOLOGY.md v1.0
- QUALITY_INSPECTION_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、安全管理术语概述

### 1.1 安全管理术语分类

安全管理术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **安全防护** | 施工现场安全防护措施 | 15+ |
| **安全管理** | 施工安全管理体系 | 15+ |
| **安全培训** | 施工人员安全培训教育 | 10+ |
| **应急处理** | 突发事件应急处理 | 10+ |
| **总计** | - | 50+ |

---

## 二、安全防护术语

### 2.1 术语层次结构

```
安全防护
├── 高处作业防护
│   ├── 临边防护
│   ├── 洞口防护
│   └── 攀登作业防护
├── 临时用电防护
│   ├── 配电箱防护
│   ├── 线路防护
│   └── 接地防护
├── 机械设备防护
│   ├── 塔吊防护
│   ├── 施工电梯防护
│   └── 小型机具防护
└── 消防安全防护
    ├── 消防设施配置
    ├── 动火作业防护
    └── 易燃易爆品防护
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 安全防护顶层概念 ===
con-skos:SafetyProtection a skos:Concept ;
    skos:prefLabel "安全防护"@zh ;
    skos:definition "施工现场安全防护措施的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:HeightWorkProtection, con-skos:TemporaryElectricalProtection,
                  con-skos:MechanicalProtection, con-skos:FireSafetyProtection .

# === 高处作业防护 ===
con-skos:HeightWorkProtection a skos:Concept ;
    skos:prefLabel "高处作业防护"@zh ;
    skos:definition "高处作业安全防护措施的实施过程"@zh ;
    skos:broader con-skos:SafetyProtection ;
    skos:narrower con-skos:EdgeProtection, con-skos:OpeningProtection,
                  con-skos:ClimbingWorkProtection .

# 临边防护
con-skos:EdgeProtection a skos:Concept ;
    skos:prefLabel "临边防护"@zh ;
    skos:definition "施工现场临边部位安全防护措施的实施过程"@zh ;
    skos:broader con-skos:HeightWorkProtection ;
    skos:relatedMatch con-skos:Guardrail, con-skos:SafetyNet ;
    con:protectionMethod "防护栏杆、安全网、挡脚板" ;
    con:protectionStandard "JGJ 80" .

# 洞口防护
con-skos:OpeningProtection a skos:Concept ;
    skos:prefLabel "洞口防护"@zh ;
    skos:definition "施工现场洞口部位安全防护措施的实施过程"@zh ;
    skos:broader con-skos:HeightWorkProtection ;
    skos:relatedMatch con-skos:CoverPlate, con-skos:SafetyNet ;
    con:protectionMethod "盖板、防护栏杆、安全网" ;
    con:protectionStandard "JGJ 80" .

# 攀登作业防护
con-skos:ClimbingWorkProtection a skos:Concept ;
    skos:prefLabel "攀登作业防护"@zh ;
    skos:definition "攀登作业安全防护措施的实施过程"@zh ;
    skos:broader con-skos:HeightWorkProtection ;
    skos:relatedMatch con-skos:SafetyBelt, con-skos:SafetyLadder ;
    con:protectionMethod "安全带、防滑鞋、安全绳" ;
    con:protectionStandard "JGJ 80" .

# === 临时用电防护 ===
con-skos:TemporaryElectricalProtection a skos:Concept ;
    skos:prefLabel "临时用电防护"@zh ;
    skos:definition "施工现场临时用电安全防护措施的实施过程"@zh ;
    skos:broader con-skos:SafetyProtection ;
    skos:narrower con-skos:DistributionBoxProtection, con-skos:WiringProtection,
                  con-skos:GroundingProtection .

# 配电箱防护
con-skos:DistributionBoxProtection a skos:Concept ;
    skos:prefLabel "配电箱防护"@zh ;
    skos:definition "配电箱安全防护措施的实施过程"@zh ;
    skos:broader con-skos:TemporaryElectricalProtection ;
    skos:relatedMatch con-skos:DistributionBox, con-skos:Lockout ;
    con:protectionMethod "上锁、防雨、防触电" ;
    con:protectionStandard "JGJ 46" .

# 线路防护
con-skos:WiringProtection a skos:Concept ;
    skos:prefLabel "线路防护"@zh ;
    skos:definition "临时用电线路安全防护措施的实施过程"@zh ;
    skos:broader con-skos:TemporaryElectricalProtection ;
    skos:relatedMatch con-skos:Cable, con-skos:Conduit ;
    con:protectionMethod "架空敷设、埋地敷设、穿管保护" ;
    con:protectionStandard "JGJ 46" .

# 接地防护
con-skos:GroundingProtection a skos:Concept ;
    skos:prefLabel "接地防护"@zh ;
    skos:definition "临时用电系统接地安全防护措施的实施过程"@zh ;
    skos:broader con-skos:TemporaryElectricalProtection ;
    skos:relatedMatch con-skos:GroundingElectrode, con-skos:GroundingWire ;
    con:protectionMethod "接地电阻检测、接地系统连接" ;
    con:protectionStandard "JGJ 46" .

# === 机械设备防护 ===
con-skos:MechanicalProtection a skos:Concept ;
    skos:prefLabel "机械设备防护"@zh ;
    skos:definition "施工机械设备安全防护措施的实施过程"@zh ;
    skos:broader con-skos:SafetyProtection ;
    skos:narrower con-skos:TowerCraneProtection, con-skos:ConstructionElevatorProtection,
                  con-skos:SmallToolProtection .

# 塔吊防护
con-skos:TowerCraneProtection a skos:Concept ;
    skos:prefLabel "塔吊防护"@zh ;
    skos:definition "塔式起重机安全防护措施的实施过程"@zh ;
    skos:broader con-skos:MechanicalProtection ;
    skos:relatedMatch con-skos:TowerCrane, con-skos:LimitSwitch, con-skos:AntiDropDevice ;
    con:protectionMethod "力矩限制器、起重量限制器、防坠安全器" ;
    con:protectionStandard "GB 5144" .

# 施工电梯防护
con-skos:ConstructionElevatorProtection a skos:Concept ;
    skos:prefLabel "施工电梯防护"@zh ;
    skos:definition "施工电梯安全防护措施的实施过程"@zh ;
    skos:broader con-skos:MechanicalProtection ;
    skos:relatedMatch con-skos:ConstructionElevator, con-skos:SafetyDevice ;
    con:protectionMethod "防坠安全器、限位器、安全门" ;
    con:protectionStandard "GB 10055" .

# 小型机具防护
con-skos:SmallToolProtection a skos:Concept ;
    skos:prefLabel "小型机具防护"@zh ;
    skos:definition "小型施工机具安全防护措施的实施过程"@zh ;
    skos:broader con-skos:MechanicalProtection ;
    skos:relatedMatch con-skos:Grinder, con-skos:Cutter, con-skos:Drill ;
    con:protectionMethod "防护罩、绝缘防护、接地" ;
    con:protectionStandard "JGJ 33" .

# === 消防安全防护 ===
con-skos:FireSafetyProtection a skos:Concept ;
    skos:prefLabel "消防安全防护"@zh ;
    skos:definition "施工现场消防安全防护措施的实施过程"@zh ;
    skos:broader con-skos:SafetyProtection ;
    skos:narrower con-skos:FireEquipmentConfiguration, con-skos:HotWorkProtection,
                  con-skos:FlammableProtection .

# 消防设施配置
con-skos:FireEquipmentConfiguration a skos:Concept ;
    skos:prefLabel "消防设施配置"@zh ;
    skos:definition "施工现场消防设施配置的实施过程"@zh ;
    skos:broader con-skos:FireSafetyProtection ;
    skos:relatedMatch con-skos:FireExtinguisher, con-skos:FireHydrant, con-skos:WaterTank ;
    con:protectionMethod "灭火器、消防水、消防沙" ;
    con:protectionStandard "GB 50720" .

# 动火作业防护
con-skos:HotWorkProtection a skos:Concept ;
    skos:prefLabel "动火作业防护"@zh ;
    skos:definition "动火作业安全防护措施的实施过程"@zh ;
    skos:broader con-skos:FireSafetyProtection ;
    skos:relatedMatch con-skos:Welding, con-skos:Cutting ;
    con:protectionMethod "动火证、监护人、灭火器" ;
    con:protectionStandard "GB 30871" .

# 易燃易爆品防护
con-skos:FlammableProtection a skos:Concept ;
    skos:prefLabel "易燃易爆品防护"@zh ;
    skos:definition "易燃易爆品安全防护措施的实施过程"@zh ;
    skos:broader con-skos:FireSafetyProtection ;
    skos:relatedMatch con-skos:FlammableMaterial, con-skos:ExplosiveMaterial ;
    con:protectionMethod "分类存放、远离火源、专人管理" ;
    con:protectionStandard "GB 50016" .
```

---

## 三、安全管理术语

### 3.1 术语层次结构

```
安全管理
├── 安全责任制
│   ├── 安全责任书
│   ├── 安全奖惩
│   └── 安全检查
├── 安全计划
│   ├── 安全施工方案
│   ├── 安全技术交底
│   └── 安全风险评估
├── 安全监督
│   ├── 安全巡视
│   ├── 安全整改
│   └── 安全事故处理
└── 文明施工
    ├── 施工现场管理
    ├── 施工扬尘控制
    └── 施工噪音控制
```

### 3.2 术语定义

```turtle
# === 安全管理顶层概念 ===
con-skos:SafetyManagement a skos:Concept ;
    skos:prefLabel "安全管理"@zh ;
    skos:definition "施工安全管理的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:SafetyResponsibilitySystem, con-skos:SafetyPlan,
                  con-skos:SafetySupervision, con-skos:CivilizedConstruction .

# === 安全责任制 ===
con-skos:SafetyResponsibilitySystem a skos:Concept ;
    skos:prefLabel "安全责任制"@zh ;
    skos:definition "施工安全责任制的实施过程"@zh ;
    skos:broader con-skos:SafetyManagement ;
    skos:narrower con-skos:SafetyResponsibilityLetter, con-skos:SafetyRewardPunishment,
                  con-skos:SafetyInspection .

# 安全责任书
con-skos:SafetyResponsibilityLetter a skos:Concept ;
    skos:prefLabel "安全责任书"@zh ;
    skos:definition "安全责任书的签订和管理过程"@zh ;
    skos:broader con-skos:SafetyResponsibilitySystem ;
    skos:relatedMatch con-skos:SafetyContract ;
    con:managementMethod "签订责任书、明确责任、考核评价" ;
    con:managementStandard "JGJ 59" .

# 安全奖惩
con-skos:SafetyRewardPunishment a skos:Concept ;
    skos:prefLabel "安全奖惩"@zh ;
    skos:definition "安全奖惩制度的实施过程"@zh ;
    skos:broader con-skos:SafetyResponsibilitySystem ;
    skos:relatedMatch con-skos:SafetyReward, con-skos:SafetyPenalty ;
    con:managementMethod "安全奖励、安全处罚" ;
    con:managementStandard "JGJ 59" .

# 安全检查
con-skos:SafetyInspection a skos:Concept ;
    skos:prefLabel "安全检查"@zh ;
    skos:definition "施工现场安全检查的实施过程"@zh ;
    skos:broader con-skos:SafetyResponsibilitySystem ;
    skos:relatedMatch con-skos:SafetyCheck ;
    con:managementMethod "定期检查、专项检查、季节性检查" ;
    con:managementStandard "JGJ 59" .

# === 安全计划 ===
con-skos:SafetyPlan a skos:Concept ;
    skos:prefLabel "安全计划"@zh ;
    skos:definition "施工安全计划的制定和实施过程"@zh ;
    skos:broader con-skos:SafetyManagement ;
    skos:narrower con-skos:SafetyConstructionScheme, con-skos:SafetyTechnicalDisclosure,
                  con-skos:SafetyRiskAssessment .

# 安全施工方案
con-skos:SafetyConstructionScheme a skos:Concept ;
    skos:prefLabel "安全施工方案"@zh ;
    skos:definition "安全施工方案的编制和实施过程"@zh ;
    skos:broader con-skos:SafetyPlan ;
    skos:relatedMatch con-skos:ConstructionScheme ;
    con:managementMethod "方案编制、专家论证、方案实施" ;
    con:managementStandard "JGJ 59" .

# 安全技术交底
con-skos:SafetyTechnicalDisclosure a skos:Concept ;
    skos:prefLabel "安全技术交底"@zh ;
    skos:definition "安全技术交底的实施过程"@zh ;
    skos:broader con-skos:SafetyPlan ;
    skos:relatedMatch con-skos:TechnicalDisclosure ;
    con:managementMethod "书面交底、口头交底、现场交底" ;
    con:managementStandard "JGJ 59" .

# 安全风险评估
con-skos:SafetyRiskAssessment a skos:Concept ;
    skos:prefLabel "安全风险评估"@zh ;
    skos:definition "施工安全风险评估的实施过程"@zh ;
    skos:broader con-skos:SafetyPlan ;
    skos:relatedMatch con-skos:RiskAssessment ;
    con:managementMethod "风险识别、风险分析、风险评价" ;
    con:managementStandard "GB/T 23694" .

# === 安全监督 ===
con-skos:SafetySupervision a skos:Concept ;
    skos:prefLabel "安全监督"@zh ;
    skos:definition "施工安全监督的实施过程"@zh ;
    skos:broader con-skos:SafetyManagement ;
    skos:narrower con-skos:SafetyPatrol, con-skos:SafetyRectification,
                  con-skos:SafetyAccidentHandling .

# 安全巡视
con-skos:SafetyPatrol a skos:Concept ;
    skos:prefLabel "安全巡视"@zh ;
    skos:definition "施工现场安全巡视的实施过程"@zh ;
    skos:broader con-skos:SafetySupervision ;
    skos:relatedMatch con-skos:SafetySupervisor ;
    con:managementMethod "日常巡视、专项巡视" ;
    con:managementStandard "JGJ 59" .

# 安全整改
con-skos:SafetyRectification a skos:Concept ;
    skos:prefLabel "安全整改"@zh ;
    skos:definition "安全隐患整改的实施过程"@zh ;
    skos:broader con-skos:SafetySupervision ;
    skos:relatedMatch con-skos:SafetyHazard ;
    con:managementMethod "隐患识别、整改措施、整改验收" ;
    con:managementStandard "JGJ 59" .

# 安全事故处理
con-skos:SafetyAccidentHandling a skos:Concept ;
    skos:prefLabel "安全事故处理"@zh ;
    skos:definition "安全事故调查处理的过程"@zh ;
    skos:broader con-skos:SafetySupervision ;
    skos:relatedMatch con-skos:SafetyAccident ;
    con:managementMethod "事故报告、事故调查、事故处理" ;
    con:managementStandard "GB 6441" .

# === 文明施工 ===
con-skos:CivilizedConstruction a skos:Concept ;
    skos:prefLabel "文明施工"@zh ;
    skos:definition "施工现场文明施工的实施过程"@zh ;
    skos:broader con-skos:SafetyManagement ;
    skos:narrower con-skos:ConstructionSiteManagement, con-skos:DustControl,
                  con-skos:NoiseControl .

# 施工现场管理
con-skos:ConstructionSiteManagement a skos:Concept ;
    skos:prefLabel "施工现场管理"@zh ;
    skos:definition "施工现场管理的实施过程"@zh ;
    skos:broader con-skos:CivilizedConstruction ;
    skos:relatedMatch con-skos:ConstructionSite ;
    con:managementMethod "现场布置、材料堆放、临时设施" ;
    con:managementStandard "JGJ 59" .

# 施工扬尘控制
con-skos:DustControl a skos:Concept ;
    skos:prefLabel "施工扬尘控制"@zh ;
    skos:definition "施工扬尘控制的实施过程"@zh ;
    skos:broader con-skos:CivilizedConstruction ;
    skos:relatedMatch con-skos:Dust, con-skos:Sprinkler ;
    con:managementMethod "洒水降尘、覆盖、冲洗" ;
    con:managementStandard "JGJ 59" .

# 施工噪音控制
con-skos:NoiseControl a skos:Concept ;
    skos:prefLabel "施工噪音控制"@zh ;
    skos:definition "施工噪音控制的实施过程"@zh ;
    skos:broader con-skos:CivilizedConstruction ;
    skos:relatedMatch con-skos:Noise, con-skos:SoundBarrier ;
    con:managementMethod "隔音、降噪、限制作业时间" ;
    con:managementStandard "GB 12523" .
```

---

## 四、安全培训术语

### 4.1 术语层次结构

```
安全培训
├── 安全教育
│   ├── 入场安全教育
│   ├── 岗前安全教育
│   └── 特种作业安全教育
├── 安全技能培训
│   ├── 高处作业培训
│   ├── 电气作业培训
│   └── 机械操作培训
└── 安全应急演练
    ├── 消防应急演练
    ├── 触电应急演练
    └── 坍塌应急演练
```

### 4.2 术语定义

```turtle
# === 安全培训顶层概念 ===
con-skos:SafetyTraining a skos:Concept ;
    skos:prefLabel "安全培训"@zh ;
    skos:definition "施工人员安全培训教育的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:SafetyEducation, con-skos:SafetySkillTraining,
                  con-skos:SafetyEmergencyDrill .

# === 安全教育 ===
con-skos:SafetyEducation a skos:Concept ;
    skos:prefLabel "安全教育"@zh ;
    skos:definition "施工安全教育的实施过程"@zh ;
    skos:broader con-skos:SafetyTraining ;
    skos:narrower con-skos:EntrySafetyEducation, con-skos:PreJobSafetyEducation,
                  con-skos:SpecialWorkSafetyEducation .

# 入场安全教育
con-skos:EntrySafetyEducation a skos:Concept ;
    skos:prefLabel "入场安全教育"@zh ;
    skos:definition "施工人员入场安全教育的实施过程"@zh ;
    skos:broader con-skos:SafetyEducation ;
    skos:relatedMatch con-skos:Worker ;
    con:trainingMethod "三级安全教育、安全考试" ;
    con:trainingStandard "JGJ 59" .

# 岗前安全教育
con-skos:PreJobSafetyEducation a skos:Concept ;
    skos:prefLabel "岗前安全教育"@zh ;
    skos:definition "岗前安全教育的实施过程"@zh ;
    skos:broader con-skos:SafetyEducation ;
    skos:relatedMatch con-skos:Worker ;
    con:trainingMethod "岗位安全规程培训、安全操作培训" ;
    con:trainingStandard "JGJ 59" .

# 特种作业安全教育
con-skos:SpecialWorkSafetyEducation a skos:Concept ;
    skos:prefLabel "特种作业安全教育"@zh ;
    skos:definition "特种作业安全教育的实施过程"@zh ;
    skos:broader con-skos:SafetyEducation ;
    skos:relatedMatch con-skos:SpecialWorker ;
    con:trainingMethod "持证上岗培训、专项安全培训" ;
    con:trainingStandard "JGJ 59" .

# === 安全技能培训 ===
con-skos:SafetySkillTraining a skos:Concept ;
    skos:prefLabel "安全技能培训"@zh ;
    skos:definition "安全技能培训的实施过程"@zh ;
    skos:broader con-skos:SafetyTraining ;
    skos:narrower con-skos:HeightWorkTraining, con-skos:ElectricalWorkTraining,
                  con-skos:MechanicalOperationTraining .

# 高处作业培训
con-skos:HeightWorkTraining a skos:Concept ;
    skos:prefLabel "高处作业培训"@zh ;
    skos:definition "高处作业安全技能培训的实施过程"@zh ;
    skos:broader con-skos:SafetySkillTraining ;
    skos:relatedMatch con-skos:HeightWork ;
    con:trainingMethod "高处作业规程培训、安全防护培训" ;
    con:trainingStandard "JGJ 80" .

# 电气作业培训
con-skos:ElectricalWorkTraining a skos:Concept ;
    skos:prefLabel "电气作业培训"@zh ;
    skos:definition "电气作业安全技能培训的实施过程"@zh ;
    skos:broader con-skos:SafetySkillTraining ;
    skos:relatedMatch con-skos:ElectricalWork ;
    con:trainingMethod "电气安全规程培训、安全操作培训" ;
    con:trainingStandard "JGJ 46" .

# 机械操作培训
con-skos:MechanicalOperationTraining a skos:Concept ;
    skos:prefLabel "机械操作培训"@zh ;
    skos:definition "机械操作安全技能培训的实施过程"@zh ;
    skos:broader con-skos:SafetySkillTraining ;
    skos:relatedMatch con-skos:MachineryOperation ;
    con:trainingMethod "机械操作规程培训、安全操作培训" ;
    con:trainingStandard "JGJ 33" .

# === 安全应急演练 ===
con-skos:SafetyEmergencyDrill a skos:Concept ;
    skos:prefLabel "安全应急演练"@zh ;
    skos:definition "安全应急演练的实施过程"@zh ;
    skos:broader con-skos:SafetyTraining ;
    skos:narrower con-skos:FireEmergencyDrill, con-skos:ElectricShockEmergencyDrill,
                  con-skos:CollapseEmergencyDrill .

# 消防应急演练
con-skos:FireEmergencyDrill a skos:Concept ;
    skos:prefLabel "消防应急演练"@zh ;
    skos:definition "消防应急演练的实施过程"@zh ;
    skos:broader con-skos:SafetyEmergencyDrill ;
    skos:relatedMatch con-skos:Fire, con-skos:Emergency ;
    con:drillMethod "火灾报警演练、灭火演练、疏散演练" ;
    con:drillStandard "GB 50720" .

# 触电应急演练
con-skos:ElectricShockEmergencyDrill a skos:Concept ;
    skos:prefLabel "触电应急演练"@zh ;
    skos:definition "触电应急演练的实施过程"@zh ;
    skos:broader con-skos:SafetyEmergencyDrill ;
    skos:relatedMatch con-skos:ElectricShock, con-skos:Emergency ;
    con:drillMethod "断电演练、急救演练" ;
    con:drillStandard "JGJ 46" .

# 坍塌应急演练
con-skos:CollapseEmergencyDrill a skos:Concept ;
    skos:prefLabel "坍塌应急演练"@zh ;
    skos:definition "坍塌应急演练的实施过程"@zh ;
    skos:broader con-skos:SafetyEmergencyDrill ;
    skos:relatedMatch con-skos:Collapse, con-skos:Emergency ;
    con:drillMethod "坍塌预防演练、应急疏散演练" ;
    con:drillStandard "GB 50497" .
```

---

## 五、应急处理术语

### 5.1 术语层次结构

```
应急处理
├── 应急预案
│   ├── 应急预案编制
│   ├── 应急预案评审
│   └── 应急预案演练
├── 应急响应
│   ├── 应急报警
│   ├── 人员疏散
│   └── 应急救援
├── 应急处置
│   ├── 伤员救护
│   ├── 现场保护
│   └── 事故调查
└── 应急物资
    ├── 应急设备
    ├── 应急药品
    └── 应急器材
```

### 5.2 术语定义

```turtle
# === 应急处理顶层概念 ===
con-skos:EmergencyHandling a skos:Concept ;
    skos:prefLabel "应急处理"@zh ;
    skos:definition "施工突发事件应急处理的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:EmergencyPlan, con-skos:EmergencyResponse,
                  con-skos:EmergencyDisposal, con-skos:EmergencySupplies .

# === 应急预案 ===
con-skos:EmergencyPlan a skos:Concept ;
    skos:prefLabel "应急预案"@zh ;
    skos:definition "应急预案的制定和实施过程"@zh ;
    skos:broader con-skos:EmergencyHandling ;
    skos:narrower con-skos:EmergencyPlanPreparation, con-skos:EmergencyPlanReview,
                  con-skos:EmergencyPlanDrill .

# 应急预案编制
con-skos:EmergencyPlanPreparation a skos:Concept ;
    skos:prefLabel "应急预案编制"@zh ;
    skos:definition "应急预案编制的实施过程"@zh ;
    skos:broader con-skos:EmergencyPlan ;
    skos:relatedMatch con-skos:EmergencyPlan ;
    con:preparationMethod "风险识别、预案编制、预案审批" ;
    con:preparationStandard "GB/T 29639" .

# 应急预案评审
con-skos:EmergencyPlanReview a skos:Concept ;
    skos:prefLabel "应急预案评审"@zh ;
    skos:definition "应急预案评审的实施过程"@zh ;
    skos:broader con-skos:EmergencyPlan ;
    skos:relatedMatch con-skos:EmergencyPlan ;
    con:reviewMethod "预案审查、专家评审、修订完善" ;
    con:reviewStandard "GB/T 29639" .

# 应急预案演练
con-skos:EmergencyPlanDrill a skos:Concept ;
    skos:prefLabel "应急预案演练"@zh ;
    skos:definition "应急预案演练的实施过程"@zh ;
    skos:broader con-skos:EmergencyPlan ;
    skos:relatedMatch con-skos:EmergencyPlan, con-skos:Drill ;
    con:drillMethod "桌面演练、实战演练" ;
    con:drillStandard "GB/T 29639" .

# === 应急响应 ===
con-skos:EmergencyResponse a skos:Concept ;
    skos:prefLabel "应急响应"@zh ;
    skos:definition "突发事件应急响应的实施过程"@zh ;
    skos:broader con-skos:EmergencyHandling ;
    skos:narrower con-skos:EmergencyAlarm, con-skos:PersonnelEvacuation,
                  con-skos:EmergencyRescue .

# 应急报警
con-skos:EmergencyAlarm a skos:Concept ;
    skos:prefLabel "应急报警"@zh ;
    skos:definition "突发事件应急报警的实施过程"@zh ;
    skos:broader con-skos:EmergencyResponse ;
    skos:relatedMatch con-skos:AlarmSystem, con-skos:EmergencyCall ;
    con:responseMethod "电话报警、系统报警" ;
    con:responseStandard "GB/T 29639" .

# 人员疏散
con-skos:PersonnelEvacuation a skos:Concept ;
    skos:prefLabel "人员疏散"@zh ;
    skos:definition "突发事件人员疏散的实施过程"@zh ;
    skos:broader con-skos:EmergencyResponse ;
    skos:relatedMatch con-skos:EvacuationRoute, con-skos:AssemblyPoint ;
    con:responseMethod "组织疏散、引导疏散、清点人数" ;
    con:responseStandard "GB/T 29639" .

# 应急救援
con-skos:EmergencyRescue a skos:Concept ;
    skos:prefLabel "应急救援"@zh ;
    skos:definition "突发事件应急救援的实施过程"@zh ;
    skos:broader con-skos:EmergencyResponse ;
    skos:relatedMatch con-skos:RescueTeam, con-skos:RescueEquipment ;
    con:responseMethod "现场救援、医疗救护" ;
    con:responseStandard "GB/T 29639" .

# === 应急处置 ===
con-skos:EmergencyDisposal a skos:Concept ;
    skos:prefLabel "应急处置"@zh ;
    skos:definition "突发事件应急处置的实施过程"@zh ;
    skos:broader con-skos:EmergencyHandling ;
    skos:narrower con-skos:WoundedRescue, con-skos:SceneProtection,
                  con-skos:AccidentInvestigation .

# 伤员救护
con-skos:WoundedRescue a skos:Concept ;
    skos:prefLabel "伤员救护"@zh ;
    skos:definition "伤员救护的实施过程"@zh ;
    skos:broader con-skos:EmergencyDisposal ;
    skos:relatedMatch con-skos:FirstAid, con-skos:MedicalTeam ;
    con:disposalMethod "现场急救、送医治疗" ;
    con:disposalStandard "GB/T 29639" .

# 现场保护
con-skos:SceneProtection a skos:Concept ;
    skos:prefLabel "现场保护"@zh ;
    skos:definition "突发事件现场保护的实施过程"@zh ;
    skos:broader con-skos:EmergencyDisposal ;
    skos:relatedMatch con-skos:AccidentScene, con-skos:SceneCordon ;
    con:disposalMethod "现场封锁、证据保存" ;
    con:disposalStandard "GB/T 29639" .

# 事故调查
con-skos:AccidentInvestigation a skos:Concept ;
    skos:prefLabel "事故调查"@zh ;
    skos:definition "事故调查的实施过程"@zh ;
    skos:broader con-skos:EmergencyDisposal ;
    skos:relatedMatch con-skos:AccidentInvestigationTeam ;
    con:disposalMethod "现场勘查、原因分析、责任认定" ;
    con:disposalStandard "GB 6441" .

# === 应急物资 ===
con-skos:EmergencySupplies a skos:Concept ;
    skos:prefLabel "应急物资"@zh ;
    skos:definition "应急物资配置和管理的实施过程"@zh ;
    skos:broader con-skos:EmergencyHandling ;
    skos:narrower con-skos:EmergencyEquipment, con-skos:EmergencyMedicine,
                  con-skos:EmergencyEquipment2 .

# 应急设备
con-skos:EmergencyEquipment a skos:Concept ;
    skos:prefLabel "应急设备"@zh ;
    skos:definition "应急设备配置和管理的实施过程"@zh ;
    skos:broader con-skos:EmergencySupplies ;
    skos:relatedMatch con-skos:FireExtinguisher, con-skos:FirstAidKit, con-skos:RescueEquipment ;
    con:managementMethod "设备配置、设备维护、设备检查" ;
    con:managementStandard "GB/T 29639" .

# 应急药品
con-skos:EmergencyMedicine a skos:Concept ;
    skos:prefLabel "应急药品"@zh ;
    skos:definition "应急药品配置和管理的实施过程"@zh ;
    skos:broader con-skos:EmergencySupplies ;
    skos:relatedMatch con-skos:FirstAidKit, con-skos:Medicine ;
    con:managementMethod "药品配置、药品管理、药品更换" ;
    con:managementStandard "GB/T 29639" .

# 应急器材
con-skos:EmergencyEquipment2 a skos:Concept ;
    skos:prefLabel "应急器材"@zh ;
    skos:definition "应急器材配置和管理的实施过程"@zh ;
    skos:broader con-skos:EmergencySupplies ;
    skos:relatedMatch con-skos:SafetyHelmet, con-skos:SafetyBelt, con-skos:SafetyNet ;
    con:managementMethod "器材配置、器材管理、器材检查" ;
    con:managementStandard "GB/T 29639" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 安全防护 | 12 |
| 安全管理 | 12 |
| 安全培训 | 9 |
| 应急处理 | 12 |
| **总计** | **45** |

### 6.2 术语属性统计

每个安全管理术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- protectionMethod/managementMethod/trainingMethod/drillMethod/preparationMethod/reviewMethod/responseMethod/disposalMethod：方法
- protectionStandard/managementStandard/trainingStandard/drillStandard/preparationStandard/reviewStandard/responseStandard/disposalStandard：标准

---

## 七、安全标准映射

### 7.1 主要安全标准

| 标准名称 | 标准号 | 适用范围 |
|---------|-------|---------|
| 建筑施工安全检查标准 | JGJ 59 | 建筑施工安全检查 |
| 高处作业安全技术规范 | JGJ 80 | 高处作业安全 |
| 临时用电安全技术规范 | JGJ 46 | 临时用电安全 |
| 建筑机械使用安全技术规程 | JGJ 33 | 建筑机械安全 |
| 塔式起重机安全规程 | GB 5144 | 塔吊安全 |
| 施工升降机安全规程 | GB 10055 | 施工电梯安全 |
| 建设工程施工现场消防安全技术规范 | GB 50720 | 消防安全 |
| 建筑施工场界环境噪声排放标准 | GB 12523 | 噪声控制 |
| 生产安全事故报告和调查处理条例 | GB 6441 | 事故处理 |
| 生产安全事故应急预案管理办法 | GB/T 29639 | 应急预案 |
| 危险化学品安全管理条例 | GB 30871 | 危险化学品管理 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [x] 质量检测术语（56个）✅
- [x] 安全管理术语（45个）✅
- [ ] 屋面工程术语（10个）
- [ ] 室外工程术语（10个）
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将安全管理术语与以下内容进行映射：
- [ ] 与构件术语的映射（安全-构件关联）
- [ ] 与材料术语的映射（安全-材料关联）
- [ ] 与规范术语的映射（安全-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始安全管理术语扩展方案，45个术语

**下一步**:
- 定义屋面工程术语
- 定义室外工程术语
- 定义竣工验收术语
- 建立安全管理与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 08:20
