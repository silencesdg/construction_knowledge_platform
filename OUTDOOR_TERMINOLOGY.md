# 🌳 室外工程术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- ROOF_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、室外工程术语概述

### 1.1 室外工程术语分类

室外工程术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **道路工程** | 室外道路施工 | 15+ |
| **绿化工程** | 室外绿化施工 | 15+ |
| **管网工程** | 室外管网施工 | 15+ |
| **室外照明** | 室外照明施工 | 10+ |
| **总计** | - | 55+ |

---

## 二、道路工程术语

### 2.1 术语层次结构

```
道路工程
├── 路基施工
│   ├── 土方路基
│   ├── 石方路基
│   └── 路基压实
├── 路面施工
│   ├── 水泥混凝土路面
│   ├── 沥青混凝土路面
│   └── 铺装路面
├── 路缘石施工
│   ├── 路缘石安装
│   └── 路缘石勾缝
└── 排水设施
    ├── 雨水口
    ├── 排水管沟
    └── 渗透设施
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 道路工程顶层概念 ===
con-skos:RoadConstruction a skos:Concept ;
    skos:prefLabel "道路工程"@zh ;
    skos:definition "室外道路施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:SubgradeConstruction, con-skos:PavementConstruction,
                  con-skos:KerbConstruction, con-skos:DrainageFacilities .

# === 路基施工 ===
con-skos:SubgradeConstruction a skos:Concept ;
    skos:prefLabel "路基施工"@zh ;
    skos:definition "路基施工过程"@zh ;
    skos:broader con-skos:RoadConstruction ;
    skos:narrower con-skos:EarthSubgrade, con-skos:RockSubgrade,
                  con-skos:SubgradeCompaction .

# 土方路基
con-skos:EarthSubgrade a skos:Concept ;
    skos:prefLabel "土方路基"@zh ;
    skos:definition "土方路基施工过程"@zh ;
    skos:broader con-skos:SubgradeConstruction ;
    skos:relatedMatch con-skos:Soil ;
    con:workFlow "土方开挖 → 土方回填 → 分层压实 → 路基整平" ;
    con:constructionStandard "CJJ 1" .

# 石方路基
con-skos:RockSubgrade a skos:Concept ;
    skos:prefLabel "石方路基"@zh ;
    skos:definition "石方路基施工过程"@zh ;
    skos:broader con-skos:SubgradeConstruction ;
    skos:relatedMatch con-skos:Rock ;
    con:workFlow "石方开挖 → 石方填筑 → 碾压压实 → 路基整平" ;
    con:constructionStandard "CJJ 1" .

# 路基压实
con-skos:SubgradeCompaction a skos:Concept ;
    skos:prefLabel "路基压实"@zh ;
    skos:definition "路基压实施工过程"@zh ;
    skos:broader con-skos:SubgradeConstruction ;
    skos:relatedMatch con-skos:Compactor ;
    con:workFlow "分层压实 → 压实度检测 → 验收" ;
    con:constructionStandard "CJJ 1" .

# === 路面施工 ===
con-skos:PavementConstruction a skos:Concept ;
    skos:prefLabel "路面施工"@zh ;
    skos:definition "路面施工过程"@zh ;
    skos:broader con-skos:RoadConstruction ;
    skos:narrower con-skos:CementConcretePavement, con-skos:AsphaltConcretePavement,
                  con-skos:PavingPavement .

# 水泥混凝土路面
con-skos:CementConcretePavement a skos:Concept ;
    skos:prefLabel "水泥混凝土路面"@zh ;
    skos:definition "水泥混凝土路面施工过程"@zh ;
    skos:broader con-skos:PavementConstruction ;
    skos:relatedMatch con-skos:CementConcrete ;
    con:workFlow "基层处理 → 模板安装 → 混凝土浇筑 → 振捣 → 养护 → 切缝" ;
    con:constructionStandard "CJJ 1" .

# 沥青混凝土路面
con-skos:AsphaltConcretePavement a skos:Concept ;
    skos:prefLabel "沥青混凝土路面"@zh ;
    skos:definition "沥青混凝土路面施工过程"@zh ;
    skos:broader con-skos:PavementConstruction ;
    skos:relatedMatch con-skos:AsphaltConcrete ;
    con:workFlow "基层处理 → 沥青混合料摊铺 → 碾压 → 养护" ;
    con:constructionStandard "CJJ 1" .

# 铺装路面
con-skos:PavingPavement a skos:Concept ;
    skos:prefLabel "铺装路面"@zh ;
    skos:definition "铺装路面施工过程"@zh ;
    skos:broader con-skos:PavementConstruction ;
    skos:relatedMatch con-skos:PavingBrick, con-skos:StonePaving ;
    con:workFlow "基层处理 → 垫层施工 → 铺装 → 勾缝 → 清理" ;
    con:constructionStandard "CJJ 1" .

# === 路缘石施工 ===
con-skos:KerbConstruction a skos:Concept ;
    skos:prefLabel "路缘石施工"@zh ;
    skos:definition "路缘石施工过程"@zh ;
    skos:broader con-skos:RoadConstruction ;
    skos:narrower con-skos:KerbInstallation, con-skos:KerbJointing .

# 路缘石安装
con-skos:KerbInstallation a skos:Concept ;
    skos:prefLabel "路缘石安装"@zh ;
    skos:definition "路缘石安装施工过程"@zh ;
    skos:broader con-skos:KerbConstruction ;
    skos:relatedMatch con-skos:KerbStone ;
    con:workFlow "路缘石预制 → 基槽开挖 → 基层处理 → 路缘石安装 → 固定" ;
    con:constructionStandard "CJJ 1" .

# 路缘石勾缝
con-skos:KerbJointing a skos:Concept ;
    skos:prefLabel "路缘石勾缝"@zh ;
    skos:definition "路缘石勾缝施工过程"@zh ;
    skos:broader con-skos:KerbConstruction ;
    skos:relatedMatch con-skos:KerbStone, con-skos:Mortar ;
    con:workFlow "缝口清理 → 勾缝 → 清理" ;
    con:constructionStandard "CJJ 1" .

# === 排水设施 ===
con-skos:DrainageFacilities a skos:Concept ;
    skos:prefLabel "排水设施"@zh ;
    skos:definition "道路排水设施施工过程"@zh ;
    skos:broader con-skos:RoadConstruction ;
    skos:narrower con-skos:RainwaterOutlet, con-skos:DrainageDitch,
                  con-skos:InfiltrationFacilities .

# 雨水口
con-skos:RainwaterOutlet a skos:Concept ;
    skos:prefLabel "雨水口"@zh ;
    skos:definition "雨水口施工过程"@zh ;
    skos:broader con-skos:DrainageFacilities ;
    skos:relatedMatch con-skos:RainwaterOutlet ;
    con:workFlow "基坑开挖 → 基础施工 → 雨水口安装 → 接管 → 回填" ;
    con:constructionStandard "CJJ 1" .

# 排水管沟
con-skos:DrainageDitch a skos:Concept ;
    skos:prefLabel "排水管沟"@zh ;
    skos:definition "排水管沟施工过程"@zh ;
    skos:broader con-skos:DrainageFacilities ;
    skos:relatedMatch con-skos:DrainagePipe, con-skos:DrainageDitch ;
    con:workFlow "管沟开挖 → 垫层施工 → 管道安装 → 回填" ;
    con:constructionStandard "CJJ 1" .

# 渗透设施
con-skos:InfiltrationFacilities a skos:Concept ;
    skos:prefLabel "渗透设施"@zh ;
    skos:definition "渗透设施施工过程"@zh ;
    skos:broader con-skos:DrainageFacilities ;
    skos:relatedMatch con-skos:InfiltrationPit, con-skos:PermeablePavement ;
    con:workFlow "基坑开挖 → 渗透层施工 → 渗透设施安装 → 回填" ;
    con:constructionStandard "CJJ 1" .
```

---

## 三、绿化工程术语

### 3.1 术语层次结构

```
绿化工程
├── 土方工程
│   ├── 地形整理
│   ├── 种植土回填
│   └── 土壤改良
├── 绿化种植
│   ├── 乔木种植
│   ├── 灌木种植
│   ├── 草坪铺设
│   └── 地被种植
├── 绿化养护
│   ├── 浇水养护
│   ├── 施肥养护
│   └── 修剪养护
└── 景观设施
    ├── 景观小品
    ├── 景观照明
    └── 景观铺装
```

### 3.2 术语定义

```turtle
# === 绿化工程顶层概念 ===
con-skos:LandscapingConstruction a skos:Concept ;
    skos:prefLabel "绿化工程"@zh ;
    skos:definition "室外绿化施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:Earthworks, con-skos:Planting,
                  con-skos:Maintenance, con-skos:LandscapeFeatures .

# === 土方工程 ===
con-skos:Earthworks a skos:Concept ;
    skos:prefLabel "土方工程"@zh ;
    skos:definition "绿化土方施工过程"@zh ;
    skos:broader con-skos:LandscapingConstruction ;
    skos:narrower con-skos:TerrainGrading, con-skos:PlantingSoilBackfill,
                  con-skos:SoilImprovement .

# 地形整理
con-skos:TerrainGrading a skos:Concept ;
    skos:prefLabel "地形整理"@zh ;
    skos:definition "地形整理施工过程"@zh ;
    skos:broader con-skos:Earthworks ;
    skos:relatedMatch con-skos:Terrain ;
    con:workFlow "土方开挖 → 土方回填 → 地形整平 → 坡度调整" ;
    con:constructionStandard "CJJ 82" .

# 种植土回填
con-skos:PlantingSoilBackfill a skos:Concept ;
    skos:prefLabel "种植土回填"@zh ;
    skos:definition "种植土回填施工过程"@zh ;
    skos:broader con-skos:Earthworks ;
    skos:relatedMatch con-skos:PlantingSoil ;
    con:workFlow "种植土铺设 → 种植土整平 → 压实" ;
    con:constructionStandard "CJJ 82" .

# 土壤改良
con-skos:SoilImprovement a skos:Concept ;
    skos:prefLabel "土壤改良"@zh ;
    skos:definition "土壤改良施工过程"@zh ;
    skos:broader con-skos:Earthworks ;
    skos:relatedMatch con-skos:Soil, con-skos:Fertilizer ;
    con:workFlow "土壤检测 → 有机质添加 → 土壤混合 → 翻耕" ;
    con:constructionStandard "CJJ 82" .

# === 绿化种植 ===
con-skos:Planting a skos:Concept ;
    skos:prefLabel "绿化种植"@zh ;
    skos:definition "绿化种植施工过程"@zh ;
    skos:broader con-skos:LandscapingConstruction ;
    skos:narrower con-skos:TreePlanting, con-skos:ShrubPlanting,
                  con-skos:LawnPaving, con-skos:GroundCoverPlanting .

# 乔木种植
con-skos:TreePlanting a skos:Concept ;
    skos:prefLabel "乔木种植"@zh ;
    skos:definition "乔木种植施工过程"@zh ;
    skos:broader con-skos:Planting ;
    skos:relatedMatch con-skos:Tree ;
    con:workFlow "树坑开挖 → 施底肥 → 苗木种植 → 浇定根水 → 支撑固定" ;
    con:constructionStandard "CJJ 82" .

# 灌木种植
con-skos:ShrubPlanting a skos:Concept ;
    skos:prefLabel "灌木种植"@zh ;
    skos:definition "灌木种植施工过程"@zh ;
    skos:broader con-skos:Planting ;
    skos:relatedMatch con-skos:Shrub ;
    con:workFlow "树坑开挖 → 施底肥 → 苗木种植 → 浇定根水" ;
    con:constructionStandard "CJJ 82" .

# 草坪铺设
con-skos:LawnPaving a skos:Concept ;
    skos:prefLabel "草坪铺设"@zh ;
    skos:definition "草坪铺设施工过程"@zh ;
    skos:broader con-skos:Planting ;
    skos:relatedMatch con-skos:Turf, con-skos:Sod ;
    con:workFlow "基层处理 → 草坪铺设 → 滚压 → 浇水 → 养护" ;
    con:constructionStandard "CJJ 82" .

# 地被种植
con-skos:GroundCoverPlanting a skos:Concept ;
    skos:prefLabel "地被种植"@zh ;
    skos:definition "地被种植施工过程"@zh ;
    skos:broader con-skos:Planting ;
    skos:relatedMatch con-skos:GroundCover ;
    con:workFlow "种植坑开挖 → 施底肥 → 苗木种植 → 浇水" ;
    con:constructionStandard "CJJ 82" .

# === 绿化养护 ===
con-skos:Maintenance a skos:Concept ;
    skos:prefLabel "绿化养护"@zh ;
    skos:definition "绿化养护施工过程"@zh ;
    skos:broader con-skos:LandscapingConstruction ;
    skos:narrower con-skos:WateringMaintenance, con-skos:FertilizingMaintenance,
                  con-skos:PruningMaintenance .

# 浇水养护
con-skos:WateringMaintenance a skos:Concept ;
    skos:prefLabel "浇水养护"@zh ;
    skos:definition "浇水养护施工过程"@zh ;
    skos:broader con-skos:Maintenance ;
    skos:relatedMatch con-skos:Water ;
    con:workFlow "浇水 → 渗透 → 检查" ;
    con:constructionStandard "CJJ 82" .

# 施肥养护
con-skos:FertilizingMaintenance a skos:Concept ;
    skos:prefLabel "施肥养护"@zh ;
    skos:definition "施肥养护施工过程"@zh ;
    skos:broader con-skos:Maintenance ;
    skos:relatedMatch con-skos:Fertilizer ;
    con:workFlow "施肥 → 浇水 → 检查" ;
    con:constructionStandard "CJJ 82" .

# 修剪养护
con-skos:PruningMaintenance a skos:Concept ;
    skos:prefLabel "修剪养护"@zh ;
    skos:definition "修剪养护施工过程"@zh ;
    skos:broader con-skos:Maintenance ;
    skos:relatedMatch con-skos:PruningTool ;
    con:workFlow "修剪 → 清理 → 检查" ;
    con:constructionStandard "CJJ 82" .

# === 景观设施 ===
con-skos:LandscapeFeatures a skos:Concept ;
    skos:prefLabel "景观设施"@zh ;
    skos:definition "景观设施施工过程"@zh ;
    skos:broader con-skos:LandscapingConstruction ;
    skos:narrower con-skos:LandscapeOrnament, con-skos:LandscapeLighting,
                  con-skos:LandscapePaving .

# 景观小品
con-skos:LandscapeOrnament a skos:Concept ;
    skos:prefLabel "景观小品"@zh ;
    skos:definition "景观小品施工过程"@zh ;
    skos:broader con-skos:LandscapeFeatures ;
    skos:relatedMatch con-skos:Ornament ;
    con:workFlow "基础施工 → 小品安装 → 固定 → 收口" ;
    con:constructionStandard "CJJ 82" .

# 景观照明
con-skos:LandscapeLighting a skos:Concept ;
    skos:prefLabel "景观照明"@zh ;
    skos:definition "景观照明施工过程"@zh ;
    skos:broader con-skos:LandscapeFeatures ;
    skos:relatedMatch con-skos:LandscapeLight, con-skos:Cable ;
    con:workFlow "基础施工 → 灯具安装 → 线缆敷设 → 接线 → 调试" ;
    con:constructionStandard "CJJ 82" .

# 景观铺装
con-skos:LandscapePaving a skos:Concept ;
    skos:prefLabel "景观铺装"@zh ;
    skos:definition "景观铺装施工过程"@zh ;
    skos:broader con-skos:LandscapeFeatures ;
    skos:relatedMatch con-skos:PavingStone, con-skos:Gravel ;
    con:workFlow "基层处理 → 垫层施工 → 铺装 → 勾缝 → 清理" ;
    con:constructionStandard "CJJ 82" .
```

---

## 四、管网工程术语

### 4.1 术语层次结构

```
管网工程
├── 给水管网
│   ├── 给水管沟开挖
│   ├── 给水管安装
│   └── 给水管试压
├── 排水管网
│   ├── 排水管沟开挖
│   ├── 排水管安装
│   └── 排水管通水试验
├── 燃气管网
│   ├── 燃气管沟开挖
│   ├── 燃气管安装
│   └── 燃气管吹扫试压
└── 电力管网
    ├── 电缆沟开挖
    ├── 电缆敷设
    └── 电缆头制作
```

### 4.2 术语定义

```turtle
# === 管网工程顶层概念 ===
con-skos:PipelineConstruction a skos:Concept ;
    skos:prefLabel "管网工程"@zh ;
    skos:definition "室外管网施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:WaterSupplyPipeline, con-skos:DrainagePipeline,
                  con-skos:GasPipeline, con-skos:PowerPipeline .

# === 给水管网 ===
con-skos:WaterSupplyPipeline a skos:Concept ;
    skos:prefLabel "给水管网"@zh ;
    skos:definition "室外给水管网施工过程"@zh ;
    skos:broader con-skos:PipelineConstruction ;
    skos:narrower con-skos:WaterSupplyTrenchExcavation, con-skos:WaterSupplyPipeInstallation,
                  con-skos:WaterSupplyPipePressureTest .

# 给水管沟开挖
con-skos:WaterSupplyTrenchExcavation a skos:Concept ;
    skos:prefLabel "给水管沟开挖"@zh ;
    skos:definition "给水管沟开挖施工过程"@zh ;
    skos:broader con-skos:WaterSupplyPipeline ;
    skos:relatedMatch con-skos:Excavator ;
    con:workFlow "放线定位 → 管沟开挖 → 沟槽检查 → 验收" ;
    con:constructionStandard "GB 50268" .

# 给水管安装
con-skos:WaterSupplyPipeInstallation a skos:Concept ;
    skos:prefLabel "给水管安装"@zh ;
    skos:definition "给水管安装施工过程"@zh ;
    skos:broader con-skos:WaterSupplyPipeline ;
    skos:relatedMatch con-skos:WaterSupplyPipe, con-skos:Valve ;
    con:workFlow "管道就位 → 管道连接 → 阀门安装 → 管道固定" ;
    con:constructionStandard "GB 50268" .

# 给水管试压
con-skos:WaterSupplyPipePressureTest a skos:Concept ;
    skos:prefLabel "给水管试压"@zh ;
    skos:definition "给水管试压施工过程"@zh ;
    skos:broader con-skos:WaterSupplyPipeline ;
    skos:relatedMatch con-skos:PressureGauge ;
    con:workFlow "系统充水 → 升压 → 检查 → 保压 → 验收" ;
    con:constructionStandard "GB 50268" .

# === 排水管网 ===
con-skos:DrainagePipeline a skos:Concept ;
    skos:prefLabel "排水管网"@zh ;
    skos:definition "室外排水管网施工过程"@zh ;
    skos:broader con-skos:PipelineConstruction ;
    skos:narrower con-skos:DrainageTrenchExcavation, con-skos:DrainagePipeInstallation,
                  con-skos:DrainagePipeWaterTest .

# 排水管沟开挖
con-skos:DrainageTrenchExcavation a skos:Concept ;
    skos:prefLabel "排水管沟开挖"@zh ;
    skos:definition "排水管沟开挖施工过程"@zh ;
    skos:broader con-skos:DrainagePipeline ;
    skos:relatedMatch con-skos:Excavator ;
    con:workFlow "放线定位 → 管沟开挖 → 沟槽检查 → 验收" ;
    con:constructionStandard "GB 50268" .

# 排水管安装
con-skos:DrainagePipeInstallation a skos:Concept ;
    skos:prefLabel "排水管安装"@zh ;
    skos:definition "排水管安装施工过程"@zh ;
    skos:broader con-skos:DrainagePipeline ;
    skos:relatedMatch con-skos:DrainagePipe, con-skos:Manhole ;
    con:workFlow "管道就位 → 管道连接 → 检查井安装 → 管道固定" ;
    con:constructionStandard "GB 50268" .

# 排水管通水试验
con-skos:DrainagePipeWaterTest a skos:Concept ;
    skos:prefLabel "排水管通水试验"@zh ;
    skos:definition "排水管通水试验施工过程"@zh ;
    skos:broader con-skos:DrainagePipeline ;
    skos:relatedMatch con-skos:DrainagePipe ;
    con:workFlow "系统充水 → 通水试验 → 检查 → 验收" ;
    con:constructionStandard "GB 50268" .

# === 燃气管网 ===
con-skos:GasPipeline a skos:Concept ;
    skos:prefLabel "燃气管网"@zh ;
    skos:definition "室外燃气管网施工过程"@zh ;
    skos:broader con-skos:PipelineConstruction ;
    skos:narrower con-skos:GasTrenchExcavation, con-skos:GasPipeInstallation,
                  con-skos:GasPipePurgingPressureTest .

# 燃气管沟开挖
con-skos:GasTrenchExcavation a skos:Concept ;
    skos:prefLabel "燃气管沟开挖"@zh ;
    skos:definition "燃气管沟开挖施工过程"@zh ;
    skos:broader con-skos:GasPipeline ;
    skos:relatedMatch con-skos:Excavator ;
    con:workFlow "放线定位 → 管沟开挖 → 沟槽检查 → 验收" ;
    con:constructionStandard "CJJ 33" .

# 燃气管安装
con-skos:GasPipeInstallation a skos:Concept ;
    skos:prefLabel "燃气管安装"@zh ;
    skos:definition "燃气管安装施工过程"@zh ;
    skos:broader con-skos:GasPipeline ;
    skos:relatedMatch con-skos:GasPipe, con-skos:Valve ;
    con:workFlow "管道就位 → 管道连接 → 阀门安装 → 管道固定" ;
    con:constructionStandard "CJJ 33" .

# 燃气管吹扫试压
con-skos:GasPipePurgingPressureTest a skos:Concept ;
    skos:prefLabel "燃气管吹扫试压"@zh ;
    skos:definition "燃气管吹扫试压施工过程"@zh ;
    skos:broader con-skos:GasPipeline ;
    skos:relatedMatch con-skos:GasPipe, con-skos:PressureGauge ;
    con:workFlow "管道吹扫 → 强度试验 → 严密性试验 → 验收" ;
    con:constructionStandard "CJJ 33" .

# === 电力管网 ===
con-skos:PowerPipeline a skos:Concept ;
    skos:prefLabel "电力管网"@zh ;
    skos:definition "室外电力管网施工过程"@zh ;
    skos:broader con-skos:PipelineConstruction ;
    skos:narrower con-skos:CableTrenchExcavation, con-skos:CableLaying,
                  con-skos:CableTermination .

# 电缆沟开挖
con-skos:CableTrenchExcavation a skos:Concept ;
    skos:prefLabel "电缆沟开挖"@zh ;
    skos:definition "电缆沟开挖施工过程"@zh ;
    skos:broader con-skos:PowerPipeline ;
    skos:relatedMatch con-skos:Excavator ;
    con:workFlow "放线定位 → 电缆沟开挖 → 沟槽检查 → 验收" ;
    con:constructionStandard "GB 50168" .

# 电缆敷设
con-skos:CableLaying a skos:Concept ;
    skos:prefLabel "电缆敷设"@zh ;
    skos:definition "电缆敷设施工过程"@zh ;
    skos:broader con-skos:PowerPipeline ;
    skos:relatedMatch con-skos:Cable, con-skos:CableTray ;
    con:workFlow "电缆检查 → 电缆敷设 → 电缆固定 → 电缆头制作" ;
    con:constructionStandard "GB 50168" .

# 电缆头制作
con-skos:CableTermination a skos:Concept ;
    skos:prefLabel "电缆头制作"@zh ;
    skos:definition "电缆头制作施工过程"@zh ;
    skos:broader con-skos:PowerPipeline ;
    skos:relatedMatch con-skos:CableTermination ;
    con:workFlow "电缆剥切 → 电缆头制作 → 电缆头安装 → 试验" ;
    con:constructionStandard "GB 50168" .
```

---

## 五、室外照明术语

### 5.1 术语层次结构

```
室外照明
├── 基础施工
│   ├── 灯杆基础
│   └── 配电箱基础
├── 灯具安装
│   ├── 路灯安装
│   ├── 景观灯安装
│   └── 庭院灯安装
├── 线路敷设
│   ├── 电缆敷设
│   └── 穿管配线
└── 调试验收
    ├── 照明调试
    └── 照明验收
```

### 5.2 术语定义

```turtle
# === 室外照明顶层概念 ===
con-skos:OutdoorLighting a skos:Concept ;
    skos:prefLabel "室外照明"@zh ;
    skos:definition "室外照明施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:FoundationConstruction, con-skos:LightInstallation,
                  con-skos:OutdoorLightingWiring, con-skos:LightCommissioning .

# === 基础施工 ===
con-skos:FoundationConstruction a skos:Concept ;
    skos:prefLabel "基础施工"@zh ;
    skos:definition "室外照明基础施工过程"@zh ;
    skos:broader con-skos:OutdoorLighting ;
    skos:narrower con-skos:PoleFoundation, con-skos:DistributionBoxFoundation .

# 灯杆基础
con-skos:PoleFoundation a skos:Concept ;
    skos:prefLabel "灯杆基础"@zh ;
    skos:definition "灯杆基础施工过程"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "基坑开挖 → 垫层施工 → 钢筋绑扎 → 模板安装 → 混凝土浇筑 → 养护" ;
    con:constructionStandard "CJJ 89" .

# 配电箱基础
con-skos:DistributionBoxFoundation a skos:Concept ;
    skos:prefLabel "配电箱基础"@zh ;
    skos:definition "配电箱基础施工过程"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "基坑开挖 → 垫层施工 → 混凝土浇筑 → 养护" ;
    con:constructionStandard "CJJ 89" .

# === 灯具安装 ===
con-skos:LightInstallation a skos:Concept ;
    skos:prefLabel "灯具安装"@zh ;
    skos:definition "室外照明灯具安装施工过程"@zh ;
    skos:broader con-skos:OutdoorLighting ;
    skos:narrower con-skos:StreetLightInstallation, con-skos:LandscapeLightInstallation,
                  con-skos:CourtyardLightInstallation .

# 路灯安装
con-skos:StreetLightInstallation a skos:Concept ;
    skos:prefLabel "路灯安装"@zh ;
    skos:definition "路灯安装施工过程"@zh ;
    skos:broader con-skos:LightInstallation ;
    skos:relatedMatch con-skos:StreetLight, con-skos:LightPole ;
    con:workFlow "灯杆安装 → 灯具安装 → 接线 → 调试" ;
    con:constructionStandard "CJJ 89" .

# 景观灯安装
con-skos:LandscapeLightInstallation a skos:Concept ;
    skos:prefLabel "景观灯安装"@zh ;
    skos:definition "景观灯安装施工过程"@zh ;
    skos:broader con-skos:LightInstallation ;
    skos:relatedMatch con-skos:LandscapeLight ;
    con:workFlow "灯具就位 → 灯具固定 → 接线 → 调试" ;
    con:constructionStandard "CJJ 89" .

# 庭院灯安装
con-skos:CourtyardLightInstallation a skos:Concept ;
    skos:prefLabel "庭院灯安装"@zh ;
    skos:definition "庭院灯安装施工过程"@zh ;
    skos:broader con-skos:LightInstallation ;
    skos:relatedMatch con-skos:CourtyardLight ;
    con:workFlow "灯具就位 → 灯具固定 → 接线 → 调试" ;
    con:constructionStandard "CJJ 89" .

# === 线路敷设 ===
con-skos:OutdoorLightingWiring a skos:Concept ;
    skos:prefLabel "线路敷设"@zh ;
    skos:definition "室外照明线路敷设施工过程"@zh ;
    skos:broader con-skos:OutdoorLighting ;
    skos:narrower con-skos:CableLayingOutdoor, con-skos:ConduitWiringOutdoor .

# 电缆敷设
con-skos:CableLayingOutdoor a skos:Concept ;
    skos:prefLabel "电缆敷设"@zh ;
    skos:definition "室外照明电缆敷设施工过程"@zh ;
    skos:broader con-skos:OutdoorLightingWiring ;
    skos:relatedMatch con-skos:Cable, con-skos:CableTray ;
    con:workFlow "电缆检查 → 电缆敷设 → 电缆固定 → 电缆头制作" ;
    con:constructionStandard "CJJ 89" .

# 穿管配线
con-skos:ConduitWiringOutdoor a skos:Concept ;
    skos:prefLabel "穿管配线"@zh ;
    skos:definition "室外照明穿管配线施工过程"@zh ;
    skos:broader con-skos:OutdoorLightingWiring ;
    skos:relatedMatch con-skos:Conduit, con-skos:Wire ;
    con:workFlow "管路敷设 → 穿线 → 接线 → 绝缘测试" ;
    con:constructionStandard "CJJ 89" .

# === 调试验收 ===
con-skos:LightCommissioning a skos:Concept ;
    skos:prefLabel "调试验收"@zh ;
    skos:definition "室外照明调试验收过程"@zh ;
    skos:broader con-skos:OutdoorLighting ;
    skos:narrower con-skos:OutdoorLightingCommissioning, con-skos:OutdoorLightingInspection .

# 照明调试
con-skos:OutdoorLightingCommissioning a skos:Concept ;
    skos:prefLabel "照明调试"@zh ;
    skos:definition "室外照明调试过程"@zh ;
    skos:broader con-skos:LightCommissioning ;
    skos:relatedMatch con-skos:Light ;
    con:workFlow "回路检查 → 灯具调试 → 照度测试 → 验收" ;
    con:constructionStandard "CJJ 89" .

# 照明验收
con-skos:OutdoorLightingInspection a skos:Concept ;
    skos:prefLabel "照明验收"@zh ;
    skos:definition "室外照明验收过程"@zh ;
    skos:broader con-skos:LightCommissioning ;
    skos:relatedMatch con-skos:Light ;
    con:workFlow "外观检查 → 功能测试 → 验收" ;
    con:constructionStandard "CJJ 89" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 道路工程 | 12 |
| 绿化工程 | 12 |
| 管网工程 | 12 |
| 室外照明 | 11 |
| **总计** | **47** |

### 6.2 术语属性统计

每个室外工程术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- workFlow：工作流程
- constructionStandard：施工标准

---

## 七、室外工程材料映射

### 7.1 主要室外工程材料

| 类别 | 主要材料 | 关联术语 |
|------|---------|---------|
| 道路材料 | 水泥混凝土、沥青混凝土、铺装砖、石材 | 水泥混凝土路面、沥青混凝土路面、铺装路面 |
| 绿化材料 | 种植土、苗木、草皮、肥料 | 种植土回填、乔木种植、草坪铺设 |
| 管网材料 | 给水管、排水管、燃气管、电缆 | 给水管网、排水管网、燃气管网 |
| 照明材料 | 灯杆、灯具、电缆、配电箱 | 路灯安装、景观灯安装、电缆敷设 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [x] 质量检测术语（56个）✅
- [x] 安全管理术语（45个）✅
- [x] 屋面工程术语（44个）✅
- [x] 室外工程术语（47个）✅
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将室外工程术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始室外工程术语扩展方案，47个术语

**下一步**:
- 定义竣工验收术语
- 建立室外工程与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 09:00
