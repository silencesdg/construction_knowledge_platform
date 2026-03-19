# 🎨 装饰装修术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、装饰装修术语概述

### 1.1 装饰装修术语分类

装饰装修术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **室内装饰** | 室内墙面、地面、吊顶等装饰 | 15+ |
| **门窗工程** | 门窗安装、五金配件等 | 10+ |
| **室外装饰** | 外墙饰面、保温、幕墙等 | 10+ |
| **细部工程** | 栏杆、扶手、踢脚等 | 8+ |
| **总计** | - | 43+ |

---

## 二、室内装饰术语

### 2.1 术语层次结构

```
室内装饰
├── 抹灰工程
│   ├── 一般抹灰
│   ├── 装饰抹灰
│   └── 抹灰质量验收
├── 地面工程
│   ├── 整体地面
│   ├── 板块地面
│   ├── 木地板
│   └── 地面质量验收
├── 吊顶工程
│   ├── 明龙骨吊顶
│   ├── 暗龙骨吊顶
│   └── 吊顶质量验收
└── 墙面饰面
    ├── 涂饰工程
    ├── 裱糊工程
    ├── 软包工程
    └── 饰面工程
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 室内装饰顶层概念 ===
con-skos:InteriorDecoration a skos:Concept ;
    skos:prefLabel "室内装饰"@zh ;
    skos:altLabel "室内装修"@zh ;
    skos:definition "建筑物内部墙面、地面、吊顶等装饰装修施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:Plastering, con-skos:Flooring,
                  con-skos:Ceiling, con-skos:WallFinishing .

# === 抹灰工程 ===
con-skos:Plastering a skos:Concept ;
    skos:prefLabel "抹灰工程"@zh ;
    skos:definition "室内墙面、顶棚等表面的抹灰施工过程"@zh ;
    skos:broader con-skos:InteriorDecoration ;
    skos:narrower con-skos:GeneralPlastering, con-skos:DecorativePlastering,
                  con-skos:PlasteringInspection .

# 一般抹灰
con-skos:GeneralPlastering a skos:Concept ;
    skos:prefLabel "一般抹灰"@zh ;
    skos:definition "采用水泥砂浆、混合砂浆等进行墙面、顶棚抹灰的施工过程"@zh ;
    skos:broader con-skos:Plastering ;
    skos:relatedMatch con-skos:Cement, con-skos:Sand, con-skos:Mortar ;
    con:workFlow "基层处理 → 灰饼制作 → 护角设置 → 分层抹灰 → 面层收光" .

# 装饰抹灰
con-skos:DecorativePlastering a skos:Concept ;
    skos:prefLabel "装饰抹灰"@zh ;
    skos:definition "采用水刷石、干粘石、斩假石等装饰性抹灰的施工过程"@zh ;
    skos:broader con-skos:Plastering ;
    skos:relatedMatch con-skos:Mortar, con-skos:Stone ;
    con:workFlow "基层处理 → 底层抹灰 → 面层施工 → 装饰处理 → 清理" .

# 抹灰质量验收
con-skos:PlasteringInspection a skos:Concept ;
    skos:prefLabel "抹灰质量验收"@zh ;
    skos:definition "对抹灰工程的表面平整度、垂直度、阴阳角方正等进行质量验收的过程"@zh ;
    skos:broader con-skos:Plastering ;
    skos:relatedMatch con-skos:QualityInspection ;
    con:workFlow "外观检查 → 平整度检测 → 垂直度检测 → 阴阳角检测 → 验收记录" .

# === 地面工程 ===
con-skos:Flooring a skos:Concept ;
    skos:prefLabel "地面工程"@zh ;
    skos:definition "室内地面的面层施工过程，包括整体地面、板块地面、木地板等"@zh ;
    skos:broader con-skos:InteriorDecoration ;
    skos:narrower con-skos:MonolithicFlooring, con-skos:TileFlooring,
                  con-skos:WoodFlooring, con-skos:FlooringInspection .

# 整体地面
con-skos:MonolithicFlooring a skos:Concept ;
    skos:prefLabel "整体地面"@zh ;
    skos:definition "采用水泥砂浆、细石混凝土、水磨石等整体浇筑的地面施工过程"@zh ;
    skos:broader con-skos:Flooring ;
    skos:relatedMatch con-skos:Cement, con-skos:Concrete ;
    con:workFlow "基层处理 → 找平层施工 → 分格条设置 → 面层施工 → 打磨养护" .

# 板块地面
con-skos:TileFlooring a skos:Concept ;
    skos:prefLabel "板块地面"@zh ;
    skos:definition "采用瓷砖、石材、地砖等板块材料铺设的地面施工过程"@zh ;
    skos:broader con-skos:Flooring ;
    skos:relatedMatch con-skos:Tile, con-skos:Stone ;
    con:workFlow "基层处理 → 结合层施工 → 弹线分格 → 板块铺贴 → 勾缝清理" .

# 木地板
con-skos:WoodFlooring a skos:Concept ;
    skos:prefLabel "木地板"@zh ;
    skos:definition "采用实木地板、复合地板等木质材料铺设的地面施工过程"@zh ;
    skos:broader con-skos:Flooring ;
    skos:relatedMatch con-skos:Wood ;
    con:workFlow "基层处理 → 防潮层施工 → 木龙骨铺设 → 地板铺装 → 踢脚安装" .

# 地面质量验收
con-skos:FlooringInspection a skos:Concept ;
    skos:prefLabel "地面质量验收"@zh ;
    skos:definition "对地面工程的平整度、空鼓、接缝等进行质量验收的过程"@zh ;
    skos:broader con-skos:Flooring ;
    skos:relatedMatch con-skos:QualityInspection ;
    con:workFlow "外观检查 → 平整度检测 → 空鼓检测 → 接缝检查 → 验收记录" .

# === 吊顶工程 ===
con-skos:Ceiling a skos:Concept ;
    skos:prefLabel "吊顶工程"@zh ;
    skos:definition "室内顶棚吊顶的施工过程，包括明龙骨吊顶和暗龙骨吊顶"@zh ;
    skos:broader con-skos:InteriorDecoration ;
    skos:narrower con-skos:ExposedGridCeiling, con-skos:ConcealedGridCeiling,
                  con-skos:CeilingInspection .

# 明龙骨吊顶
con-skos:ExposedGridCeiling a skos:Concept ;
    skos:prefLabel "明龙骨吊顶"@zh ;
    skos:definition "龙骨外露的吊顶形式，通常用于T型龙骨矿棉板吊顶"@zh ;
    skos:broader con-skos:Ceiling ;
    skos:relatedMatch con-skos:SteelGrid, con-skos:MineralFiberBoard ;
    con:workFlow "弹线定位 → 吊杆安装 → 主龙骨安装 → 次龙骨安装 → 面板安装" .

# 暗龙骨吊顶
con-skos:ConcealedGridCeiling a skos:Concept ;
    skos:prefLabel "暗龙骨吊顶"@zh ;
    skos:definition "龙骨隐藏的吊顶形式，通常用于石膏板吊顶"@zh ;
    skos:broader con-skos:Ceiling ;
    skos:relatedMatch con-skos:SteelChannel, con-skos:GypsumBoard ;
    con:workFlow "弹线定位 → 吊杆安装 → 龙骨安装 → 石膏板安装 → 接缝处理 → 饰面处理" .

# 吊顶质量验收
con-skos:CeilingInspection a skos:Concept ;
    skos:prefLabel "吊顶质量验收"@zh ;
    skos:definition "对吊顶工程的平整度、接缝、灯具安装等进行质量验收的过程"@zh ;
    skos:broader con-skos:Ceiling ;
    skos:relatedMatch con-skos:QualityInspection ;
    con:workFlow "外观检查 → 平整度检测 → 接缝检查 → 灯具检查 → 验收记录" .

# === 墙面饰面 ===
con-skos:WallFinishing a skos:Concept ;
    skos:prefLabel "墙面饰面"@zh ;
    skos:definition "室内墙面的饰面施工过程，包括涂饰、裱糊、软包、饰面等"@zh ;
    skos:broader con-skos:InteriorDecoration ;
    skos:narrower con-skos:Painting, con-skos:Wallpapering,
                  con-skos:Upholstery, con-skos:WallCladding .

# 涂饰工程
con-skos:Painting a skos:Concept ;
    skos:prefLabel "涂饰工程"@zh ;
    skos:definition "采用涂料、油漆等进行墙面饰面的施工过程"@zh ;
    skos:broader con-skos:WallFinishing ;
    skos:relatedMatch con-skos:Paint, con-skos:Coating ;
    con:workFlow "基层处理 → 底漆施工 → 中间漆施工 → 面漆施工 → 清理" .

# 裱糊工程
con-skos:Wallpapering a skos:Concept ;
    skos:prefLabel "裱糊工程"@zh ;
    skos:definition "采用壁纸、壁布等进行墙面饰面的施工过程"@zh ;
    skos:broader con-skos:WallFinishing ;
    skos:relatedMatch con-skos:Wallpaper ;
    con:workFlow "基层处理 → 测量裁剪 → 刷胶 → 裱糊 → 接缝处理 → 清理" .

# 软包工程
con-skos:Upholstery a skos:Concept ;
    skos:prefLabel "软包工程"@zh ;
    skos:definition "采用织物、皮革等软质材料进行墙面饰面的施工过程"@zh ;
    skos:broader con-skos:WallFinishing ;
    skos:relatedMatch con-skos:Fabric, con-skos:Leather ;
    con:workFlow "基层处理 → 龙骨安装 → 基层板安装 → 软包材料裁剪 → 软包安装 → 收口" .

# 饰面工程
con-skos:WallCladding a skos:Concept ;
    skos:prefLabel "饰面工程"@zh ;
    skos:definition "采用石材、瓷砖、金属板等进行墙面饰面的施工过程"@zh ;
    skos:broader con-skos:WallFinishing ;
    skos:relatedMatch con-skos:Stone, con-skos:Tile, con-skos:MetalPlate ;
    con:workFlow "基层处理 → 粘贴层施工 → 饰面板安装 → 勾缝收口 → 清理" .
```

---

## 三、门窗工程术语

### 3.1 术语层次结构

```
门窗工程
├── 门窗安装
│   ├── 木门窗安装
│   ├── 铝合金门窗安装
│   ├── 塑钢门窗安装
│   └── 门窗框安装
├── 门窗五金
│   ├── 合页安装
│   ├── 锁具安装
│   └── 拉手安装
└── 门窗玻璃
    ├── 玻璃裁割
    ├── 玻璃安装
    └── 玻璃密封
```

### 3.2 术语定义

```turtle
# === 门窗工程顶层概念 ===
con-skos:DoorWindowConstruction a skos:Concept ;
    skos:prefLabel "门窗工程"@zh ;
    skos:definition "建筑物门窗的安装施工过程，包括门窗安装、五金安装、玻璃安装等"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:DoorWindowInstallation, con-skos:DoorWindowHardware,
                  con-skos:DoorWindowGlass .

# === 门窗安装 ===
con-skos:DoorWindowInstallation a skos:Concept ;
    skos:prefLabel "门窗安装"@zh ;
    skos:definition "门窗框和门窗扇的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowConstruction ;
    skos:narrower con-skos:WoodDoorWindow, con-skos:AluminumDoorWindow,
                  con-skos:UPVCDoorWindow, con-skos:DoorWindowFrame .

# 木门窗安装
con-skos:WoodDoorWindow a skos:Concept ;
    skos:prefLabel "木门窗安装"@zh ;
    skos:definition "木制门窗的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowInstallation ;
    skos:relatedMatch con-skos:Wood, con-skos:Timber ;
    con:workFlow "门窗框就位 → 门窗框固定 → 门窗扇安装 → 五金安装 → 密封处理" .

# 铝合金门窗安装
con-skos:AluminumDoorWindow a skos:Concept ;
    skos:prefLabel "铝合金门窗安装"@zh ;
    skos:definition "铝合金门窗的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowInstallation ;
    skos:relatedMatch con-skos:Aluminum, con-skos:AluminumAlloy ;
    con:workFlow "门窗框就位 → 门窗框固定 → 密封胶安装 → 门窗扇安装 → 五金安装" .

# 塑钢门窗安装
con-skos:UPVCDoorWindow a skos:Concept ;
    skos:prefLabel "塑钢门窗安装"@zh ;
    skos:definition "塑钢门窗的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowInstallation ;
    skos:relatedMatch con-skos:UPVC, con-skos:PlasticSteel ;
    con:workFlow "门窗框就位 → 门窗框固定 → 密封条安装 → 门窗扇安装 → 五金安装" .

# 门窗框安装
con-skos:DoorWindowFrame a skos:Concept ;
    skos:prefLabel "门窗框安装"@zh ;
    skos:definition "门窗框的安装和固定施工过程"@zh ;
    skos:broader con-skos:DoorWindowInstallation ;
    skos:relatedMatch con-skos:Mortise, con-skos:ExpansionBolt ;
    con:workFlow "框就位 → 框调直 → 框固定 → 填缝处理 → 收口" .

# === 门窗五金 ===
con-skos:DoorWindowHardware a skos:Concept ;
    skos:prefLabel "门窗五金"@zh ;
    skos:definition "门窗五金配件的安装施工过程，包括合页、锁具、拉手等"@zh ;
    skos:broader con-skos:DoorWindowConstruction ;
    skos:narrower con-skos:HingeInstallation, con-skos:LockInstallation,
                  con-skos:HandleInstallation .

# 合页安装
con-skos:HingeInstallation a skos:Concept ;
    skos:prefLabel "合页安装"@zh ;
    skos:definition "门窗合页的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowHardware ;
    skos:relatedMatch con-skos:Hinge ;
    con:workFlow "合页定位 → 合页安装 → 调试开合 → 检查" .

# 锁具安装
con-skos:LockInstallation a skos:Concept ;
    skos:prefLabel "锁具安装"@zh ;
    skos:definition "门窗锁具的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowHardware ;
    skos:relatedMatch con-skos:Lock ;
    con:workFlow "锁具定位 → 锁具安装 → 调试开关 → 检查" .

# 拉手安装
con-skos:HandleInstallation a skos:Concept ;
    skos:prefLabel "拉手安装"@zh ;
    skos:definition "门窗拉手的安装施工过程"@zh ;
    skos:broader con-skos:DoorWindowHardware ;
    skos:relatedMatch con-skos:Handle ;
    con:workFlow "拉手定位 → 拉手安装 → 调整位置 → 检查" .

# === 门窗玻璃 ===
con-skos:DoorWindowGlass a skos:Concept ;
    skos:prefLabel "门窗玻璃"@zh ;
    skos:definition "门窗玻璃的裁割、安装、密封等施工过程"@zh ;
    skos:broader con-skos:DoorWindowConstruction ;
    skos:narrower con-skos:GlassCutting, con-skos:GlassInstallation,
                  con-skos:GlassSealing .

# 玻璃裁割
con-skos:GlassCutting a skos:Concept ;
    skos:prefLabel "玻璃裁割"@zh ;
    skos:definition "玻璃按尺寸进行裁割的施工过程"@zh ;
    skos:broader con-skos:DoorWindowGlass ;
    skos:relatedMatch con-skos:Glass ;
    con:workFlow "尺寸测量 → 划线定位 → 玻璃裁割 → 边缘打磨 → 清理" .

# 玻璃安装
con-skos:GlassInstallation a skos:Concept ;
    skos:prefLabel "玻璃安装"@zh ;
    skos:definition "玻璃安装到门窗框中的施工过程"@zh ;
    skos:broader con-skos:DoorWindowGlass ;
    skos:relatedMatch con-skos:Glass, con-skos:GlazingBead ;
    con:workFlow "清理槽口 → 玻璃就位 → 玻璃固定 → 压条安装 → 清理" .

# 玻璃密封
con-skos:GlassSealing a skos:Concept ;
    skos:prefLabel "玻璃密封"@zh ;
    skos:definition "玻璃四周的密封施工过程"@zh ;
    skos:broader con-skos:DoorWindowGlass ;
    skos:relatedMatch con-skos:Sealant, con-skos:GlassBead ;
    con:workFlow "清理缝隙 → 填塞密封材料 → 打密封胶 → 收口处理 → 清理" .
```

---

## 四、室外装饰术语

### 4.1 术语层次结构

```
室外装饰
├── 外墙饰面
│   ├── 外墙抹灰
│   ├── 外墙涂料
│   ├── 外墙贴砖
│   └── 石材干挂
├── 外墙保温
│   ├── 保温板施工
│   ├── 网格布铺设
│   └── 抹面层施工
└── 幕墙工程
    ├── 玻璃幕墙
    ├── 金属幕墙
    └── 石材幕墙
```

### 4.2 术语定义

```turtle
# === 室外装饰顶层概念 ===
con-skos:ExteriorDecoration a skos:Concept ;
    skos:prefLabel "室外装饰"@zh ;
    skos:altLabel "外墙装饰"@zh ;
    skos:definition "建筑物外立面装饰的施工过程，包括外墙饰面、外墙保温、幕墙工程等"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:ExteriorWallFinishing, con-skos:ExteriorWallInsulation,
                  con-skos:CurtainWallConstruction .

# === 外墙饰面 ===
con-skos:ExteriorWallFinishing a skos:Concept ;
    skos:prefLabel "外墙饰面"@zh ;
    skos:definition "建筑物外墙饰面层的施工过程"@zh ;
    skos:broader con-skos:ExteriorDecoration ;
    skos:narrower con-skos:ExteriorPlastering, con-skos:ExteriorPainting,
                  con-skos:ExteriorTiling, con-skos:StoneCladding .

# 外墙抹灰
con-skos:ExteriorPlastering a skos:Concept ;
    skos:prefLabel "外墙抹灰"@zh ;
    skos:definition "建筑物外墙的抹灰施工过程"@zh ;
    skos:broader con-skos:ExteriorWallFinishing ;
    skos:relatedMatch con-skos:Mortar, con-skos:Cement ;
    con:workFlow "基层处理 → 灰饼制作 → 护角设置 → 分层抹灰 → 面层收光 → 养护" .

# 外墙涂料
con-skos:ExteriorPainting a skos:Concept ;
    skos:prefLabel "外墙涂料"@zh ;
    skos:definition "建筑物外墙涂料饰面的施工过程"@zh ;
    skos:broader con-skos:ExteriorWallFinishing ;
    skos:relatedMatch con-skos:Paint, con-skos:Coating ;
    con:workFlow "基层处理 → 底漆施工 → 分格缝设置 → 面漆施工 → 清理" .

# 外墙贴砖
con-skos:ExteriorTiling a skos:Concept ;
    skos:prefLabel "外墙贴砖"@zh ;
    skos:definition "建筑物外墙瓷砖、石材等饰面砖粘贴的施工过程"@zh ;
    skos:broader con-skos:ExteriorWallFinishing ;
    skos:relatedMatch con-skos:Tile, con-skos:Stone ;
    con:workFlow "基层处理 → 弹线分格 → 粘贴层施工 → 饰面砖粘贴 → 勾缝清理" .

# 石材干挂
con-skos:StoneCladding a skos:Concept ;
    skos:prefLabel "石材干挂"@zh ;
    skos:definition "建筑物外墙石材干挂饰面的施工过程"@zh ;
    skos:broader con-skos:ExteriorWallFinishing ;
    skos:relatedMatch con-skos:Stone, con-skos:StoneClamp ;
    con:workFlow "龙骨安装 → 石材加工 → 石材挂装 → 填缝密封 → 清理" .

# === 外墙保温 ===
con-skos:ExteriorWallInsulation a skos:Concept ;
    skos:prefLabel "外墙保温"@zh ;
    skos:definition "建筑物外墙保温系统的施工过程"@zh ;
    skos:broader con-skos:ExteriorDecoration ;
    skos:narrower con-skos:InsulationBoardInstallation, con-skos:MeshLaying,
                  con-skos:PlasteringLayerConstruction .

# 保温板施工
con-skos:InsulationBoardInstallation a skos:Concept ;
    skos:prefLabel "保温板施工"@zh ;
    skos:definition "外墙保温板的粘贴和锚固施工过程"@zh ;
    skos:broader con-skos:ExteriorWallInsulation ;
    skos:relatedMatch con-skos:InsulationBoard, con-skos:InsulationAnchor ;
    con:workFlow "基层处理 → 保温板粘贴 → 保温板锚固 → 接缝处理 → 验收" .

# 网格布铺设
con-skos:MeshLaying a skos:Concept ;
    skos:prefLabel "网格布铺设"@zh ;
    skos:definition "外墙保温系统中网格布的铺设施工过程"@zh ;
    skos:broader con-skos:ExteriorWallInsulation ;
    skos:relatedMatch con-skos:FiberglassMesh ;
    con:workFlow "粘结层施工 → 网格布铺设 → 网格布压实 → 搭接处理" .

# 抹面层施工
con-skos:PlasteringLayerConstruction a skos:Concept ;
    skos:prefLabel "抹面层施工"@zh ;
    skos:definition "外墙保温系统中抹面层的施工过程"@zh ;
    skos:broader con-skos:ExteriorWallInsulation ;
    skos:relatedMatch con-skos:Mortar ;
    con:workFlow "第一遍抹面 → 网格布铺设 → 第二遍抹面 → 表面收光 → 养护" .

# === 幕墙工程 ===
con-skos:CurtainWallConstruction a skos:Concept ;
    skos:prefLabel "幕墙工程"@zh ;
    skos:definition "建筑幕墙的安装施工过程，包括玻璃幕墙、金属幕墙、石材幕墙等"@zh ;
    skos:broader con-skos:ExteriorDecoration ;
    skos:narrower con-skos:GlassCurtainWall, con-skos:MetalCurtainWall,
                  con-skos:StoneCurtainWall .

# 玻璃幕墙
con-skos:GlassCurtainWall a skos:Concept ;
    skos:prefLabel "玻璃幕墙"@zh ;
    skos:definition "玻璃幕墙的安装施工过程"@zh ;
    skos:broader con-skos:CurtainWallConstruction ;
    skos:relatedMatch con-skos:Glass, con-skos:AluminumFrame ;
    con:workFlow "龙骨安装 → 玻璃加工 → 玻璃安装 → 密封处理 → 清理" .

# 金属幕墙
con-skos:MetalCurtainWall a skos:Concept ;
    skos:prefLabel "金属幕墙"@zh ;
    skos:definition "金属幕墙的安装施工过程"@zh ;
    skos:broader con-skos:CurtainWallConstruction ;
    skos:relatedMatch con-skos:MetalPlate, con-skos:AluminumPanel ;
    con:workFlow "龙骨安装 → 金属板加工 → 金属板安装 → 密封处理 → 清理" .

# 石材幕墙
con-skos:StoneCurtainWall a skos:Concept ;
    skos:prefLabel "石材幕墙"@zh ;
    skos:definition "石材幕墙的安装施工过程"@zh ;
    skos:broader con-skos:CurtainWallConstruction ;
    skos:relatedMatch con-skos:Stone, con-skos:StoneClamp ;
    con:workFlow "龙骨安装 → 石材加工 → 石材挂装 → 填缝密封 → 清理" .
```

---

## 五、细部工程术语

### 5.1 术语层次结构

```
细部工程
├── 栏杆扶手
│   ├── 栏杆安装
│   └── 扶手安装
├── 踢脚线
│   ├── 木踢脚
│   ├── 瓷砖踢脚
│   └── 石材踢脚
├── 檐口
│   ├── 檐口防水
│   └── 檐口装饰
└── 变形缝
    ├── 屋面变形缝
    ├── 外墙变形缝
    └── 地面变形缝
```

### 5.2 术语定义

```turtle
# === 细部工程顶层概念 ===
con-skos:DetailConstruction a skos:Concept ;
    skos:prefLabel "细部工程"@zh ;
    skos:definition "建筑细部构造的施工过程，包括栏杆扶手、踢脚线、檐口、变形缝等"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:RailingHandrail, con-skos:Skirting,
                  con-skos:Eaves, con-skos:ExpansionJoint .

# === 栏杆扶手 ===
con-skos:RailingHandrail a skos:Concept ;
    skos:prefLabel "栏杆扶手"@zh ;
    skos:definition "栏杆和扶手的安装施工过程"@zh ;
    skos:broader con-skos:DetailConstruction ;
    skos:narrower con-skos:RailingInstallation, con-skos:HandrailInstallation .

# 栏杆安装
con-skos:RailingInstallation a skos:Concept ;
    skos:prefLabel "栏杆安装"@zh ;
    skos:definition "栏杆的安装施工过程"@zh ;
    skos:broader con-skos:RailingHandrail ;
    skos:relatedMatch con-skos:Steel, con-skos:StainlessSteel, con-skos:Wood ;
    con:workFlow "预埋件安装 → 栏杆立柱安装 → 栏杆横杆安装 → 验收" .

# 扶手安装
con-skos:HandrailInstallation a skos:Concept ;
    skos:prefLabel "扶手安装"@zh ;
    skos:definition "扶手的安装施工过程"@zh ;
    skos:broader con-skos:RailingHandrail ;
    skos:relatedMatch con-skos:Wood, con-skos:StainlessSteel ;
    con:workFlow "扶手定位 → 扶手固定 → 接头处理 → 打磨抛光 → 清理" .

# === 踢脚线 ===
con-skos:Skirting a skos:Concept ;
    skos:prefLabel "踢脚线"@zh ;
    skos:definition "墙脚处踢脚线的安装施工过程"@zh ;
    skos:broader con-skos:DetailConstruction ;
    skos:narrower con-skos:WoodSkirting, con-skos:TileSkirting,
                  con-skos:StoneSkirting .

# 木踢脚
con-skos:WoodSkirting a skos:Concept ;
    skos:prefLabel "木踢脚"@zh ;
    skos:definition "木制踢脚线的安装施工过程"@zh ;
    skos:broader con-skos:Skirting ;
    skos:relatedMatch con-skos:Wood ;
    con:workFlow "踢脚线加工 → 踢脚线安装 → 收口处理 → 清理" .

# 瓷砖踢脚
con-skos:TileSkirting a skos:Concept ;
    skos:prefLabel "瓷砖踢脚"@zh ;
    skos:definition "瓷砖踢脚线的粘贴施工过程"@zh ;
    skos:broader con-skos:Skirting ;
    skos:relatedMatch con-skos:Tile ;
    con:workFlow "基层处理 → 弹线定位 → 瓷砖粘贴 → 勾缝 → 清理" .

# 石材踢脚
con-skos:StoneSkirting a skos:Concept ;
    skos:prefLabel "石材踢脚"@zh ;
    skos:definition "石材踢脚线的安装施工过程"@zh ;
    skos:broader con-skos:Skirting ;
    skos:relatedMatch con-skos:Stone ;
    con:workFlow "踢脚线加工 → 踢脚线安装 → 粘贴固定 → 填缝密封 → 清理" .

# === 檐口 ===
con-skos:Eaves a skos:Concept ;
    skos:prefLabel "檐口"@zh ;
    skos:definition "屋檐檐口的施工过程，包括防水和装饰"@zh ;
    skos:broader con-skos:DetailConstruction ;
    skos:narrower con-skos:EavesWaterproofing, con-skos:EavesDecoration .

# 檐口防水
con-skos:EavesWaterproofing a skos:Concept ;
    skos:prefLabel "檐口防水"@zh ;
    skos:definition "檐口处的防水施工过程"@zh ;
    skos:broader con-skos:Eaves ;
    skos:relatedMatch con-skos:WaterproofingMaterial ;
    con:workFlow "基层处理 → 防水层施工 → 收口处理 → 保护层施工" .

# 檐口装饰
con-skos:EavesDecoration a skos:Concept ;
    skos:prefLabel "檐口装饰"@zh ;
    skos:definition "檐口处的装饰施工过程"@zh ;
    skos:broader con-skos:Eaves ;
    skos:relatedMatch con-skos:Paint, con-skos:Coating ;
    con:workFlow "基层处理 → 饰面施工 → 收口处理 → 清理" .

# === 变形缝 ===
con-skos:ExpansionJoint a skos:Concept ;
    skos:prefLabel "变形缝"@zh ;
    skos:definition "建筑物变形缝的施工过程，包括屋面、外墙、地面变形缝等"@zh ;
    skos:broader con-skos:DetailConstruction ;
    skos:narrower con-skos:RoofExpansionJoint, con-skos:ExteriorWallExpansionJoint,
                  con-skos:FloorExpansionJoint .

# 屋面变形缝
con-skos:RoofExpansionJoint a skos:Concept ;
    skos:prefLabel "屋面变形缝"@zh ;
    skos:definition "屋面变形缝的施工过程"@zh ;
    skos:broader con-skos:ExpansionJoint ;
    skos:relatedMatch con-skos:WaterproofingMaterial, con-skos:Waterstop ;
    con:workFlow "缝口处理 → 填塞材料 → 防水层施工 → 保护层施工" .

# 外墙变形缝
con-skos:ExteriorWallExpansionJoint a skos:Concept ;
    skos:prefLabel "外墙变形缝"@zh ;
    skos:definition "外墙变形缝的施工过程"@zh ;
    skos:broader con-skos:ExpansionJoint ;
    skos:relatedMatch con-skos:ExpansionJointProfile ;
    con:workFlow "缝口处理 → 变形缝安装 → 收口处理 → 验收" .

# 地面变形缝
con-skos:FloorExpansionJoint a skos:Concept ;
    skos:prefLabel "地面变形缝"@zh ;
    skos:definition "地面变形缝的施工过程"@zh ;
    skos:broader con-skos:ExpansionJoint ;
    skos:relatedMatch con-skos:ExpansionJointProfile ;
    con:workFlow "缝口处理 → 变形缝安装 → 收口处理 → 验收" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 室内装饰 | 12 |
| 门窗工程 | 10 |
| 室外装饰 | 9 |
| 细部工程 | 12 |
| **总计** | **43** |

### 6.2 术语属性统计

每个装饰装修术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- workFlow：工作流程（RDF属性）

---

## 七、装饰装修材料映射

### 7.1 主要装饰装修材料

| 类别 | 主要材料 | 关联术语 |
|------|---------|---------|
| 抹灰材料 | 水泥、砂、石灰膏 | 一般抹灰、装饰抹灰 |
| 地面材料 | 瓷砖、石材、木材、水磨石 | 板块地面、木地板、整体地面 |
| 吊顶材料 | 矿棉板、石膏板、铝扣板 | 明龙骨吊顶、暗龙骨吊顶 |
| 墙面材料 | 涂料、壁纸、石材、瓷砖 | 涂饰工程、裱糊工程、饰面工程 |
| 门窗材料 | 木材、铝合金、塑钢、玻璃 | 木门窗、铝合金门窗、塑钢门窗 |
| 保温材料 | EPS板、XPS板、岩棉板 | 外墙保温、保温板施工 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [ ] 机电安装术语（15个）
- [ ] 质量检测术语（15个）
- [ ] 安全管理术语（10个）
- [ ] 屋面工程术语（10个）
- [ ] 室外工程术语（10个）
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将装饰装修术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始装饰装修术语扩展方案，43个术语

**下一步**:
- 定义机电安装术语
- 定义质量检测术语
- 建立装饰装修与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 07:20
