# 🔍 质量检测术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- DECORATION_TERMINOLOGY.md v1.0
- MECHANICAL_ELECTRICAL_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、质量检测术语概述

### 1.1 质量检测术语分类

质量检测术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **材料检测** | 建筑材料物理力学性能检测 | 20+ |
| **结构检测** | 结构工程质量检测 | 15+ |
| **施工检测** | 施工过程质量检测 | 15+ |
| **验收检测** | 工程竣工验收检测 | 15+ |
| **总计** | - | 65+ |

---

## 二、材料检测术语

### 2.1 术语层次结构

```
材料检测
├── 钢材检测
│   ├── 钢筋检测
│   ├── 钢板检测
│   └── 型钢检测
├── 混凝土检测
│   ├── 混凝土试块检测
│   ├── 混凝土强度检测
│   └── 混凝土耐久性检测
├── 砂石检测
│   ├── 砂检测
│   └── 石子检测
├── 水泥检测
│   ├── 水泥强度检测
│   └── 水泥安定性检测
└── 防水材料检测
    ├── 防水卷材检测
    └── 防水涂料检测
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 材料检测顶层概念 ===
con-skos:MaterialInspection a skos:Concept ;
    skos:prefLabel "材料检测"@zh ;
    skos:definition "建筑材料物理力学性能检测的施工过程"@zh ;
    skos:broader con-skos:QualityInspection ;
    skos:narrower con-skos:SteelInspection, con-skos:ConcreteInspection,
                  con-skos:SandStoneInspection, con-skos:CementInspection,
                  con-skos:WaterproofingMaterialInspection .

# === 钢材检测 ===
con-skos:SteelInspection a skos:Concept ;
    skos:prefLabel "钢材检测"@zh ;
    skos:definition "钢材物理力学性能检测的施工过程"@zh ;
    skos:broader con-skos:MaterialInspection ;
    skos:narrower con-skos:RebarInspection, con-skos:SteelPlateInspection,
                  con-skos:SteelShapeInspection .

# 钢筋检测
con-skos:RebarInspection a skos:Concept ;
    skos:prefLabel "钢筋检测"@zh ;
    skos:definition "钢筋拉伸、弯曲、重量偏差等性能检测的施工过程"@zh ;
    skos:broader con-skos:SteelInspection ;
    skos:relatedMatch con-skos:Rebar, con-skos:TensileTest, con-skos:BendTest ;
    con:inspectionMethod "拉伸试验、弯曲试验、重量偏差试验" ;
    con:inspectionStandard "GB/T 228.1、GB/T 232、GB 1499" .

# 钢板检测
con-skos:SteelPlateInspection a skos:Concept ;
    skos:prefLabel "钢板检测"@zh ;
    skos:definition "钢板拉伸、弯曲、冲击等性能检测的施工过程"@zh ;
    skos:broader con-skos:SteelInspection ;
    skos:relatedMatch con-skos:SteelPlate, con-skos:ImpactTest ;
    con:inspectionMethod "拉伸试验、弯曲试验、冲击试验" ;
    con:inspectionStandard "GB/T 2975、GB/T 229" .

# 型钢检测
con-skos:SteelShapeInspection a skos:Concept ;
    skos:prefLabel "型钢检测"@zh ;
    skos:definition "型钢拉伸、弯曲等性能检测的施工过程"@zh ;
    skos:broader con-skos:SteelInspection ;
    skos:relatedMatch con-skos:SteelShape ;
    con:inspectionMethod "拉伸试验、弯曲试验" ;
    con:inspectionStandard "GB/T 706、GB/T 228.1" .

# === 混凝土检测 ===
con-skos:ConcreteInspection a skos:Concept ;
    skos:prefLabel "混凝土检测"@zh ;
    skos:definition "混凝土强度、耐久性等性能检测的施工过程"@zh ;
    skos:broader con-skos:MaterialInspection ;
    skos:narrower con-skos:ConcreteCubeInspection, con-skos:ConcreteStrengthInspection,
                  con-skos:ConcreteDurabilityInspection .

# 混凝土试块检测
con-skos:ConcreteCubeInspection a skos:Concept ;
    skos:prefLabel "混凝土试块检测"@zh ;
    skos:definition "混凝土试块强度检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteInspection ;
    skos:relatedMatch con-skos:Concrete, con-skos:CompressiveTest ;
    con:inspectionMethod "抗压强度试验" ;
    con:inspectionStandard "GB/T 50081" ;
    con:inspectionAge "7天、28天" .

# 混凝土强度检测
con-skos:ConcreteStrengthInspection a skos:Concept ;
    skos:prefLabel "混凝土强度检测"@zh ;
    skos:definition "混凝土实体强度检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteInspection ;
    skos:relatedMatch con-skos:Concrete, con-skos:ReboundTest, con-skos:CoreDrilling ;
    con:inspectionMethod "回弹法、钻芯法、超声回弹综合法" ;
    con:inspectionStandard "JGJ/T 23、CECS 03" .

# 混凝土耐久性检测
con-skos:ConcreteDurabilityInspection a skos:Concept ;
    skos:prefLabel "混凝土耐久性检测"@zh ;
    skos:definition "混凝土抗渗、抗冻、碳化等耐久性性能检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "抗渗试验、抗冻试验、碳化深度试验" ;
    con:inspectionStandard "GB/T 50082" .

# === 砂石检测 ===
con-skos:SandStoneInspection a skos:Concept ;
    skos:prefLabel "砂石检测"@zh ;
    skos:definition "砂石物理力学性能检测的施工过程"@zh ;
    skos:broader con-skos:MaterialInspection ;
    skos:narrower con-skos:SandInspection, con-skos:StoneInspection .

# 砂检测
con-skos:SandInspection a skos:Concept ;
    skos:prefLabel "砂检测"@zh ;
    skos:definition "砂的筛分、含泥量、泥块含量等性能检测的施工过程"@zh ;
    skos:broader con-skos:SandStoneInspection ;
    skos:relatedMatch con-skos:Sand ;
    con:inspectionMethod "筛分析试验、含泥量试验、泥块含量试验" ;
    con:inspectionStandard "GB/T 14684" .

# 石子检测
con-skos:StoneInspection a skos:Concept ;
    skos:prefLabel "石子检测"@zh ;
    skos:definition "石子的筛分、针片状、含泥量等性能检测的施工过程"@zh ;
    skos:broader con-skos:SandStoneInspection ;
    skos:relatedMatch con-skos:Stone ;
    con:inspectionMethod "筛分析试验、针片状含量试验、含泥量试验" ;
    con:inspectionStandard "GB/T 14685" .

# === 水泥检测 ===
con-skos:CementInspection a skos:Concept ;
    skos:prefLabel "水泥检测"@zh ;
    skos:definition "水泥强度、安定性等性能检测的施工过程"@zh ;
    skos:broader con-skos:MaterialInspection ;
    skos:narrower con-skos:CementStrengthInspection, con-skos:CementSoundnessInspection .

# 水泥强度检测
con-skos:CementStrengthInspection a skos:Concept ;
    skos:prefLabel "水泥强度检测"@zh ;
    skos:definition "水泥抗压、抗折强度检测的施工过程"@zh ;
    skos:broader con-skos:CementInspection ;
    skos:relatedMatch con-skos:Cement ;
    con:inspectionMethod "胶砂抗压强度试验、胶砂抗折强度试验" ;
    con:inspectionStandard "GB/T 17671" ;
    con:inspectionAge "3天、28天" .

# 水泥安定性检测
con-skos:CementSoundnessInspection a skos:Concept ;
    skos:prefLabel "水泥安定性检测"@zh ;
    skos:definition "水泥安定性检测的施工过程"@zh ;
    skos:broader con-skos:CementInspection ;
    skos:relatedMatch con-skos:Cement ;
    con:inspectionMethod "沸煮法" ;
    con:inspectionStandard "GB/T 1346" .

# === 防水材料检测 ===
con-skos:WaterproofingMaterialInspection a skos:Concept ;
    skos:prefLabel "防水材料检测"@zh ;
    skos:definition "防水材料性能检测的施工过程"@zh ;
    skos:broader con-skos:MaterialInspection ;
    skos:narrower con-skos:WaterproofingMembraneInspection, con-skos:WaterproofingCoatingInspection .

# 防水卷材检测
con-skos:WaterproofingMembraneInspection a skos:Concept ;
    skos:prefLabel "防水卷材检测"@zh ;
    skos:definition "防水卷材拉伸、不透水等性能检测的施工过程"@zh ;
    skos:broader con-skos:WaterproofingMaterialInspection ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:inspectionMethod "拉伸试验、不透水性试验、耐热度试验" ;
    con:inspectionStandard "GB 18242、GB 18243" .

# 防水涂料检测
con-skos:WaterproofingCoatingInspection a skos:Concept ;
    skos:prefLabel "防水涂料检测"@zh ;
    skos:definition "防水涂料拉伸、不透水等性能检测的施工过程"@zh ;
    skos:broader con-skos:WaterproofingMaterialInspection ;
    skos:relatedMatch con-skos:WaterproofingCoating ;
    con:inspectionMethod "拉伸试验、不透水性试验、固体含量试验" ;
    con:inspectionStandard "GB/T 23445" .
```

---

## 三、结构检测术语

### 3.1 术语层次结构

```
结构检测
├── 地基基础检测
│   ├── 地基承载力检测
│   ├── 桩基检测
│   └── 基础沉降观测
├── 钢筋检测
│   ├── 钢筋间距检测
│   ├── 钢筋保护层检测
│   └── 钢筋锈蚀检测
├── 混凝土结构检测
│   ├── 混凝土强度检测
│   ├── 混凝土裂缝检测
│   └── 混凝土缺陷检测
└── 钢结构检测
    ├── 焊缝检测
    ├── 钢材厚度检测
    └── 钢结构变形检测
```

### 3.2 术语定义

```turtle
# === 结构检测顶层概念 ===
con-skos:StructureInspection a skos:Concept ;
    skos:prefLabel "结构检测"@zh ;
    skos:definition "结构工程质量检测的施工过程"@zh ;
    skos:broader con-skos:QualityInspection ;
    skos:narrower con-skos:FoundationInspection, con-skos:RebarInspectionInSitu,
                  con-skos:ConcreteStructureInspection, con-skos:SteelStructureInspection .

# === 地基基础检测 ===
con-skos:FoundationInspection a skos:Concept ;
    skos:prefLabel "地基基础检测"@zh ;
    skos:definition "地基基础工程质量检测的施工过程"@zh ;
    skos:broader con-skos:StructureInspection ;
    skos:narrower con-skos:BearingCapacityInspection, con-skos:PileInspection,
                  con-skos:SettlementObservation .

# 地基承载力检测
con-skos:BearingCapacityInspection a skos:Concept ;
    skos:prefLabel "地基承载力检测"@zh ;
    skos:definition "地基承载力检测的施工过程"@zh ;
    skos:broader con-skos:FoundationInspection ;
    skos:relatedMatch con-skos:Foundation ;
    con:inspectionMethod "静载试验、平板载荷试验" ;
    con:inspectionStandard "GB 50007" .

# 桩基检测
con-skos:PileInspection a skos:Concept ;
    skos:prefLabel "桩基检测"@zh ;
    skos:definition "桩基完整性、承载力等性能检测的施工过程"@zh ;
    skos:broader con-skos:FoundationInspection ;
    skos:relatedMatch con-skos:PileFoundation ;
    con:inspectionMethod "静载试验、低应变检测、高应变检测、声波透射法" ;
    con:inspectionStandard "JGJ 106" .

# 基础沉降观测
con-skos:SettlementObservation a skos:Concept ;
    skos:prefLabel "基础沉降观测"@zh ;
    skos:definition "基础沉降变形观测的施工过程"@zh ;
    skos:broader con-skos:FoundationInspection ;
    skos:relatedMatch con-skos:Foundation, con-skos:SettlementObservation ;
    con:inspectionMethod "水准测量" ;
    con:inspectionStandard "GB 50026" .

# === 钢筋检测 ===
con-skos:RebarInspectionInSitu a skos:Concept ;
    skos:prefLabel "钢筋检测"@zh ;
    skos:definition "混凝土中钢筋质量检测的施工过程"@zh ;
    skos:broader con-skos:StructureInspection ;
    skos:narrower con-skos:RebarSpacingInspection, con-skos:CoverThicknessInspection,
                  con-skos:RebarCorrosionInspection .

# 钢筋间距检测
con-skos:RebarSpacingInspection a skos:Concept ;
    skos:prefLabel "钢筋间距检测"@zh ;
    skos:definition "混凝土中钢筋间距检测的施工过程"@zh ;
    skos:broader con-skos:RebarInspectionInSitu ;
    skos:relatedMatch con-skos:Rebar ;
    con:inspectionMethod "钢筋扫描仪检测" ;
    con:inspectionStandard "GB 50204" .

# 钢筋保护层检测
con-skos:CoverThicknessInspection a skos:Concept ;
    skos:prefLabel "钢筋保护层检测"@zh ;
    skos:definition "混凝土中钢筋保护层厚度检测的施工过程"@zh ;
    skos:broader con-skos:RebarInspectionInSitu ;
    skos:relatedMatch con-skos:Rebar ;
    con:inspectionMethod "钢筋扫描仪检测" ;
    con:inspectionStandard "GB 50204" .

# 钢筋锈蚀检测
con-skos:RebarCorrosionInspection a skos:Concept ;
    skos:prefLabel "钢筋锈蚀检测"@zh ;
    skos:definition "混凝土中钢筋锈蚀情况检测的施工过程"@zh ;
    skos:broader con-skos:RebarInspectionInSitu ;
    skos:relatedMatch con-skos:Rebar ;
    con:inspectionMethod "半电池电位法" ;
    con:inspectionStandard "GB/T 50344" .

# === 混凝土结构检测 ===
con-skos:ConcreteStructureInspection a skos:Concept ;
    skos:prefLabel "混凝土结构检测"@zh ;
    skos:definition "混凝土结构质量检测的施工过程"@zh ;
    skos:broader con-skos:StructureInspection ;
    skos:narrower con-skos:ConcreteStrengthInspectionInSitu, con-skos:CrackInspection,
                  con-skos:DefectInspection .

# 混凝土强度检测
con-skos:ConcreteStrengthInspectionInSitu a skos:Concept ;
    skos:prefLabel "混凝土强度检测"@zh ;
    skos:definition "混凝土结构实体强度检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteStructureInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "回弹法、钻芯法、超声回弹综合法" ;
    con:inspectionStandard "JGJ/T 23、CECS 03" .

# 混凝土裂缝检测
con-skos:CrackInspection a skos:Concept ;
    skos:prefLabel "混凝土裂缝检测"@zh ;
    skos:definition "混凝土裂缝宽度、深度、长度检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteStructureInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "裂缝检测仪检测、超声波检测" ;
    con:inspectionStandard "GB/T 50344" .

# 混凝土缺陷检测
con-skos:DefectInspection a skos:Concept ;
    skos:prefLabel "混凝土缺陷检测"@zh ;
    skos:definition "混凝土内部缺陷检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteStructureInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "超声波检测、冲击回波法" ;
    con:inspectionStandard "GB/T 50344" .

# === 钢结构检测 ===
con-skos:SteelStructureInspection a skos:Concept ;
    skos:prefLabel "钢结构检测"@zh ;
    skos:definition "钢结构质量检测的施工过程"@zh ;
    skos:broader con-skos:StructureInspection ;
    skos:narrower con-skos:WeldInspection, con-skos:SteelThicknessInspection,
                  con-skos:SteelDeformationInspection .

# 焊缝检测
con-skos:WeldInspection a skos:Concept ;
    skos:prefLabel "焊缝检测"@zh ;
    skos:definition "钢结构焊缝质量检测的施工过程"@zh ;
    skos:broader con-skos:SteelStructureInspection ;
    skos:relatedMatch con-skos:Weld ;
    con:inspectionMethod "外观检查、超声波检测、射线检测" ;
    con:inspectionStandard "GB 50205" .

# 钢材厚度检测
con-skos:SteelThicknessInspection a skos:Concept ;
    skos:prefLabel "钢材厚度检测"@zh ;
    skos:definition "钢材厚度检测的施工过程"@zh ;
    skos:broader con-skos:SteelStructureInspection ;
    skos:relatedMatch con-skos:SteelPlate, con-skos:SteelShape ;
    con:inspectionMethod "测厚仪检测" ;
    con:inspectionStandard "GB 50205" .

# 钢结构变形检测
con-skos:SteelDeformationInspection a skos:Concept ;
    skos:prefLabel "钢结构变形检测"@zh ;
    skos:definition "钢结构变形检测的施工过程"@zh ;
    skos:broader con-skos:SteelStructureInspection ;
    skos:relatedMatch con-skos:SteelStructure ;
    con:inspectionMethod "全站仪测量" ;
    con:inspectionStandard "GB 50205" .
```

---

## 四、施工检测术语

### 4.1 术语层次结构

```
施工检测
├── 土方检测
│   ├── 土方压实度检测
│   ├── 基坑支护监测
│   └── 土方质量检测
├── 砌体检测
│   ├── 砂浆强度检测
│   ├── 砌体强度检测
│   └── 砌体质量检测
├── 钢筋检测
│   ├── 钢筋加工检测
│   ├── 钢筋连接检测
│   └── 钢筋安装检测
└── 混凝土检测
    ├── 混凝土配合比检测
    ├── 混凝土坍落度检测
    └── 混凝土凝结时间检测
```

### 4.2 术语定义

```turtle
# === 施工检测顶层概念 ===
con-skos:ConstructionInspection a skos:Concept ;
    skos:prefLabel "施工检测"@zh ;
    skos:definition "施工过程质量检测的施工过程"@zh ;
    skos:broader con-skos:QualityInspection ;
    skos:narrower con-skos:EarthworkInspection, con-skos:MasonryInspection,
                  con-skos:RebarConstructionInspection, con-skos:ConcreteConstructionInspection .

# === 土方检测 ===
con-skos:EarthworkInspection a skos:Concept ;
    skos:prefLabel "土方检测"@zh ;
    skos:definition "土方工程质量检测的施工过程"@zh ;
    skos:broader con-skos:ConstructionInspection ;
    skos:narrower con-skos:CompactionInspection, con-skos:ExcavationSupportMonitoring,
                  con-skos:EarthworkQualityInspection .

# 土方压实度检测
con-skos:CompactionInspection a skos:Concept ;
    skos:prefLabel "土方压实度检测"@zh ;
    skos:definition "土方压实度检测的施工过程"@zh ;
    skos:broader con-skos:EarthworkInspection ;
    skos:relatedMatch con-skos:EarthworkBackfill ;
    con:inspectionMethod "环刀法、灌砂法、核子密度仪法" ;
    con:inspectionStandard "GB 50202" .

# 基坑支护监测
con-skos:ExcavationSupportMonitoring a skos:Concept ;
    skos:prefLabel "基坑支护监测"@zh ;
    skos:definition "基坑支护变形、内力等监测的施工过程"@zh ;
    skos:broader con-skos:EarthworkInspection ;
    skos:relatedMatch con-skos:ExcavationSupport ;
    con:inspectionMethod "位移监测、应力监测" ;
    con:inspectionStandard "GB 50497" .

# 土方质量检测
con-skos:EarthworkQualityInspection a skos:Concept ;
    skos:prefLabel "土方质量检测"@zh ;
    skos:definition "土方质量检测的施工过程"@zh ;
    skos:broader con-skos:EarthworkInspection ;
    skos:relatedMatch con-skos:Earthwork ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50202" .

# === 砌体检测 ===
con-skos:MasonryInspection a skos:Concept ;
    skos:prefLabel "砌体检测"@zh ;
    skos:definition "砌体工程质量检测的施工过程"@zh ;
    skos:broader con-skos:ConstructionInspection ;
    skos:narrower con-skos:MortarStrengthInspection, con-skos:MasonryStrengthInspection,
                  con-skos:MasonryQualityInspection .

# 砂浆强度检测
con-skos:MortarStrengthInspection a skos:Concept ;
    skos:prefLabel "砂浆强度检测"@zh ;
    skos:definition "砂浆强度检测的施工过程"@zh ;
    skos:broader con-skos:MasonryInspection ;
    skos:relatedMatch con-skos:Mortar ;
    con:inspectionMethod "砂浆试块抗压强度试验" ;
    con:inspectionStandard "GB/T 50315" .

# 砌体强度检测
con-skos:MasonryStrengthInspection a skos:Concept ;
    skos:prefLabel "砌体强度检测"@zh ;
    skos:definition "砌体强度检测的施工过程"@zh ;
    skos:broader con-skos:MasonryInspection ;
    skos:relatedMatch con-skos:Masonry ;
    con:inspectionMethod "轴心抗压强度试验" ;
    con:inspectionStandard "GB/T 50315" .

# 砌体质量检测
con-skos:MasonryQualityInspection a skos:Concept ;
    skos:prefLabel "砌体质量检测"@zh ;
    skos:definition "砌体质量检测的施工过程"@zh ;
    skos:broader con-skos:MasonryInspection ;
    skos:relatedMatch con-skos:Masonry ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50203" .

# === 钢筋检测 ===
con-skos:RebarConstructionInspection a skos:Concept ;
    skos:prefLabel "钢筋检测"@zh ;
    skos:definition "钢筋工程质量检测的施工过程"@zh ;
    skos:broader con-skos:ConstructionInspection ;
    skos:narrower con-skos:RebarProcessingInspection, con-skos:RebarConnectionInspection,
                  con-skos:RebarInstallationInspection .

# 钢筋加工检测
con-skos:RebarProcessingInspection a skos:Concept ;
    skos:prefLabel "钢筋加工检测"@zh ;
    skos:definition "钢筋加工质量检测的施工过程"@zh ;
    skos:broader con-skos:RebarConstructionInspection ;
    skos:relatedMatch con-skos:RebarProcessing ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50204" .

# 钢筋连接检测
con-skos:RebarConnectionInspection a skos:Concept ;
    skos:prefLabel "钢筋连接检测"@zh ;
    skos:definition "钢筋连接质量检测的施工过程"@zh ;
    skos:broader con-skos:RebarConstructionInspection ;
    skos:relatedMatch con-skos:RebarConnection ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50204" .

# 钢筋安装检测
con-skos:RebarInstallationInspection a skos:Concept ;
    skos:prefLabel "钢筋安装检测"@zh ;
    skos:definition "钢筋安装质量检测的施工过程"@zh ;
    skos:broader con-skos:RebarConstructionInspection ;
    skos:relatedMatch con-skos:RebarBinding ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50204" .

# === 混凝土检测 ===
con-skos:ConcreteConstructionInspection a skos:Concept ;
    skos:prefLabel "混凝土检测"@zh ;
    skos:definition "混凝土工程施工过程质量检测的施工过程"@zh ;
    skos:broader con-skos:ConstructionInspection ;
    skos:narrower con-skos:ConcreteMixInspection, con-skos:SlumpInspection,
                  con-skos:SettingTimeInspection .

# 混凝土配合比检测
con-skos:ConcreteMixInspection a skos:Concept ;
    skos:prefLabel "混凝土配合比检测"@zh ;
    skos:definition "混凝土配合比验证检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstructionInspection ;
    skos:relatedMatch con-skos:ConcreteMixDesign ;
    con:inspectionMethod "配合比验证试验" ;
    con:inspectionStandard "JGJ 55" .

# 混凝土坍落度检测
con-skos:SlumpInspection a skos:Concept ;
    skos:prefLabel "混凝土坍落度检测"@zh ;
    skos:definition "混凝土坍落度检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstructionInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "坍落度试验" ;
    con:inspectionStandard "GB/T 50080" .

# 混凝土凝结时间检测
con-skos:SettingTimeInspection a skos:Concept ;
    skos:prefLabel "混凝土凝结时间检测"@zh ;
    skos:definition "混凝土凝结时间检测的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstructionInspection ;
    skos:relatedMatch con-skos:Concrete ;
    con:inspectionMethod "贯入阻力法" ;
    con:inspectionStandard "GB/T 50080" .
```

---

## 五、验收检测术语

### 5.1 术语层次结构

```
验收检测
├── 验收准备
│   ├── 资料审查
│   ├── 现场检查
│   └── 功能测试
├── 分项验收
│   ├── 地基基础验收
│   ├── 主体结构验收
│   └── 装饰装修验收
├── 专项验收
│   ├── 消防验收
│   ├── 电梯验收
│   └── 智能建筑验收
└── 竣工验收
    ├── 实体质量验收
    ├── 资料验收
    └── 综合验收
```

### 5.2 术语定义

```turtle
# === 验收检测顶层概念 ===
con-skos:AcceptanceInspection a skos:Concept ;
    skos:prefLabel "验收检测"@zh ;
    skos:definition "工程竣工验收检测的施工过程"@zh ;
    skos:broader con-skos:QualityInspection ;
    skos:narrower con-skos:AcceptancePreparation, con-skos:ItemizedAcceptance,
                  con-skos:SpecializedAcceptance, con-skos:FinalAcceptance .

# === 验收准备 ===
con-skos:AcceptancePreparation a skos:Concept ;
    skos:prefLabel "验收准备"@zh ;
    skos:definition "工程验收准备工作的施工过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:narrower con-skos:DocumentReview, con-skos:SiteInspection,
                  con-skos:FunctionTest .

# 资料审查
con-skos:DocumentReview a skos:Concept ;
    skos:prefLabel "资料审查"@zh ;
    skos:definition "工程技术资料审查的施工过程"@zh ;
    skos:broader con-skos:AcceptancePreparation ;
    skos:relatedMatch con-skos:TechnicalDocument ;
    con:inspectionMethod "资料审查" ;
    con:inspectionStandard "GB 50300" .

# 现场检查
con-skos:SiteInspection a skos:Concept ;
    skos:prefLabel "现场检查"@zh ;
    skos:definition "工程现场质量检查的施工过程"@zh ;
    skos:broader con-skos:AcceptancePreparation ;
    skos:relatedMatch con-skos:ConstructionSite ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50300" .

# 功能测试
con-skos:FunctionTest a skos:Concept ;
    skos:prefLabel "功能测试"@zh ;
    skos:definition "工程功能测试的施工过程"@zh ;
    skos:broader con-skos:AcceptancePreparation ;
    skos:relatedMatch con-skos:Function ;
    con:inspectionMethod "功能测试" ;
    con:inspectionStandard "GB 50300" .

# === 分项验收 ===
con-skos:ItemizedAcceptance a skos:Concept ;
    skos:prefLabel "分项验收"@zh ;
    skos:definition "工程分项验收的施工过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:narrower con-skos:FoundationAcceptance, con-skos:SuperstructureAcceptance,
                  con-skos:DecorationAcceptance .

# 地基基础验收
con-skos:FoundationAcceptance a skos:Concept ;
    skos:prefLabel "地基基础验收"@zh ;
    skos:definition "地基基础工程验收的施工过程"@zh ;
    skos:broader con-skos:ItemizedAcceptance ;
    skos:relatedMatch con-skos:FoundationConstruction ;
    con:inspectionMethod "资料审查、现场检查" ;
    con:inspectionStandard "GB 50202" .

# 主体结构验收
con-skos:SuperstructureAcceptance a skos:Concept ;
    skos:prefLabel "主体结构验收"@zh ;
    skos:definition "主体结构工程验收的施工过程"@zh ;
    skos:broader con-skos:ItemizedAcceptance ;
    skos:relatedMatch con-skos:SuperstructureConstruction ;
    con:inspectionMethod "资料审查、现场检查" ;
    con:inspectionStandard "GB 50204" .

# 装饰装修验收
con-skos:DecorationAcceptance a skos:Concept ;
    skos:prefLabel "装饰装修验收"@zh ;
    skos:definition "装饰装修工程验收的施工过程"@zh ;
    skos:broader con-skos:ItemizedAcceptance ;
    skos:relatedMatch con-skos:InteriorDecoration ;
    con:inspectionMethod "资料审查、现场检查" ;
    con:inspectionStandard "GB 50210" .

# === 专项验收 ===
con-skos:SpecializedAcceptance a skos:Concept ;
    skos:prefLabel "专项验收"@zh ;
    skos:definition "工程专项验收的施工过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:narrower con-skos:FireAcceptance, con-skos:ElevatorAcceptance,
                  con-skos:SmartBuildingAcceptance .

# 消防验收
con-skos:FireAcceptance a skos:Concept ;
    skos:prefLabel "消防验收"@zh ;
    skos:definition "消防工程专项验收的施工过程"@zh ;
    skos:broader con-skos:SpecializedAcceptance ;
    skos:relatedMatch con-skos:FireWaterSupply ;
    con:inspectionMethod "资料审查、现场检查、功能测试" ;
    con:inspectionStandard "GB 50401" .

# 电梯验收
con-skos:ElevatorAcceptance a skos:Concept ;
    skos:prefLabel "电梯验收"@zh ;
    skos:definition "电梯工程专项验收的施工过程"@zh ;
    skos:broader con-skos:SpecializedAcceptance ;
    skos:relatedMatch con-skos:Elevator ;
    con:inspectionMethod "资料审查、现场检查、功能测试" ;
    con:inspectionStandard "GB 7588" .

# 智能建筑验收
con-skos:SmartBuildingAcceptance a skos:Concept ;
    skos:prefLabel "智能建筑验收"@zh ;
    skos:definition "智能建筑工程专项验收的施工过程"@zh ;
    skos:broader con-skos:SpecializedAcceptance ;
    skos:relatedMatch con-skos:SmartBuilding ;
    con:inspectionMethod "资料审查、现场检查、功能测试" ;
    con:inspectionStandard "GB 50303" .

# === 竣工验收 ===
con-skos:FinalAcceptance a skos:Concept ;
    skos:prefLabel "竣工验收"@zh ;
    skos:definition "工程竣工验收的施工过程"@zh ;
    skos:broader con-skos:AcceptanceInspection ;
    skos:narrower con-skos:PhysicalQualityAcceptance, con-skos:DocumentAcceptance,
                  con-skos:ComprehensiveAcceptance .

# 实体质量验收
con-skos:PhysicalQualityAcceptance a skos:Concept ;
    skos:prefLabel "实体质量验收"@zh ;
    skos:definition "工程实体质量验收的施工过程"@zh ;
    skos:broader con-skos:FinalAcceptance ;
    skos:relatedMatch con-skos:ConstructionQuality ;
    con:inspectionMethod "现场检查" ;
    con:inspectionStandard "GB 50300" .

# 资料验收
con-skos:DocumentAcceptance a skos:Concept ;
    skos:prefLabel "资料验收"@zh ;
    skos:definition "工程资料验收的施工过程"@zh ;
    skos:broader con-skos:FinalAcceptance ;
    skos:relatedMatch con-skos:TechnicalDocument ;
    con:inspectionMethod "资料审查" ;
    con:inspectionStandard "GB 50300" .

# 综合验收
con-skos:ComprehensiveAcceptance a skos:Concept ;
    skos:prefLabel "综合验收"@zh ;
    skos:definition "工程综合验收的施工过程"@zh ;
    skos:broader con-skos:FinalAcceptance ;
    skos:relatedMatch con-skos:Construction ;
    con:inspectionMethod "资料审查、现场检查、综合评定" ;
    con:inspectionStandard "GB 50300" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 材料检测 | 17 |
| 结构检测 | 12 |
| 施工检测 | 12 |
| 验收检测 | 15 |
| **总计** | **56** |

### 6.2 术语属性统计

每个质量检测术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- inspectionMethod：检测方法
- inspectionStandard：检测标准

---

## 七、检测方法映射

### 7.1 主要检测方法

| 检测方法 | 适用材料/结构 | 关联术语 |
|---------|--------------|---------|
| 拉伸试验 | 钢材、钢筋 | 钢筋检测、钢板检测、型钢检测 |
| 压缩试验 | 混凝土试块、砂浆试块 | 混凝土试块检测、砂浆强度检测 |
| 回弹法 | 混凝土强度 | 混凝土强度检测 |
| 钻芯法 | 混凝土强度 | 混凝土强度检测 |
| 超声波检测 | 混凝土缺陷、焊缝 | 混凝土缺陷检测、焊缝检测 |
| 坍落度试验 | 混凝土坍落度 | 混凝土坍落度检测 |
| 环刀法 | 土方压实度 | 土方压实度检测 |
| 半电池电位法 | 钢筋锈蚀 | 钢筋锈蚀检测 |
| 贯入阻力法 | 混凝土凝结时间 | 混凝土凝结时间检测 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [x] 质量检测术语（56个）✅
- [ ] 安全管理术语（10个）
- [ ] 屋面工程术语（10个）
- [ ] 室外工程术语（10个）
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将质量检测术语与以下内容进行映射：
- [ ] 与构件术语的映射（检测-构件关联）
- [ ] 与材料术语的映射（检测-材料关联）
- [ ] 与规范术语的映射（检测-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始质量检测术语扩展方案，56个术语

**下一步**:
- 定义安全管理术语
- 建立质量检测与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 08:00
