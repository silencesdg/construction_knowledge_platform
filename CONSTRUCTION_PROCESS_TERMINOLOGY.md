# 🔧 施工流程术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2
- TERM_MAPPING.md v1.0

---

## 一、施工流程术语概述

### 1.1 施工流程术语分类

施工流程术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **基础施工** | 地基基础相关的施工流程 | 15+ |
| **主体结构** | 混凝土、钢筋、模板等主体施工 | 20+ |
| **装饰装修** | 室内外装饰装修施工 | 15+ |
| **机电安装** | 水、电、暖通、消防等安装 | 15+ |
| **屋面工程** | 屋面防水、保温等施工 | 10+ |
| **室外工程** | 道路、绿化、管网等 | 10+ |
| **质量检测** | 各工序质量检测流程 | 15+ |
| **安全管理** | 安全防护、文明施工等 | 10+ |
| **竣工验收** | 竣工验收、交付等流程 | 10+ |
| **总计** | - | 120+ |

---

## 二、基础施工术语

### 2.1 术语层次结构

```
基础施工
├── 土方工程
│   ├── 场地平整
│   ├── 土方开挖
│   ├── 土方回填
│   └── 基坑支护
├── 桩基工程
│   ├── 预制桩施工
│   ├── 灌注桩施工
│   └── 桩基检测
├── 基础施工
│   ├── 独立基础施工
│   ├── 条形基础施工
│   ├── 筏板基础施工
│   └── 桩承台施工
└── 地下防水
    ├── 卷材防水
    ├── 涂料防水
    └── 防水保护层施工
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 基础施工顶层概念 ===
con-skos:FoundationConstruction a skos:Concept ;
    skos:prefLabel "基础施工"@zh ;
    skos:altLabel "地基工程施工"@zh ;
    skos:definition "建筑物地基及基础结构的施工过程，包括土方工程、桩基工程、基础施工和地下防水等"@zh ;
    skos:broader con-skos:ConstructionProcess .

# === 土方工程 ===
con-skos:Earthwork a skos:Concept ;
    skos:prefLabel "土方工程"@zh ;
    skos:altLabel "土石方工程"@zh ;
    skos:definition "建筑工程中土石方开挖、运输、回填等施工活动的总称"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:narrower con-skos:SiteLeveling, con-skos:EarthworkExcavation,
                  con-skos:EarthworkBackfill, con-skos:ExcavationSupport .

# 场地平整
con-skos:SiteLeveling a skos:Concept ;
    skos:prefLabel "场地平整"@zh ;
    skos:definition "施工前对施工现场进行场地清理、填挖、找平等施工活动"@zh ;
    skos:broader con-skos:Earthwork ;
    skos:relatedMatch con-skos:Surveying ;
    con:workFlow "测量放样 → 场地清理 → 土方平衡 → 平整压实" .

# 土方开挖
con-skos:EarthworkExcavation a skos:Concept ;
    skos:prefLabel "土方开挖"@zh ;
    skos:altLabel "挖土"@zh ;
    skos:definition "根据设计要求，将地基土方挖出并运至指定地点的施工过程"@zh ;
    skos:broader con-skos:Earthwork ;
    skos:relatedMatch con-skos:Foundation ;
    con:workFlow "定位放线 → 分层开挖 → 修整边坡 → 基底验槽" .

# 土方回填
con-skos:EarthworkBackfill a skos:Concept ;
    skos:prefLabel "土方回填"@zh ;
    skos:definition "在基础工程完成后，将挖出的土方或新土填回至基坑的施工过程"@zh ;
    skos:broader con-skos:Earthwork ;
    skos:relatedMatch con-skos:Foundation ;
    con:workFlow "基底清理 → 分层回填 → 分层压实 → 压实度检测" .

# 基坑支护
con-skos:ExcavationSupport a skos:Concept ;
    skos:prefLabel "基坑支护"@zh ;
    skos:altLabel "深基坑支护"@zh ;
    skos:definition "为防止基坑开挖时边坡坍塌、位移等采取的支护措施"@zh ;
    skos:broader con-skos:Earthwork ;
    skos:relatedMatch con-skos:ShearWall, con-skos:SteelStrut ;
    con:workFlow "支护设计 → 支护施工 → 监测预警 → 拆除回收" .

# === 桩基工程 ===
con-skos:PileFoundationConstruction a skos:Concept ;
    skos:prefLabel "桩基工程"@zh ;
    skos:definition "采用桩基础形式进行地基处理的施工过程，包括预制桩和灌注桩等"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:narrower con-skos:PrecastPileConstruction, con-skos:CastInPlacePileConstruction,
                  con-skos:PileTesting .

# 预制桩施工
con-skos:PrecastPileConstruction a skos:Concept ;
    skos:prefLabel "预制桩施工"@zh ;
    skos:definition "工厂预制完成后，运至现场进行沉桩的施工过程"@zh ;
    skos:broader con-skos:PileFoundationConstruction ;
    skos:relatedMatch con-skos:PrecastPile ;
    con:workFlow "预制桩运输 → 桩位放线 → 沉桩施工 → 桩顶处理" .

# 灌注桩施工
con-skos:CastInPlacePileConstruction a skos:Concept ;
    skos:prefLabel "灌注桩施工"@zh ;
    skos:definition "在施工现场钻孔或挖孔后，下放钢筋笼并灌注混凝土成桩的施工过程"@zh ;
    skos:broader con-skos:PileFoundationConstruction ;
    skos:relatedMatch con-skos:Concrete, con-skos:Rebar ;
    con:workFlow "钻孔挖孔 → 清孔 → 下放钢筋笼 → 灌注混凝土 → 桩头处理" .

# 桩基检测
con-skos:PileTesting a skos:Concept ;
    skos:prefLabel "桩基检测"@zh ;
    skos:definition "对桩基的承载力、桩身完整性等进行检测和试验的施工过程"@zh ;
    skos:broader con-skos:PileFoundationConstruction ;
    skos:relatedMatch con-skos:QualityInspection ;
    con:workFlow "静载试验 → 低应变检测 → 高应变检测 → 声波透射法" .

# === 基础施工 ===
con-skos:FoundationStructureConstruction a skos:Concept ;
    skos:prefLabel "基础施工"@zh ;
    skos:definition "建筑物基础结构的施工过程，包括独立基础、条形基础、筏板基础等"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:narrower con-skos:PadFoundationConstruction, con-skos:StripFoundationConstruction,
                  con-skos:RaftFoundationConstruction, con-skos:PileCapConstruction .

# 独立基础施工
con-skos:PadFoundationConstruction a skos:Concept ;
    skos:prefLabel "独立基础施工"@zh ;
    skos:definition "柱下独立基础的施工过程，包括垫层、钢筋、模板、混凝土等"@zh ;
    skos:broader con-skos:FoundationStructureConstruction ;
    skos:relatedMatch con-skos:Column, con-skos:Concrete, con-skos:Rebar ;
    con:workFlow "基础垫层 → 钢筋绑扎 → 模板支设 → 混凝土浇筑 → 养护" .

# 条形基础施工
con-skos:StripFoundationConstruction a skos:Concept ;
    skos:prefLabel "条形基础施工"@zh ;
    skos:definition "墙下条形基础的施工过程，包括垫层、钢筋、模板、混凝土等"@zh ;
    skos:broader con-skos:FoundationStructureConstruction ;
    skos:relatedMatch con-skos:Wall, con-skos:Concrete, con-skos:Rebar ;
    con:workFlow "基础垫层 → 钢筋绑扎 → 模板支设 → 混凝土浇筑 → 养护" .

# 筏板基础施工
con-skos:RaftFoundationConstruction a skos:Concept ;
    skos:prefLabel "筏板基础施工"@zh ;
    skos:definition "满堂红筏板基础的施工过程，包括垫层、钢筋、模板、混凝土等"@zh ;
    skos:broader con-skos:FoundationStructureConstruction ;
    skos:relatedMatch con-skos:Foundation, con-skos:Concrete, con-skos:Rebar ;
    con:workFlow "基础垫层 → 底板钢筋 → 梁钢筋 → 顶板钢筋 → 混凝土浇筑 → 养护" .

# 桩承台施工
con-skos:PileCapConstruction a skos:Concept ;
    skos:prefLabel "桩承台施工"@zh ;
    skos:definition "连接桩顶与上部结构的承台基础施工过程"@zh ;
    skos:broader con-skos:FoundationStructureConstruction ;
    skos:relatedMatch con-skos:PileFoundationConstruction, con-skos:Column, con-skos:Concrete ;
    con:workFlow "桩头处理 → 承台垫层 → 承台钢筋 → 承台模板 → 混凝土浇筑 → 养护" .

# === 地下防水 ===
con-skos:UndergroundWaterproofing a skos:Concept ;
    skos:prefLabel "地下防水"@zh ;
    skos:definition "地下结构（基础、地下室外墙等）的防水施工过程"@zh ;
    skos:broader con-skos:FoundationConstruction ;
    skos:narrower con-skos:MembraneWaterproofing, con-skos:CoatingWaterproofing,
                  con-skos:WaterproofingProtection .

# 卷材防水
con-skos:MembraneWaterproofing a skos:Concept ;
    skos:prefLabel "卷材防水"@zh ;
    skos:definition "采用防水卷材进行铺贴的防水施工过程"@zh ;
    skos:broader con-skos:UndergroundWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingMaterial ;
    con:workFlow "基层处理 → 涂刷基层处理剂 → 铺贴卷材 → 收口处理 → 保护层施工" .

# 涂料防水
con-skos:CoatingWaterproofing a skos:Concept ;
    skos:prefLabel "涂料防水"@zh ;
    skos:definition "采用防水涂料进行涂刷的防水施工过程"@zh ;
    skos:broader con-skos:UndergroundWaterproofing ;
    skos:relatedMatch con-skos:WaterproofingMaterial ;
    con:workFlow "基层处理 → 底漆施工 → 面漆施工（多遍） → 收口处理 → 保护层施工" .

# 防水保护层施工
con-skos:WaterproofingProtection a skos:Concept ;
    skos:prefLabel "防水保护层施工"@zh ;
    skos:definition "为保护防水层而进行的保护层施工过程，通常采用砂浆或细石混凝土"@zh ;
    skos:broader con-skos:UndergroundWaterproofing ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "保护层找平 → 砂浆铺贴或细石混凝土浇筑 → 表面收光" .
```

---

## 三、主体结构施工术语

### 3.1 术语层次结构

```
主体结构
├── 钢筋工程
│   ├── 钢筋加工
│   ├── 钢筋绑扎
│   ├── 钢筋焊接
│   └── 钢筋连接
├── 模板工程
│   ├── 模板设计
│   ├── 模板制作
│   ├── 模板安装
│   └── 模板拆除
├── 混凝土工程
│   ├── 混凝土配合比设计
│   ├── 混凝土搅拌
│   ├── 混凝土运输
│   ├── 混凝土浇筑
│   ├── 混凝土振捣
│   └── 混凝土养护
└── 砌体工程
    ├── 砖砌体施工
    ├── 砌块砌体施工
    └── 砌体配筋
```

### 3.2 术语定义

```turtle
# === 主体结构顶层概念 ===
con-skos:SuperstructureConstruction a skos:Concept ;
    skos:prefLabel "主体结构"@zh ;
    skos:definition "建筑物地上主体结构的施工过程，包括钢筋、模板、混凝土、砌体等"@zh ;
    skos:broader con-skos:ConstructionProcess .

# === 钢筋工程 ===
con-skos:ReinforcementConstruction a skos:Concept ;
    skos:prefLabel "钢筋工程"@zh ;
    skos:definition "结构钢筋的制作、安装、连接等施工过程"@zh ;
    skos:broader con-skos:SuperstructureConstruction ;
    skos:narrower con-skos:RebarProcessing, con-skos:RebarBinding,
                  con-skos:RebarWelding, con-skos:RebarConnection .

# 钢筋加工
con-skos:RebarProcessing a skos:Concept ;
    skos:prefLabel "钢筋加工"@zh ;
    skos:definition "对钢筋进行调直、切断、弯曲等加工处理的过程"@zh ;
    skos:broader con-skos:ReinforcementConstruction ;
    skos:relatedMatch con-skos:Rebar ;
    con:workFlow "钢筋调直 → 钢筋切断 → 钢筋弯曲 → 成品堆放" .

# 钢筋绑扎
con-skos:RebarBinding a skos:Concept ;
    skos:prefLabel "钢筋绑扎"@zh ;
    skos:definition "采用绑扎丝将钢筋连接固定的施工过程"@zh ;
    skos:broader con-skos:ReinforcementConstruction ;
    skos:relatedMatch con-skos:Rebar ;
    con:workFlow "放样划线 → 钢筋摆放 → 钢筋绑扎 → 垫块设置 → 隐蔽验收" .

# 钢筋焊接
con-skos:RebarWelding a skos:Concept ;
    skos:prefLabel "钢筋焊接"@zh ;
    skos:definition "采用焊接方式将钢筋连接的施工过程"@zh ;
    skos:broader con-skos:ReinforcementConstruction ;
    skos:relatedMatch con-skos:Rebar ;
    con:workFlow "焊前准备 → 焊接施工 → 焊缝检查 → 焊后处理" .

# 钢筋连接
con-skos:RebarConnection a skos:Concept ;
    skos:prefLabel "钢筋连接"@zh ;
    skos:definition "采用机械连接或焊接等方式将钢筋连接的施工过程"@zh ;
    skos:broader con-skos:ReinforcementConstruction ;
    skos:relatedMatch con-skos:Rebar ;
    con:workFlow "套筒连接 → 拧紧力矩检查 → 外观检查" .

# === 模板工程 ===
con-skos:FormworkConstruction a skos:Concept ;
    skos:prefLabel "模板工程"@zh ;
    skos:definition "混凝土浇筑所用的模板设计、制作、安装、拆除等施工过程"@zh ;
    skos:broader con-skos:SuperstructureConstruction ;
    skos:narrower con-skos:FormworkDesign, con-skos:FormworkFabrication,
                  con-skos:FormworkInstallation, con-skos:FormworkRemoval .

# 模板设计
con-skos:FormworkDesign a skos:Concept ;
    skos:prefLabel "模板设计"@zh ;
    skos:definition "根据结构图纸进行模板方案设计和计算的过程"@zh ;
    skos:broader con-skos:FormworkConstruction ;
    skos:relatedMatch con-skos:StructuralDrawing ;
    con:workFlow "模板方案设计 → 模板计算 → 模板配板设计 → 审批确认" .

# 模板制作
con-skos:FormworkFabrication a skos:Concept ;
    skos:prefLabel "模板制作"@zh ;
    skos:definition "根据模板配板图进行模板加工制作的过程"@zh ;
    skos:broader con-skos:FormworkConstruction ;
    skos:relatedMatch con-skos:Timber, con-skos:Steel ;
    con:workFlow "模板配料 → 模板加工 → 模板编号 → 模板堆放" .

# 模板安装
con-skos:FormworkInstallation a skos:Concept ;
    skos:prefLabel "模板安装"@zh ;
    skos:definition "将模板安装就位并进行加固支撑的过程"@zh ;
    skos:broader con-skos:FormworkConstruction ;
    skos:relatedMatch con-skos:FormworkSupport ;
    con:workFlow "定位放线 → 模板组装 → 模板加固 → 垂直度检查 → 验收" .

# 模板拆除
con-skos:FormworkRemoval a skos:Concept ;
    skos:prefLabel "模板拆除"@zh ;
    skos:definition "混凝土达到设计强度后，将模板拆除的过程"@zh ;
    skos:broader con-skos:FormworkConstruction ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "强度检测 → 拆除顺序安排 → 模板拆除 → 模板清理" .

# === 混凝土工程 ===
con-skos:ConcreteConstruction a skos:Concept ;
    skos:prefLabel "混凝土工程"@zh ;
    skos:definition "混凝土的配合比设计、搅拌、运输、浇筑、振捣、养护等施工过程"@zh ;
    skos:broader con-skos:SuperstructureConstruction ;
    skos:narrower con-skos:ConcreteMixDesign, con-skos:ConcreteMixing,
                  con-skos:ConcreteTransport, con-skos:ConcretePouring,
                  con-skos:ConcreteVibrating, con-skos:ConcreteCuring .

# 混凝土配合比设计
con-skos:ConcreteMixDesign a skos:Concept ;
    skos:prefLabel "混凝土配合比设计"@zh ;
    skos:definition "根据设计要求和材料特性，确定混凝土各组成材料配合比的过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete, con-skos:JGJ55 ;
    con:workFlow "设计参数确定 → 配合比计算 → 试配调整 → 确定配合比" .

# 混凝土搅拌
con-skos:ConcreteMixing a skos:Concept ;
    skos:prefLabel "混凝土搅拌"@zh ;
    skos:definition "将水泥、骨料、水、外加剂等按配合比混合搅拌成混凝土的过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete, con-skos:Cement, con-skos:Sand, con-skos:Stone ;
    con:workFlow "材料称量 → 投料顺序 → 搅拌时间 → 出料检验" .

# 混凝土运输
con-skos:ConcreteTransport a skos:Concept ;
    skos:prefLabel "混凝土运输"@zh ;
    skos:definition "将搅拌好的混凝土从搅拌站运至施工现场的过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete, con-skos:ConcreteTruck ;
    con:workFlow "装料 → 运输 → 卸料 → 运输时间控制" .

# 混凝土浇筑
con-skos:ConcretePouring a skos:Concept ;
    skos:prefLabel "混凝土浇筑"@zh ;
    skos:definition "将混凝土浇筑入模板内的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "浇筑前检查 → 混凝土浇筑 → 表面找平 → 浇筑记录" .

# 混凝土振捣
con-skos:ConcreteVibrating a skos:Concept ;
    skos:prefLabel "混凝土振捣"@zh ;
    skos:definition "对浇筑的混凝土进行振捣以密实的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete, con-skos:Vibrator ;
    con:workFlow "振捣器选择 → 振捣顺序 → 振捣时间 → 表面收浆" .

# 混凝土养护
con-skos:ConcreteCuring a skos:Concept ;
    skos:prefLabel "混凝土养护"@zh ;
    skos:definition "对浇筑后的混凝土进行湿润养护以保证混凝土强度的施工过程"@zh ;
    skos:broader con-skos:ConcreteConstruction ;
    skos:relatedMatch con-skos:Concrete ;
    con:workFlow "养护方式选择 → 覆盖洒水 → 养护时间 → 强度检测" .

# === 砌体工程 ===
con-skos:MasonryConstruction a skos:Concept ;
    skos:prefLabel "砌体工程"@zh ;
    skos:definition "砖、砌块等砌体材料的砌筑施工过程"@zh ;
    skos:broader con-skos:SuperstructureConstruction ;
    skos:narrower con-skos:BrickMasonry, con-skos:BlockMasonry, con-skos:MasonryReinforcement .

# 砖砌体施工
con-skos:BrickMasonry a skos:Concept ;
    skos:prefLabel "砖砌体施工"@zh ;
    skos:definition "采用砖块进行砌筑的施工过程"@zh ;
    skos:broader con-skos:MasonryConstruction ;
    skos:relatedMatch con-skos:Brick, con-skos:Mortar ;
    con:workFlow "砂浆搅拌 → 砖浇水 → 砌筑 → 勾缝 → 清理" .

# 砌块砌体施工
con-skos:BlockMasonry a skos:Concept ;
    skos:prefLabel "砌块砌体施工"@zh ;
    skos:definition "采用砌块进行砌筑的施工过程"@zh ;
    skos:broader con-skos:MasonryConstruction ;
    skos:relatedMatch con-skos:ConcreteBlock, con-skos:Mortar ;
    con:workFlow "砂浆搅拌 → 砌块处理 → 砌筑 → 勾缝 → 清理" .

# 砌体配筋
con-skos:MasonryReinforcement a skos:Concept ;
    skos:prefLabel "砌体配筋"@zh ;
    skos:definition "在砌体中配置钢筋以增强整体性的施工过程"@zh ;
    skos:broader con-skos:MasonryConstruction ;
    skos:relatedMatch con-skos:Rebar ;
    con:workFlow "钢筋加工 → 砌体砌筑 → 钢筋设置 → 接头处理" .
```

---

## 四、装饰装修施工术语

### 4.1 术语层次结构

```
装饰装修
├── 室内装饰
│   ├── 抹灰工程
│   ├── 地面工程
│   ├── 吊顶工程
│   └── 墙面饰面
├── 门窗工程
│   ├── 门窗安装
│   ├── 门窗五金
│   └── 门窗玻璃
└── 室外装饰
    ├── 外墙饰面
    ├── 外墙保温
    └── 幕墙工程
```

---

## 五、术语统计

### 5.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 基础施工 | 15 |
| 主体结构 | 20 |
| 装饰装修 | 待定义 |
| 机电安装 | 待定义 |
| 屋面工程 | 待定义 |
| 室外工程 | 待定义 |
| 质量检测 | 待定义 |
| 安全管理 | 待定义 |
| 竣工验收 | 待定义 |
| **总计** | **35+** |

### 5.2 术语属性统计

每个施工流程术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- workFlow：工作流程（RDF属性）

---

## 六、施工流程工作流程

### 6.1 工作流程表示

施工流程术语使用`con:workFlow`属性表示工作流程，采用`→`分隔各工序。

示例：
```
con:workFlow "测量放样 → 钢筋绑扎 → 模板支设 → 混凝土浇筑 → 养护" .
```

### 6.2 工作流程查询

可以通过SPARQL查询某个施工流程的工作流程：

```sparql
PREFIX con-skos: <http://construction.org/skos/>

SELECT ?concept ?prefLabel ?workFlow
WHERE {
  ?concept con:workFlow ?workFlow .
  ?concept skos:prefLabel ?prefLabel .
}
```

---

## 七、下一步计划

### 7.1 待完成术语类别

- [ ] 装饰装修术语（15个）
- [ ] 机电安装术语（15个）
- [ ] 屋面工程术语（10个）
- [ ] 室外工程术语（10个）
- [ ] 质量检测术语（15个）
- [ ] 安全管理术语（10个）
- [ ] 竣工验收术语（10个）

### 7.2 术语映射

将施工流程术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始施工流程术语扩展方案，35+个术语

**下一步**:
- 定义装饰装修术语
- 定义机电安装术语
- 建立施工流程与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 01:30
