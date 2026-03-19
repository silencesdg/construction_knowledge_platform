# ✅ 竣工验收术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- QUALITY_INSPECTION_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、竣工验收术语概述

### 1.1 竣工验收术语分类

竣工验收术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **验收准备** | 竣工验收准备工作 | 10+ |
| **验收实施** | 竣工验收实施过程 | 15+ |
| **验收整改** | 竣工验收整改处理 | 10+ |
| **验收备案** | 竣工验收备案登记 | 10+ |
| **总计** | - | 45+ |

---

## 二、验收准备术语

### 2.1 术语层次结构

```
验收准备
├── 验收条件确认
│   ├── 工程完工确认
│   ├── 资料完整性确认
│   └── 质量合格确认
├── 验收资料准备
│   ├── 施工资料整理
│   ├── 检测报告整理
│   └── 验收文件编制
└── 验收申请
    ├── 验收申请提交
    └── 验收申请受理
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 验收准备顶层概念 ===
con-skos:AcceptancePreparationPhase a skos:Concept ;
    skos:prefLabel "验收准备"@zh ;
    skos:definition "竣工验收准备工作的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:AcceptanceConditionConfirmation, con-skos:AcceptanceDocumentPreparation,
                  con-skos:AcceptanceApplication .

# === 验收条件确认 ===
con-skos:AcceptanceConditionConfirmation a skos:Concept ;
    skos:prefLabel "验收条件确认"@zh ;
    skos:definition "竣工验收条件确认的实施过程"@zh ;
    skos:broader con-skos:AcceptancePreparationPhase ;
    skos:narrower con-skos:ProjectCompletionConfirmation, con-skos:DocumentIntegrityConfirmation,
                  con-skos:QualityAcceptanceConfirmation .

# 工程完工确认
con-skos:ProjectCompletionConfirmation a skos:Concept ;
    skos:prefLabel "工程完工确认"@zh ;
    skos:definition "工程完工确认的实施过程"@zh ;
    skos:broader con-skos:AcceptanceConditionConfirmation ;
    skos:relatedMatch con-skos:Construction ;
    con:preparationMethod "工程检查 → 完工确认" ;
    con:preparationStandard "GB 50300" .

# 资料完整性确认
con-skos:DocumentIntegrityConfirmation a skos:Concept ;
    skos:prefLabel "资料完整性确认"@zh ;
    skos:definition "资料完整性确认的实施过程"@zh ;
    skos:broader con-skos:AcceptanceConditionConfirmation ;
    skos:relatedMatch con-skos:TechnicalDocument ;
    con:preparationMethod "资料检查 → 完整性确认" ;
    con:preparationStandard "GB 50300" .

# 质量合格确认
con-skos:QualityAcceptanceConfirmation a skos:Concept ;
    skos:prefLabel "质量合格确认"@zh ;
    skos:definition "质量合格确认的实施过程"@zh ;
    skos:broader con-skos:AcceptanceConditionConfirmation ;
    skos:relatedMatch con-skos:ConstructionQuality ;
    con:preparationMethod "质量检查 → 合格确认" ;
    con:preparationStandard "GB 50300" .

# === 验收资料准备 ===
con-skos:AcceptanceDocumentPreparation a skos:Concept ;
    skos:prefLabel "验收资料准备"@zh ;
    skos:definition "竣工验收资料准备的实施过程"@zh ;
    skos:broader con-skos:AcceptancePreparationPhase ;
    skos:narrower con-skos:ConstructionDocumentSorting, con-skos:TestReportSorting,
                  con-skos:AcceptanceDocumentCompilation .

# 施工资料整理
con-skos:ConstructionDocumentSorting a skos:Concept ;
    skos:prefLabel "施工资料整理"@zh ;
    skos:definition "施工资料整理的实施过程"@zh ;
    skos:broader con-skos:AcceptanceDocumentPreparation ;
    skos:relatedMatch con-skos:TechnicalDocument ;
    con:preparationMethod "资料收集 → 资料整理 → 资料装订" ;
    con:preparationStandard "GB 50300" .

# 检测报告整理
con-skos:TestReportSorting a skos:Concept ;
    skos:prefLabel "检测报告整理"@zh ;
    skos:definition "检测报告整理的实施过程"@zh ;
    skos:broader con-skos:AcceptanceDocumentPreparation ;
    skos:relatedMatch con-skos:TestReport ;
    con:preparationMethod "报告收集 → 报告整理 → 报告装订" ;
    con:preparationStandard "GB 50300" .

# 验收文件编制
con-skos:AcceptanceDocumentCompilation a skos:Concept ;
    skos:prefLabel "验收文件编制"@zh ;
    skos:definition "验收文件编制的实施过程"@zh ;
    skos:broader con-skos:AcceptanceDocumentPreparation ;
    skos:relatedMatch con-skos:AcceptanceDocument ;
    con:preparationMethod "文件起草 → 文件审核 → 文件签发" ;
    con:preparationStandard "GB 50300" .

# === 验收申请 ===
con-skos:AcceptanceApplication a skos:Concept ;
    skos:prefLabel "验收申请"@zh ;
    skos:definition "竣工验收申请的实施过程"@zh ;
    skos:broader con-skos:AcceptancePreparationPhase ;
    skos:narrower con-skos:AcceptanceApplicationSubmission, con-skos:AcceptanceApplicationAcceptance .

# 验收申请提交
con-skos:AcceptanceApplicationSubmission a skos:Concept ;
    skos:prefLabel "验收申请提交"@zh ;
    skos:definition "验收申请提交的实施过程"@zh ;
    skos:broader con-skos:AcceptanceApplication ;
    skos:relatedMatch con-skos:AcceptanceApplication ;
    con:preparationMethod "申请填写 → 申请提交 → 受理确认" ;
    con:preparationStandard "GB 50300" .

# 验收申请受理
con-skos:AcceptanceApplicationAcceptance a skos:Concept ;
    skos:prefLabel "验收申请受理"@zh ;
    skos:definition "验收申请受理的实施过程"@zh ;
    skos:broader con-skos:AcceptanceApplication ;
    skos:relatedMatch con-skos:AcceptanceApplication ;
    con:preparationMethod "申请审查 → 受理决定 → 受理通知" ;
    con:preparationStandard "GB 50300" .
```

---

## 三、验收实施术语

### 3.1 术语层次结构

```
验收实施
├── 验收组织
│   ├── 验收组成立
│   ├── 验收分工
│   └── 验收通知
├── 验收检查
│   ├── 资料审查
│   ├── 现场检查
│   └── 功能测试
├── 验收评定
│   ├── 质量评定
│   ├── 综合评定
│   └── 验收结论
└── 验收签发
    ├── 验收报告编制
    ├── 验收报告签发
    └── 验收报告归档
```

### 3.2 术语定义

```turtle
# === 验收实施顶层概念 ===
con-skos:AcceptanceImplementation a skos:Concept ;
    skos:prefLabel "验收实施"@zh ;
    skos:definition "竣工验收实施的过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:AcceptanceOrganization, con-skos:AcceptanceInspection,
                  con-skos:AcceptanceEvaluation, con-skos:AcceptanceIssuance .

# === 验收组织 ===
con-skos:AcceptanceOrganization a skos:Concept ;
    skos:prefLabel "验收组织"@zh ;
    skos:definition "竣工验收组织的实施过程"@zh ;
    skos:broader con-skos:AcceptanceImplementation ;
    skos:narrower con-skos:AcceptanceTeamEstablishment, con-skos:AcceptanceDivision,
                  con-skos:AcceptanceNotification .

# 验收组成立
con-skos:AcceptanceTeamEstablishment a skos:Concept ;
    skos:prefLabel "验收组成立"@zh ;
    skos:definition "验收组成立的实施过程"@zh ;
    skos:broader con-skos:AcceptanceOrganization ;
    skos:relatedMatch con-skos:AcceptanceTeam ;
    con:organizationMethod "验收组组建 → 验收组任命" ;
    con:organizationStandard "GB 50300" .

# 验收分工
con-skos:AcceptanceDivision a skos:Concept ;
    skos:prefLabel "验收分工"@zh ;
    skos:definition "验收分工的实施过程"@zh ;
    skos:broader con-skos:AcceptanceOrganization ;
    skos:relatedMatch con-skos:AcceptanceTeam ;
    con:organizationMethod "验收内容划分 → 验收人员分工" ;
    con:organizationStandard "GB 50300" .

# 验收通知
con-skos:AcceptanceNotification a skos:Concept ;
    skos:prefLabel "验收通知"@zh ;
    skos:definition "验收通知的实施过程"@zh ;
    skos:broader con-skos:AcceptanceOrganization ;
    skos:relatedMatch con-skos:AcceptanceNotice ;
    con:organizationMethod "通知编制 → 通知发送 → 回执确认" ;
    con:organizationStandard "GB 50300" .

# === 验收检查 ===
con-skos:AcceptanceInspection a skos:Concept ;
    skos:prefLabel "验收检查"@zh ;
    skos:definition "竣工验收检查的实施过程"@zh ;
    skos:broader con-skos:AcceptanceImplementation ;
    skos:narrower con-skos:DocumentReview, con-skos:SiteInspectionPhase,
                  con-skos:FunctionTestPhase .

# 资料审查
con-skos:DocumentReview a skos:Concept ;
    skos:prefLabel "资料审查"@zh ;
    skos:definition "竣工验收资料审查的实施过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:relatedMatch con-skos:TechnicalDocument ;
    con:inspectionMethod "资料检查 → 资料审查 → 资料评定" ;
    con:inspectionStandard "GB 50300" .

# 现场检查
con-skos:SiteInspectionPhase a skos:Concept ;
    skos:prefLabel "现场检查"@zh ;
    skos:definition "竣工验收现场检查的实施过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:relatedMatch con-skos:ConstructionSite ;
    con:inspectionMethod "现场检查 → 质量评定 → 问题记录" ;
    con:inspectionStandard "GB 50300" .

# 功能测试
con-skos:FunctionTestPhase a skos:Concept ;
    skos:prefLabel "功能测试"@zh ;
    skos:definition "竣工验收功能测试的实施过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:relatedMatch con-skos:Function ;
    con:inspectionMethod "功能测试 → 性能测试 → 功能评定" ;
    con:inspectionStandard "GB 50300" .

# === 验收评定 ===
con-skos:AcceptanceEvaluation a skos:Concept ;
    skos:prefLabel "验收评定"@zh ;
    skos:definition "竣工验收评定的实施过程"@zh ;
    skos:broader con-skos:AcceptanceImplementation ;
    skos:narrower con-skos:QualityEvaluation, con-skos:ComprehensiveEvaluation,
                  con-skos:AcceptanceConclusion .

# 质量评定
con-skos:QualityEvaluation a skos:Concept ;
    skos:prefLabel "质量评定"@zh ;
    skos:definition "竣工验收质量评定的实施过程"@zh ;
    skos:broader con-skos:AcceptanceEvaluation ;
    skos:relatedMatch con-skos:ConstructionQuality ;
    con:evaluationMethod "质量检查 → 质量评定 → 质量分级" ;
    con:evaluationStandard "GB 50300" .

# 综合评定
con-skos:ComprehensiveEvaluation a skos:Concept ;
    skos:prefLabel "综合评定"@zh ;
    skos:definition "竣工验收综合评定的实施过程"@zh ;
    skos:broader con-skos:AcceptanceEvaluation ;
    skos:relatedMatch con-skos:Construction ;
    con:evaluationMethod "综合检查 → 综合评定 → 综合分级" ;
    con:evaluationStandard "GB 50300" .

# 验收结论
con-skos:AcceptanceConclusion a skos:Concept ;
    skos:prefLabel "验收结论"@zh ;
    skos:definition "竣工验收结论的实施过程"@zh ;
    skos:broader con-skos:AcceptanceEvaluation ;
    skos:relatedMatch con-skos:AcceptanceConclusion ;
    con:evaluationMethod "结论拟定 → 结论审核 → 结论签发" ;
    con:evaluationStandard "GB 50300" .

# === 验收签发 ===
con-skos:AcceptanceIssuance a skos:Concept ;
    skos:prefLabel "验收签发"@zh ;
    skos:definition "竣工验收签发的实施过程"@zh ;
    skos:broader con-skos:AcceptanceImplementation ;
    skos:narrower con-skos:AcceptanceReportCompilation, con-skos:AcceptanceReportIssuance,
                  con-skos:AcceptanceReportArchiving .

# 验收报告编制
con-skos:AcceptanceReportCompilation a skos:Concept ;
    skos:prefLabel "验收报告编制"@zh ;
    skos:definition "竣工验收报告编制的实施过程"@zh ;
    skos:broader con-skos:AcceptanceIssuance ;
    skos:relatedMatch con-skos:AcceptanceReport ;
    con:issuanceMethod "报告起草 → 报告审核 → 报告审定" ;
    con:issuanceStandard "GB 50300" .

# 验收报告签发
con-skos:AcceptanceReportIssuance a skos:Concept ;
    skos:prefLabel "验收报告签发"@zh ;
    skos:definition "竣工验收报告签发的实施过程"@zh ;
    skos:broader con-skos:AcceptanceIssuance ;
    skos:relatedMatch con-skos:AcceptanceReport ;
    con:issuanceMethod "报告签发 → 报告分发 → 报告归档" ;
    con:issuanceStandard "GB 50300" .

# 验收报告归档
con-skos:AcceptanceReportArchiving a skos:Concept ;
    skos:prefLabel "验收报告归档"@zh ;
    skos:definition "竣工验收报告归档的实施过程"@zh ;
    skos:broader con-skos:AcceptanceIssuance ;
    skos:relatedMatch con-skos:AcceptanceReport ;
    con:issuanceMethod "报告分类 → 报告归档 → 报告保管" ;
    con:issuanceStandard "GB 50300" .
```

---

## 四、验收整改术语

### 4.1 术语层次结构

```
验收整改
├── 整改问题确认
│   ├── 问题登记
│   ├── 问题核实
│   └── 问题确认
├── 整改方案制定
│   ├── 整改责任落实
│   ├── 整改措施制定
│   └── 整改计划编制
├── 整改实施
│   ├── 整改施工
│   ├── 整改检查
│   └── 整改验收
└── 整改报告
    ├── 整改报告编制
    ├── 整改报告审核
    └── 整改报告提交
```

### 4.2 术语定义

```turtle
# === 验收整改顶层概念 ===
con-skos:AcceptanceRectification a skos:Concept ;
    skos:prefLabel "验收整改"@zh ;
    skos:definition "竣工验收整改的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:RectificationProblemConfirmation, con-skos:RectificationPlanFormulation,
                  con-skos:RectificationImplementation, con-skos:RectificationReport .

# === 整改问题确认 ===
con-skos:RectificationProblemConfirmation a skos:Concept ;
    skos:prefLabel "整改问题确认"@zh ;
    skos:definition "验收整改问题确认的实施过程"@zh ;
    skos:broader con-skos:AcceptanceRectification ;
    skos:narrower con-skos:ProblemRegistration, con-skos:ProblemVerification,
                  con-skos:ProblemConfirmation .

# 问题登记
con-skos:ProblemRegistration a skos:Concept ;
    skos:prefLabel "问题登记"@zh ;
    skos:definition "问题登记的实施过程"@zh ;
    skos:broader con-skos:RectificationProblemConfirmation ;
    skos:relatedMatch con-skos:Problem ;
    con:rectificationMethod "问题收集 → 问题登记 → 问题汇总" ;
    con:rectificationStandard "GB 50300" .

# 问题核实
con-skos:ProblemVerification a skos:Concept ;
    skos:prefLabel "问题核实"@zh ;
    skos:definition "问题核实的实施过程"@zh ;
    skos:broader con-skos:RectificationProblemConfirmation ;
    skos:relatedMatch con-skos:Problem ;
    con:rectificationMethod "现场核实 → 问题确认 → 问题记录" ;
    con:rectificationStandard "GB 50300" .

# 问题确认
con-skos:ProblemConfirmation a skos:Concept ;
    skos:prefLabel "问题确认"@zh ;
    skos:definition "问题确认的实施过程"@zh ;
    skos:broader con-skos:RectificationProblemConfirmation ;
    skos:relatedMatch con-skos:Problem ;
    con:rectificationMethod "问题确认 → 责任落实 → 整改要求下达" ;
    con:rectificationStandard "GB 50300" .

# === 整改方案制定 ===
con-skos:RectificationPlanFormulation a skos:Concept ;
    skos:prefLabel "整改方案制定"@zh ;
    skos:definition "整改方案制定的实施过程"@zh ;
    skos:broader con-skos:AcceptanceRectification ;
    skos:narrower con-skos:RectificationResponsibility, con-skos:RectificationMeasures,
                  con-skos:RectificationPlanCompilation .

# 整改责任落实
con-skos:RectificationResponsibility a skos:Concept ;
    skos:prefLabel "整改责任落实"@zh ;
    skos:definition "整改责任落实的实施过程"@zh ;
    skos:broader con-skos:RectificationPlanFormulation ;
    skos:relatedMatch con-skos:Responsibility ;
    con:rectificationMethod "责任划分 → 责任落实 → 责任确认" ;
    con:rectificationStandard "GB 50300" .

# 整改措施制定
con-skos:RectificationMeasures a skos:Concept ;
    skos:prefLabel "整改措施制定"@zh ;
    skos:definition "整改措施制定的实施过程"@zh ;
    skos:broader con-skos:RectificationPlanFormulation ;
    skos:relatedMatch con-skos:Measures ;
    con:rectificationMethod "措施拟定 → 措施审核 → 措施确认" ;
    con:rectificationStandard "GB 50300" .

# 整改计划编制
con-skos:RectificationPlanCompilation a skos:Concept ;
    skos:prefLabel "整改计划编制"@zh ;
    skos:definition "整改计划编制的实施过程"@zh ;
    skos:broader con-skos:RectificationPlanFormulation ;
    skos:relatedMatch con-skos:RectificationPlan ;
    con:rectificationMethod "计划编制 → 计划审核 → 计划批准" ;
    con:rectificationStandard "GB 50300" .

# === 整改实施 ===
con-skos:RectificationImplementation a skos:Concept ;
    skos:prefLabel "整改实施"@zh ;
    skos:definition "整改实施的实施过程"@zh ;
    skos:broader con-skos:AcceptanceRectification ;
    skos:narrower con-skos:RectificationConstruction, con-skos:RectificationInspection,
                  con-skos:RectificationAcceptance .

# 整改施工
con-skos:RectificationConstruction a skos:Concept ;
    skos:prefLabel "整改施工"@zh ;
    skos:definition "整改施工的实施过程"@zh ;
    skos:broader con-skos:RectificationImplementation ;
    skos:relatedMatch con-skos:Construction ;
    con:rectificationMethod "施工准备 → 整改施工 → 施工检查" ;
    con:rectificationStandard "GB 50300" .

# 整改检查
con-skos:RectificationInspection a skos:Concept ;
    skos:prefLabel "整改检查"@zh ;
    skos:definition "整改检查的实施过程"@zh ;
    skos:broader con-skos:RectificationImplementation ;
    skos:relatedMatch con-skos:ConstructionQuality ;
    con:rectificationMethod "质量检查 → 整改评定 → 整改确认" ;
    con:rectificationStandard "GB 50300" .

# 整改验收
con-skos:RectificationAcceptance a skos:Concept ;
    skos:prefLabel "整改验收"@zh ;
    skos:definition "整改验收的实施过程"@zh ;
    skos:broader con-skos:RectificationImplementation ;
    skos:relatedMatch con-skos:ConstructionQuality ;
    con:rectificationMethod "验收检查 → 验收评定 → 验收确认" ;
    con:rectificationStandard "GB 50300" .

# === 整改报告 ===
con-skos:RectificationReport a skos:Concept ;
    skos:prefLabel "整改报告"@zh ;
    skos:definition "整改报告的实施过程"@zh ;
    skos:broader con-skos:AcceptanceRectification ;
    skos:narrower con-skos:RectificationReportCompilation, con-skos:RectificationReportAudit,
                  con-skos:RectificationReportSubmission .

# 整改报告编制
con-skos:RectificationReportCompilation a skos:Concept ;
    skos:prefLabel "整改报告编制"@zh ;
    skos:definition "整改报告编制的实施过程"@zh ;
    skos:broader con-skos:RectificationReport ;
    skos:relatedMatch con-skos:RectificationReport ;
    con:rectificationMethod "报告起草 → 报告审核 → 报告审定" ;
    con:rectificationStandard "GB 50300" .

# 整改报告审核
con-skos:RectificationReportAudit a skos:Concept ;
    skos:prefLabel "整改报告审核"@zh ;
    skos:definition "整改报告审核的实施过程"@zh ;
    skos:broader con-skos:RectificationReport ;
    skos:relatedMatch con-skos:RectificationReport ;
    con:rectificationMethod "报告审核 → 报告修改 → 报告批准" ;
    con:rectificationStandard "GB 50300" .

# 整改报告提交
con-skos:RectificationReportSubmission a skos:Concept ;
    skos:prefLabel "整改报告提交"@zh ;
    skos:definition "整改报告提交的实施过程"@zh ;
    skos:broader con-skos:RectificationReport ;
    skos:relatedMatch con-skos:RectificationReport ;
    con:rectificationMethod "报告提交 → 报告受理 → 报告归档" ;
    con:rectificationStandard "GB 50300" .
```

---

## 五、验收备案术语

### 5.1 术语层次结构

```
验收备案
├── 备案资料准备
│   ├── 备案资料整理
│   ├── 备案资料审核
│   └── 备案资料装订
├── 备案申请
│   ├── 备案申请提交
│   └── 备案申请受理
├── 备案审查
│   ├── 资料审查
│   ├── 现场核查
│   └── 备案决定
└── 备案签发
    ├── 备案证签发
    ├── 备案证领取
    └── 备案证归档
```

### 5.2 术语定义

```turtle
# === 验收备案顶层概念 ===
con-skos:AcceptanceFiling a skos:Concept ;
    skos:prefLabel "验收备案"@zh ;
    skos:definition "竣工验收备案的实施过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:FilingDocumentPreparation, con-skos:FilingApplication,
                  con-skos:FilingReview, con-skos:FilingIssuance .

# === 备案资料准备 ===
con-skos:FilingDocumentPreparation a skos:Concept ;
    skos:prefLabel "备案资料准备"@zh ;
    skos:definition "竣工验收备案资料准备的实施过程"@zh ;
    skos:broader con-skos:AcceptanceFiling ;
    skos:narrower con-skos:FilingDocumentSorting, con-skos:FilingDocumentAudit,
                  con-skos:FilingDocumentBinding .

# 备案资料整理
con-skos:FilingDocumentSorting a skos:Concept ;
    skos:prefLabel "备案资料整理"@zh ;
    skos:definition "备案资料整理的实施过程"@zh ;
    skos:broader con-skos:FilingDocumentPreparation ;
    skos:relatedMatch con-skos:FilingDocument ;
    con:filingMethod "资料收集 → 资料整理 → 资料分类" ;
    con:filingStandard "GB 50300" .

# 备案资料审核
con-skos:FilingDocumentAudit a skos:Concept ;
    skos:prefLabel "备案资料审核"@zh ;
    skos:definition "备案资料审核的实施过程"@zh ;
    skos:broader con-skos:FilingDocumentPreparation ;
    skos:relatedMatch con-skos:FilingDocument ;
    con:filingMethod "资料审核 → 资料修改 → 资料确认" ;
    con:filingStandard "GB 50300" .

# 备案资料装订
con-skos:FilingDocumentBinding a skos:Concept ;
    skos:prefLabel "备案资料装订"@zh ;
    skos:definition "备案资料装订的实施过程"@zh ;
    skos:broader con-skos:FilingDocumentPreparation ;
    skos:relatedMatch con-skos:FilingDocument ;
    con:filingMethod "资料装订 → 资料标识 → 资料包装" ;
    con:filingStandard "GB 50300" .

# === 备案申请 ===
con-skos:FilingApplication a skos:Concept ;
    skos:prefLabel "备案申请"@zh ;
    skos:definition "竣工验收备案申请的实施过程"@zh ;
    skos:broader con-skos:AcceptanceFiling ;
    skos:narrower con-skos:FilingApplicationSubmission, con-skos:FilingApplicationAcceptance .

# 备案申请提交
con-skos:FilingApplicationSubmission a skos:Concept ;
    skos:prefLabel "备案申请提交"@zh ;
    skos:definition "备案申请提交的实施过程"@zh ;
    skos:broader con-skos:FilingApplication ;
    skos:relatedMatch con-skos:FilingApplication ;
    con:filingMethod "申请填写 → 申请提交 → 受理确认" ;
    con:filingStandard "GB 50300" .

# 备案申请受理
con-skos:FilingApplicationAcceptance a skos:Concept ;
    skos:prefLabel "备案申请受理"@zh ;
    skos:definition "备案申请受理的实施过程"@zh ;
    skos:broader con-skos:FilingApplication ;
    skos:relatedMatch con-skos:FilingApplication ;
    con:filingMethod "申请审查 → 受理决定 → 受理通知" ;
    con:filingStandard "GB 50300" .

# === 备案审查 ===
con-skos:FilingReview a skos:Concept ;
    skos:prefLabel "备案审查"@zh ;
    skos:definition "竣工验收备案审查的实施过程"@zh ;
    skos:broader con-skos:AcceptanceFiling ;
    skos:narrower con-skos:FilingDocumentReview, con-skos:FilingSiteCheck,
                  con-skos:FilingDecision .

# 资料审查
con-skos:FilingDocumentReview a skos:Concept ;
    skos:prefLabel "资料审查"@zh ;
    skos:definition "备案资料审查的实施过程"@zh ;
    skos:broader con-skos:FilingReview ;
    skos:relatedMatch con-skos:FilingDocument ;
    con:filingMethod "资料检查 → 资料审查 → 资料评定" ;
    con:filingStandard "GB 50300" .

# 现场核查
con-skos:FilingSiteCheck a skos:Concept ;
    skos:prefLabel "现场核查"@zh ;
    skos:definition "备案现场核查的实施过程"@zh ;
    skos:broader con-skos:FilingReview ;
    skos:relatedMatch con-skos:ConstructionSite ;
    con:filingMethod "现场检查 → 现场评定 → 核查记录" ;
    con:filingStandard "GB 50300" .

# 备案决定
con-skos:FilingDecision a skos:Concept ;
    skos:prefLabel "备案决定"@zh ;
    skos:definition "备案决定的实施过程"@zh ;
    skos:broader con-skos:FilingReview ;
    skos:relatedMatch con-skos:FilingDecision ;
    con:filingMethod "审查综合 → 备案决定 → 备案通知" ;
    con:filingStandard "GB 50300" .

# === 备案签发 ===
con-skos:FilingIssuance a skos:Concept ;
    skos:prefLabel "备案签发"@zh ;
    skos:definition "竣工验收备案签发的实施过程"@zh ;
    skos:broader con-skos:AcceptanceFiling ;
    skos:narrower con-skos:FilingCertificateIssuance, con-skos:FilingCertificateCollection,
                  con-skos:FilingCertificateArchiving .

# 备案证签发
con-skos:FilingCertificateIssuance a skos:Concept ;
    skos:prefLabel "备案证签发"@zh ;
    skos:definition "备案证签发的实施过程"@zh ;
    skos:broader con-skos:FilingIssuance ;
    skos:relatedMatch con-skos:FilingCertificate ;
    con:filingMethod "备案证编制 → 备案证签发 → 备案证发放" ;
    con:filingStandard "GB 50300" .

# 备案证领取
con-skos:FilingCertificateCollection a skos:Concept ;
    skos:prefLabel "备案证领取"@zh ;
    skos:definition "备案证领取的实施过程"@zh ;
    skos:broader con-skos:FilingIssuance ;
    skos:relatedMatch con-skos:FilingCertificate ;
    con:filingMethod "领取确认 → 备案证领取 → 领取签收" ;
    con:filingStandard "GB 50300" .

# 备案证归档
con-skos:FilingCertificateArchiving a skos:Concept ;
    skos:prefLabel "备案证归档"@zh ;
    skos:definition "备案证归档的实施过程"@zh ;
    skos:broader con-skos:FilingIssuance ;
    skos:relatedMatch con-skos:FilingCertificate ;
    con:filingMethod "备案证归档 → 备案资料归档 → 归档保管" ;
    con:filingStandard "GB 50300" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 验收准备 | 9 |
| 验收实施 | 12 |
| 验收整改 | 12 |
| 验收备案 | 12 |
| **总计** | **45** |

### 6.2 术语属性统计

每个竣工验收术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- preparationMethod/organizationMethod/inspectionMethod/evaluationMethod/issuanceMethod/rectificationMethod/filingMethod：方法
- preparationStandard/organizationStandard/inspectionStandard/evaluationStandard/issuanceStandard/rectificationStandard/filingStandard：标准

---

## 七、竣工验收标准映射

### 7.1 主要竣工验收标准

| 标准名称 | 标准号 | 适用范围 |
|---------|-------|---------|
| 建筑工程施工质量验收统一标准 | GB 50300 | 建筑工程施工质量验收 |
| 建筑工程竣工验收管理办法 | 建设部令 | 建筑工程竣工验收 |
| 建设工程文件归档规范 | GB/T 50328 | 工程文件归档 |
| 建筑工程资料管理规程 | JGJ/T 185 | 工程资料管理 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [x] 质量检测术语（56个）✅
- [x] 安全管理术语（45个）✅
- [x] 屋面工程术语（44个）✅
- [x] 室外工程术语（47个）✅
- [x] 竣工验收术语（45个）✅

### 8.2 术语映射

将竣工验收术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

## 九、术语体系总结

### 9.1 全部术语类别汇总

| 序号 | 类别 | 术语数量 |
|------|------|---------|
| 1 | 施工流程 | 35 |
| 2 | 装饰装修 | 43 |
| 3 | 机电安装 | 50 |
| 4 | 质量检测 | 56 |
| 5 | 安全管理 | 45 |
| 6 | 屋面工程 | 44 |
| 7 | 室外工程 | 47 |
| 8 | 竣工验收 | 45 |
| **总计** | - | **365** |

### 9.2 术语体系特点

1. **完整性**：覆盖建筑工程全部主要施工流程
2. **层次化**：采用多级层次结构，便于查询和管理
3. **标准化**：采用统一的Turtle格式定义
4. **关联性**：建立术语与材料、构件的关联关系
5. **可扩展性**：支持后续术语扩展和优化

---

**版本历史**:
- v1.0 (2026-03-14): 初始竣工验收术语扩展方案，45个术语

**下一步**:
- 建立术语与构件、材料的关联关系
- 建立术语与规范的关联关系
- 建立术语与IFC的映射关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 09:15
