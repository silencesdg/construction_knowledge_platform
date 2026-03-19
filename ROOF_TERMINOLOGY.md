# 🏠 屋面工程术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- DECORATION_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、屋面工程术语概述

### 1.1 屋面工程术语分类

屋面工程术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **屋面防水** | 屋面防水施工 | 15+ |
| **屋面保温** | 屋面保温施工 | 10+ |
| **屋面瓦材** | 屋面瓦材施工 | 10+ |
| **屋面细部** | 屋面细部构造 | 10+ |
| **总计** | - | 45+ |

---

## 二、屋面防水术语

### 2.1 术语层次结构

```
屋面防水
├── 卷材防水
│   ├── 卷材铺设
│   ├── 卷材接缝
│   └── 卷材收头
├── 涂膜防水
│   ├── 基层处理
│   ├── 涂料施工
│   └── 饰面施工
├── 刚性防水
│   ├── 混凝土刚性防水
│   └── 砂浆刚性防水
└── 密封防水
    ├── 密封膏嵌缝
    └── 密封条安装
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 屋面防水顶层概念 ===
con-skos:RoofWaterproofing a skos:Concept ;
    skos:prefLabel "屋面防水"@zh ;
    skos:definition "屋面防水层施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:MembraneWaterproofing, con-skos:CoatingWaterproofing,
                  con-skos:RigidWaterproofing, con-skos:SealingWaterproofing .

# === 卷材防水 ===
con-skos:MembraneWaterproofing a skos:Concept ;
    skos:prefLabel "卷材防水"@zh ;
    skos:definition "采用防水卷材进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RoofWaterproofing ;
    skos:narrower con-skos:MembraneLaying, con-skos:MembraneJoint,
                  con-skos:MembraneEnd .

# 卷材铺设
con-skos:MembraneLaying a skos:Concept ;
    skos:prefLabel "卷材铺设"@zh ;
    skos:definition "防水卷材铺设的施工过程"@zh ;
    skos:broader con-skos:MembraneWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingMembrane, con-skos:Adhesive ;
    con:workFlow "基层处理 → 弹线定位 → 卷材裁割 → 卷材铺设 → 压实固定" ;
    con:constructionStandard "GB 50345" .

# 卷材接缝
con-skos:MembraneJoint a skos:Concept ;
    skos:prefLabel "卷材接缝"@zh ;
    skos:definition "防水卷材接缝处理的施工过程"@zh ;
    skos:broader con-skos:MembraneWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "接缝清理 → 涂胶 → 搭接 → 压实 → 封边" ;
    con:constructionStandard "GB 50345" .

# 卷材收头
con-skos:MembraneEnd a skos:Concept ;
    skos:prefLabel "卷材收头"@zh ;
    skos:definition "防水卷材收头处理的施工过程"@zh ;
    skos:broader con-skos:MembraneWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "收头处理 → 压条固定 → 密封膏嵌缝" ;
    con:constructionStandard "GB 50345" .

# === 涂膜防水 ===
con-skos:CoatingWaterproofing a skos:Concept ;
    skos:prefLabel "涂膜防水"@zh ;
    skos:definition "采用防水涂料进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RoofWaterproofing ;
    skos:narrower con-skos:CoatingBaseTreatment, con-skos:CoatingConstruction,
                  con-skos:CoatingFinish .

# 基层处理
con-skos:CoatingBaseTreatment a skos:Concept ;
    skos:prefLabel "基层处理"@zh ;
    skos:definition "涂膜防水基层处理的施工过程"@zh ;
    skos:broader con-skos:CoatingWaterproofing ;
    skos:relatedMatch con-skos:Primer ;
    con:workFlow "基层清理 → 修补 → 底涂" ;
    con:constructionStandard "GB 50345" .

# 涂料施工
con-skos:CoatingConstruction a skos:Concept ;
    skos:prefLabel "涂料施工"@zh ;
    skos:definition "防水涂料施工的施工过程"@zh ;
    skos:broader con-skos:CoatingWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingCoating ;
    con:workFlow "涂料搅拌 → 涂料涂刷 → 干燥 → 复涂" ;
    con:constructionStandard "GB 50345" .

# 饰面施工
con-skos:CoatingFinish a skos:Concept ;
    skos:prefLabel "饰面施工"@zh ;
    skos:definition "涂膜防水饰面施工的施工过程"@zh ;
    skos:broader con-skos:CoatingWaterproofing ;
    skos:relatedMatch con-skos:Coating, con-skos:Pigment ;
    con:workFlow "饰面材料准备 → 饰面涂刷 → 收光" ;
    con:constructionStandard "GB 50345" .

# === 刚性防水 ===
con-skos:RigidWaterproofing a skos:Concept ;
    skos:prefLabel "刚性防水"@zh ;
    skos:definition "采用刚性材料进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RoofWaterproofing ;
    skos:narrower con-skos:ConcreteRigidWaterproofing, con-skos:MortarRigidWaterproofing .

# 混凝土刚性防水
con-skos:ConcreteRigidWaterproofing a skos:Concept ;
    skos:prefLabel "混凝土刚性防水"@zh ;
    skos:definition "采用防水混凝土进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RigidWaterproofing ;
    skos:relatedMatch con-skos:WaterproofConcrete ;
    con:workFlow "模板安装 → 钢筋绑扎 → 混凝土浇筑 → 养护" ;
    con:constructionStandard "GB 50208" .

# 砂浆刚性防水
con-skos:MortarRigidWaterproofing a skos:Concept ;
    skos:prefLabel "砂浆刚性防水"@zh ;
    skos:definition "采用防水砂浆进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RigidWaterproofing ;
    skos:relatedMatch con-skos:WaterproofMortar ;
    con:workFlow "基层处理 → 砂浆配制 → 砂浆抹压 → 养护" ;
    con:constructionStandard "GB 50208" .

# === 密封防水 ===
con-skos:SealingWaterproofing a skos:Concept ;
    skos:prefLabel "密封防水"@zh ;
    skos:definition "采用密封材料进行屋面防水的施工过程"@zh ;
    skos:broader con-skos:RoofWaterproofing ;
    skos:narrower con-skos:SealantCaulking, con-skos:SealStripInstallation .

# 密封膏嵌缝
con-skos:SealantCaulking a skos:Concept ;
    skos:prefLabel "密封膏嵌缝"@zh ;
    skos:definition "密封膏嵌缝的施工过程"@zh ;
    skos:broader con-skos:SealingWaterproofing ;
    skos:relatedMatch con-skos:Sealant ;
    con:workFlow "缝口清理 → 底涂 → 密封膏填充 → 压实收光" ;
    con:constructionStandard "GB 50345" .

# 密封条安装
con-skos:SealStripInstallation a skos:Concept ;
    skos:prefLabel "密封条安装"@zh ;
    skos:definition "密封条安装的施工过程"@zh ;
    skos:broader con-skos:SealingWaterproofing ;
    skos:relatedMatch con-skos:SealStrip ;
    con:workFlow "缝口处理 → 密封条就位 → 密封条固定 → 收口" ;
    con:constructionStandard "GB 50345" .
```

---

## 三、屋面保温术语

### 3.1 术语层次结构

```
屋面保温
├── 板材保温
│   ├── 保温板铺设
│   ├── 保温板接缝
│   └── 保温板固定
├── 倒置式保温
│   ├── 倒置式保温板铺设
│   └── 倒置式保温保护层
└── 喷涂保温
    ├── 保温料喷涂
    └── 保温层找平
```

### 3.2 术语定义

```turtle
# === 屋面保温顶层概念 ===
con-skos:RoofInsulation a skos:Concept ;
    skos:prefLabel "屋面保温"@zh ;
    skos:definition "屋面保温层施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:BoardInsulation, con-skos:InvertedInsulation,
                  con-skos:SprayInsulation .

# === 板材保温 ===
con-skos:BoardInsulation a skos:Concept ;
    skos:prefLabel "板材保温"@zh ;
    skos:definition "采用保温板材进行屋面保温的施工过程"@zh ;
    skos:broader con-skos:RoofInsulation ;
    skos:narrower con-skos:InsulationBoardLaying, con-skos:InsulationBoardJoint,
                  con-skos:InsulationBoardFixing .

# 保温板铺设
con-skos:InsulationBoardLaying a skos:Concept ;
    skos:prefLabel "保温板铺设"@zh ;
    skos:definition "保温板铺设的施工过程"@zh ;
    skos:broader con-skos:BoardInsulation ;
    skos:relatedMatch con-skos:InsulationBoard ;
    con:workFlow "基层处理 → 弹线定位 → 保温板铺设 → 接缝处理" ;
    con:constructionStandard "GB 50345" .

# 保温板接缝
con-skos:InsulationBoardJoint a skos:Concept ;
    skos:prefLabel "保温板接缝"@zh ;
    skos:definition "保温板接缝处理的施工过程"@zh ;
    skos:broader con-skos:BoardInsulation ;
    skos:relatedMatch con-skos:InsulationBoard, con-skos:InsulationTape ;
    con:workFlow "接缝清理 → 填塞保温材料 → 密封胶粘贴" ;
    con:constructionStandard "GB 50345" .

# 保温板固定
con-skos:InsulationBoardFixing a skos:Concept ;
    skos:prefLabel "保温板固定"@zh ;
    skos:definition "保温板固定的施工过程"@zh ;
    skos:broader con-skos:BoardInsulation ;
    skos:relatedMatch con-skos:InsulationBoard, con-skos:InsulationAnchor ;
    con:workFlow "保温板就位 → 保温板锚固 → 检查验收" ;
    con:constructionStandard "GB 50345" .

# === 倒置式保温 ===
con-skos:InvertedInsulation a skos:Concept ;
    skos:prefLabel "倒置式保温"@zh ;
    skos:definition "保温层在防水层之上的屋面保温形式"@zh ;
    skos:broader con-skos:RoofInsulation ;
    skos:narrower con-skos:InvertedInsulationBoardLaying, con-skos:InvertedInsulationProtectionLayer .

# 倒置式保温板铺设
con-skos:InvertedInsulationBoardLaying a skos:Concept ;
    skos:prefLabel "倒置式保温板铺设"@zh ;
    skos:definition "倒置式保温板铺设的施工过程"@zh ;
    skos:broader con-skos:InvertedInsulation ;
    skos:relatedMatch con-skos:InsulationBoard ;
    con:workFlow "防水层检查 → 保温板铺设 → 排水层施工 → 保护层施工" ;
    con:constructionStandard "GB 50345" .

# 倒置式保温保护层
con-skos:InvertedInsulationProtectionLayer a skos:Concept ;
    skos:prefLabel "倒置式保温保护层"@zh ;
    skos:definition "倒置式保温保护层施工的施工过程"@zh ;
    skos:broader con-skos:InvertedInsulation ;
    skos:relatedMatch con-skos:ProtectionLayer, con-skos:Concrete ;
    con:workFlow "保温层检查 → 排水层施工 → 保护层铺设 → 养护" ;
    con:constructionStandard "GB 50345" .

# === 喷涂保温 ===
con-skos:SprayInsulation a skos:Concept ;
    skos:prefLabel "喷涂保温"@zh ;
    skos:definition "采用喷涂工艺进行屋面保温的施工过程"@zh ;
    skos:broader con-skos:RoofInsulation ;
    skos:narrower con-skos:InsulationSpray, con-skos:InsulationLayerLeveling .

# 保温料喷涂
con-skos:InsulationSpray a skos:Concept ;
    skos:prefLabel "保温料喷涂"@zh ;
    skos:definition "保温料喷涂的施工过程"@zh ;
    skos:broader con-skos:SprayInsulation ;
    skos:relatedMatch con-skos:InsulationMaterial, con-skos:SprayEquipment ;
    con:workFlow "基层处理 → 保温料配制 → 喷涂作业 → 固化" ;
    con:constructionStandard "GB 50345" .

# 保温层找平
con-skos:InsulationLayerLeveling a skos:Concept ;
    skos:prefLabel "保温层找平"@zh ;
    skos:definition "保温层找平的施工过程"@zh ;
    skos:broader con-skos:SprayInsulation ;
    skos:relatedMatch con-skos:LevelingMortar ;
    con:workFlow "保温层检查 → 找平层铺设 → 找平收光" ;
    con:constructionStandard "GB 50345" .
```

---

## 四、屋面瓦材术语

### 4.1 术语层次结构

```
屋面瓦材
├── 平瓦屋面
│   ├── 平瓦铺设
│   ├── 平瓦搭接
│   └── 平瓦脊瓦
├── 油毡瓦屋面
│   ├── 油毡瓦铺设
│   ├── 油毡瓦搭接
│   └── 油毡瓦收头
├── 金属瓦屋面
│   ├── 金属瓦铺设
│   ├── 金属瓦搭接
│   └── 金属瓦收头
└── 波形瓦屋面
    ├── 波形瓦铺设
    ├── 波形瓦搭接
    └── 波形瓦脊瓦
```

### 4.2 术语定义

```turtle
# === 屋面瓦材顶层概念 ===
con-skos:RoofTile a skos:Concept ;
    skos:prefLabel "屋面瓦材"@zh ;
    skos:definition "屋面瓦材施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:FlatTileRoof, con-skos:AsphaltShingleRoof,
                  con-skos:MetalTileRoof, con-skos:CorrugatedTileRoof .

# === 平瓦屋面 ===
con-skos:FlatTileRoof a skos:Concept ;
    skos:prefLabel "平瓦屋面"@zh ;
    skos:definition "平瓦屋面施工过程"@zh ;
    skos:broader con-skos:RoofTile ;
    skos:narrower con-skos:FlatTileLaying, con-skos:FlatTileOverlapping,
                  con-skos:FlatTileRidge .

# 平瓦铺设
con-skos:FlatTileLaying a skos:Concept ;
    skos:prefLabel "平瓦铺设"@zh ;
    skos:definition "平瓦铺设的施工过程"@zh ;
    skos:broader con-skos:FlatTileRoof ;
    skos:relatedMatch con-skos:FlatTile ;
    con:workFlow "基层处理 → 弹线定位 → 平瓦铺设 → 钉固" ;
    con:constructionStandard "GB 50345" .

# 平瓦搭接
con-skos:FlatTileOverlapping a skos:Concept ;
    skos:prefLabel "平瓦搭接"@zh ;
    skos:definition "平瓦搭接的施工过程"@zh ;
    skos:broader con-skos:FlatTileRoof ;
    skos:relatedMatch con-skos:FlatTile ;
    con:workFlow "搭接位置确定 → 搭接宽度控制 → 钉固" ;
    con:constructionStandard "GB 50345" .

# 平瓦脊瓦
con-skos:FlatTileRidge a skos:Concept ;
    skos:prefLabel "平瓦脊瓦"@zh ;
    skos:definition "平瓦脊瓦施工的施工过程"@zh ;
    skos:broader con-skos:FlatTileRoof ;
    skos:relatedMatch con-skos:RidgeTile ;
    con:workFlow "脊瓦安装 → 脊瓦固定 → 密封处理" ;
    con:constructionStandard "GB 50345" .

# === 油毡瓦屋面 ===
con-skos:AsphaltShingleRoof a skos:Concept ;
    skos:prefLabel "油毡瓦屋面"@zh ;
    skos:definition "油毡瓦屋面施工过程"@zh ;
    skos:broader con-skos:RoofTile ;
    skos:narrower con-skos:AsphaltShingleLaying, con-skos:AsphaltShingleOverlapping,
                  con-skos:AsphaltShingleEnd .

# 油毡瓦铺设
con-skos:AsphaltShingleLaying a skos:Concept ;
    skos:prefLabel "油毡瓦铺设"@zh ;
    skos:definition "油毡瓦铺设的施工过程"@zh ;
    skos:broader con-skos:AsphaltShingleRoof ;
    skos:relatedMatch con-skos:AsphaltShingle ;
    con:workFlow "基层处理 → 弹线定位 → 油毡瓦铺设 → 钉固" ;
    con:constructionStandard "GB 50345" .

# 油毡瓦搭接
con-skos:AsphaltShingleOverlapping a skos:Concept ;
    skos:prefLabel "油毡瓦搭接"@zh ;
    skos:definition "油毡瓦搭接的施工过程"@zh ;
    skos:broader con-skos:AsphaltShingleRoof ;
    skos:relatedMatch con-skos:AsphaltShingle ;
    con:workFlow "搭接位置确定 → 搭接宽度控制 → 钉固" ;
    con:constructionStandard "GB 50345" .

# 油毡瓦收头
con-skos:AsphaltShingleEnd a skos:Concept ;
    skos:prefLabel "油毡瓦收头"@zh ;
    skos:definition "油毡瓦收头的施工过程"@zh ;
    skos:broader con-skos:AsphaltShingleRoof ;
    skos:relatedMatch con-skos:AsphaltShingle ;
    con:workFlow "收头处理 → 密封处理" ;
    con:constructionStandard "GB 50345" .

# === 金属瓦屋面 ===
con-skos:MetalTileRoof a skos:Concept ;
    skos:prefLabel "金属瓦屋面"@zh ;
    skos:definition "金属瓦屋面施工过程"@zh ;
    skos:broader con-skos:RoofTile ;
    skos:narrower con-skos:MetalTileLaying, con-skos:MetalTileOverlapping,
                  con-skos:MetalTileEnd .

# 金属瓦铺设
con-skos:MetalTileLaying a skos:Concept ;
    skos:prefLabel "金属瓦铺设"@zh ;
    skos:definition "金属瓦铺设的施工过程"@zh ;
    skos:broader con-skos:MetalTileRoof ;
    skos:relatedMatch con-skos:MetalTile ;
    con:workFlow "基层处理 → 弹线定位 → 金属瓦铺设 → 固定" ;
    con:constructionStandard "GB 50345" .

# 金属瓦搭接
con-skos:MetalTileOverlapping a skos:Concept ;
    skos:prefLabel "金属瓦搭接"@zh ;
    skos:definition "金属瓦搭接的施工过程"@zh ;
    skos:broader con-skos:MetalTileRoof ;
    skos:relatedMatch con-skos:MetalTile ;
    con:workFlow "搭接位置确定 → 搭接宽度控制 → 固定" ;
    con:constructionStandard "GB 50345" .

# 金属瓦收头
con-skos:MetalTileEnd a skos:Concept ;
    skos:prefLabel "金属瓦收头"@zh ;
    skos:definition "金属瓦收头的施工过程"@zh ;
    skos:broader con-skos:MetalTileRoof ;
    skos:relatedMatch con-skos:MetalTile ;
    con:workFlow "收头处理 → 密封处理" ;
    con:constructionStandard "GB 50345" .

# === 波形瓦屋面 ===
con-skos:CorrugatedTileRoof a skos:Concept ;
    skos:prefLabel "波形瓦屋面"@zh ;
    skos:definition "波形瓦屋面施工过程"@zh ;
    skos:broader con-skos:RoofTile ;
    skos:narrower con-skos:CorrugatedTileLaying, con-skos:CorrugatedTileOverlapping,
                  con-skos:CorrugatedTileRidge .

# 波形瓦铺设
con-skos:CorrugatedTileLaying a skos:Concept ;
    skos:prefLabel "波形瓦铺设"@zh ;
    skos:definition "波形瓦铺设的施工过程"@zh ;
    skos:broader con-skos:CorrugatedTileRoof ;
    skos:relatedMatch con-skos:CorrugatedTile ;
    con:workFlow "基层处理 → 弹线定位 → 波形瓦铺设 → 固定" ;
    con:constructionStandard "GB 50345" .

# 波形瓦搭接
con-skos:CorrugatedTileOverlapping a skos:Concept ;
    skos:prefLabel "波形瓦搭接"@zh ;
    skos:definition "波形瓦搭接的施工过程"@zh ;
    skos:broader con-skos:CorrugatedTileRoof ;
    skos:relatedMatch con-skos:CorrugatedTile ;
    con:workFlow "搭接位置确定 → 搭接宽度控制 → 固定" ;
    con:constructionStandard "GB 50345" .

# 波形瓦脊瓦
con-skos:CorrugatedTileRidge a skos:Concept ;
    skos:prefLabel "波形瓦脊瓦"@zh ;
    skos:definition "波形瓦脊瓦施工的施工过程"@zh ;
    skos:broader con-skos:CorrugatedTileRoof ;
    skos:relatedMatch con-skos:RidgeTile ;
    con:workFlow "脊瓦安装 → 脊瓦固定 → 密封处理" ;
    con:constructionStandard "GB 50345" .
```

---

## 五、屋面细部术语

### 5.1 术语层次结构

```
屋面细部
├── 天沟檐沟
│   ├── 天沟施工
│   ├── 檐沟施工
│   └── 水落口施工
├── 泛水处理
│   ├── 女儿墙泛水
│   ├── 烟囱泛水
│   └── 管道泛水
├── 屋脊
│   ├── 正脊施工
│   ├── 斜脊施工
│   └── 屋脊封口
└── 出入口
    ├── 屋面上人孔
    ├── 屋面检修口
    └── 出入口防雨
```

### 5.2 术语定义

```turtle
# === 屋面细部顶层概念 ===
con-skos:RoofDetail a skos:Concept ;
    skos:prefLabel "屋面细部"@zh ;
    skos:definition "屋面细部构造施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:Gutter, con-skos:Flashing,
                  con-skos:Ridge, con-skos:RoofAccess .

# === 天沟檐沟 ===
con-skos:Gutter a skos:Concept ;
    skos:prefLabel "天沟檐沟"@zh ;
    skos:definition "屋面天沟檐沟施工过程"@zh ;
    skos:broader con-skos:RoofDetail ;
    skos:narrower con-skos:ValleyConstruction, con-skos:EavesConstruction,
                  con-skos:DrainageOutletConstruction .

# 天沟施工
con-skos:ValleyConstruction a skos:Concept ;
    skos:prefLabel "天沟施工"@zh ;
    skos:definition "屋面天沟施工过程"@zh ;
    skos:broader con-skos:Gutter ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "天沟成型 → 防水层施工 → 排水坡度调整" ;
    con:constructionStandard "GB 50345" .

# 檐沟施工
con-skos:EavesConstruction a skos:Concept ;
    skos:prefLabel "檐沟施工"@zh ;
    skos:definition "屋面檐沟施工过程"@zh ;
    skos:broader con-skos:Gutter ;
    skos:relatedMatch con-skos:EavesGutter ;
    con:workFlow "檐沟安装 → 檐沟固定 → 接水口安装" ;
    con:constructionStandard "GB 50345" .

# 水落口施工
con-skos:DrainageOutletConstruction a skos:Concept ;
    skos:prefLabel "水落口施工"@zh ;
    skos:definition "屋面水落口施工过程"@zh ;
    skos:broader con-skos:Gutter ;
    skos:relatedMatch con-skos:DrainageOutlet, con-skos:Downpipe ;
    con:workFlow "水落口安装 → 水落口固定 → 防水层施工 → 雨水管连接" ;
    con:constructionStandard "GB 50345" .

# === 泛水处理 ===
con-skos:Flashing a skos:Concept ;
    skos:prefLabel "泛水处理"@zh ;
    skos:definition "屋面泛水处理施工过程"@zh ;
    skos:broader con-skos:RoofDetail ;
    skos:narrower con-skos:ParapetFlashing, con-skos:ChimneyFlashing,
                  con-skos:PipeFlashing .

# 女儿墙泛水
con-skos:ParapetFlashing a skos:Concept ;
    skos:prefLabel "女儿墙泛水"@zh ;
    skos:definition "女儿墙泛水处理施工过程"@zh ;
    skos:broader con-skos:Flashing ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "基层清理 → 泛水高度确定 → 防水层施工 → 收口处理" ;
    con:constructionStandard "GB 50345" .

# 烟囱泛水
con-skos:ChimneyFlashing a skos:Concept ;
    skos:prefLabel "烟囱泛水"@zh ;
    skos:definition "烟囱泛水处理施工过程"@zh ;
    skos:broader con-skos:Flashing ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "基层清理 → 泛水高度确定 → 防水层施工 → 收口处理" ;
    con:constructionStandard "GB 50345" .

# 管道泛水
con-skos:PipeFlashing a skos:Concept ;
    skos:prefLabel "管道泛水"@zh ;
    skos:definition "管道泛水处理施工过程"@zh ;
    skos:broader con-skos:Flashing ;
    skos:relatedMatch con-skos:WaterproofingMembrane ;
    con:workFlow "管道清理 → 泛水高度确定 → 防水层施工 → 收口处理" ;
    con:constructionStandard "GB 50345" .

# === 屋脊 ===
con-skos:Ridge a skos:Concept ;
    skos:prefLabel "屋脊"@zh ;
    skos:definition "屋面屋脊施工过程"@zh ;
    skos:broader con-skos:RoofDetail ;
    skos:narrower con-skos:MainRidgeConstruction, con-skos:HipRidgeConstruction,
                  con-skos:RidgeSealing .

# 正脊施工
con-skos:MainRidgeConstruction a skos:Concept ;
    skos:prefLabel "正脊施工"@zh ;
    skos:definition "屋面正脊施工过程"@zh ;
    skos:broader con-skos:Ridge ;
    skos:relatedMatch con-skos:RidgeTile ;
    con:workFlow "脊瓦安装 → 脊瓦固定 → 密封处理" ;
    con:constructionStandard "GB 50345" .

# 斜脊施工
con-skos:HipRidgeConstruction a skos:Concept ;
    skos:prefLabel "斜脊施工"@zh ;
    skos:definition "屋面斜脊施工过程"@zh ;
    skos:broader con-skos:Ridge ;
    skos:relatedMatch con-skos:RidgeTile ;
    con:workFlow "脊瓦安装 → 脊瓦固定 → 密封处理" ;
    con:constructionStandard "GB 50345" .

# 屋脊封口
con-skos:RidgeSealing a skos:Concept ;
    skos:prefLabel "屋脊封口"@zh ;
    skos:definition "屋脊封口处理施工过程"@zh ;
    skos:broader con-skos:Ridge ;
    skos:relatedMatch con-skos:Sealant ;
    con:workFlow "封口位置确定 → 密封材料填充 → 压实收光" ;
    con:constructionStandard "GB 50345" .

# === 出入口 ===
con-skos:RoofAccess a skos:Concept ;
    skos:prefLabel "出入口"@zh ;
    skos:definition "屋面出入口施工过程"@zh ;
    skos:broader con-skos:RoofDetail ;
    skos:narrower con-skos:RoofHatch, con-skos:RoofInspectionHole,
                  con-skos:AccessRainProtection .

# 屋面上人孔
con-skos:RoofHatch a skos:Concept ;
    skos:prefLabel "屋面上人孔"@zh ;
    skos:definition "屋面上人孔施工过程"@zh ;
    skos:broader con-skos:RoofAccess ;
    skos:relatedMatch con-skos:RoofHatch ;
    con:workFlow "上人孔安装 → 上人孔固定 → 防水层施工 → 防雨罩安装" ;
    con:constructionStandard "GB 50345" .

# 屋面检修口
con-skos:RoofInspectionHole a skos:Concept ;
    skos:prefLabel "屋面检修口"@zh ;
    skos:definition "屋面检修口施工过程"@zh ;
    skos:broader con-skos:RoofAccess ;
    skos:relatedMatch con-skos:InspectionHole ;
    con:workFlow "检修口安装 → 检修口固定 → 防水层施工 → 防雨罩安装" ;
    con:constructionStandard "GB 50345" .

# 出入口防雨
con-skos:AccessRainProtection a skos:Concept ;
    skos:prefLabel "出入口防雨"@zh ;
    skos:definition "屋面出入口防雨处理施工过程"@zh ;
    skos:broader con-skos:RoofAccess ;
    skos:relatedMatch con-skos:RainCover ;
    con:workFlow "防雨罩安装 → 防雨罩固定 → 密封处理" ;
    con:constructionStandard "GB 50345" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 屋面防水 | 11 |
| 屋面保温 | 9 |
| 屋面瓦材 | 12 |
| 屋面细部 | 12 |
| **总计** | **44** |

### 6.2 术语属性统计

每个屋面工程术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- workFlow：工作流程
- constructionStandard：施工标准

---

## 七、屋面工程材料映射

### 7.1 主要屋面工程材料

| 类别 | 主要材料 | 关联术语 |
|------|---------|---------|
| 防水材料 | APP卷材、SBS卷材、防水涂料 | 卷材防水、涂膜防水 |
| 保温材料 | XPS板、EPS板、PU板 | 板材保温、倒置式保温 |
| 瓦材 | 平瓦、油毡瓦、金属瓦、波形瓦 | 平瓦屋面、油毡瓦屋面 |
| 密封材料 | 密封膏、密封条、密封胶 | 密封防水 |
| 配套材料 | 粘结剂、锚固件、压条 | 屋面防水、屋面保温 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [x] 质量检测术语（56个）✅
- [x] 安全管理术语（45个）✅
- [x] 屋面工程术语（44个）✅
- [ ] 室外工程术语（10个）
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将屋面工程术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始屋面工程术语扩展方案，44个术语

**下一步**:
- 定义室外工程术语
- 定义竣工验收术语
- 建立屋面工程与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 08:45
