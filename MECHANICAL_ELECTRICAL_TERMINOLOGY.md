# ⚡ 机电安装术语扩展方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0
- DECORATION_TERMINOLOGY.md v1.0
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、机电安装术语概述

### 1.1 机电安装术语分类

机电安装术语可分为以下主要类别：

| 类别 | 说明 | 术语数量 |
|------|------|---------|
| **给排水工程** | 室内给水、排水、消防等 | 15+ |
| **电气工程** | 强电、弱电、配电等 | 15+ |
| **暖通工程** | 供暖、通风、空调等 | 10+ |
| **智能建筑** | 楼宇自控、安防等 | 10+ |
| **总计** | - | 50+ |

---

## 二、给排水工程术语

### 2.1 术语层次结构

```
给排水工程
├── 室内给水
│   ├── 给水管道安装
│   ├── 给水设备安装
│   └── 水压试验
├── 室内排水
│   ├── 排水管道安装
│   ├── 排水通气管安装
│   └── 通球试验
├── 消防给水
│   ├── 消火栓系统安装
│   ├── 自动喷淋系统安装
│   └── 消防水泵安装
└── 卫生器具
    ├── 洁具安装
    ├── 配件安装
    └── 通水试验
```

### 2.2 术语定义

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 给排水工程顶层概念 ===
con-skos:PlumbingConstruction a skos:Concept ;
    skos:prefLabel "给排水工程"@zh ;
    skos:definition "建筑物给水、排水、消防给水等管道及设备安装施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:IndoorWaterSupply, con-skos:IndoorDrainage,
                  con-skos:FireWaterSupply, con-skos:SanitaryFixtures .

# === 室内给水 ===
con-skos:IndoorWaterSupply a skos:Concept ;
    skos:prefLabel "室内给水"@zh ;
    skos:definition "建筑物内部给水管道及设备的安装施工过程"@zh ;
    skos:broader con-skos:PlumbingConstruction ;
    skos:narrower con-skos:WaterPipeInstallation, con-skos:WaterEquipmentInstallation,
                  con-skos:WaterPressureTest .

# 给水管道安装
con-skos:WaterPipeInstallation a skos:Concept ;
    skos:prefLabel "给水管道安装"@zh ;
    skos:definition "室内给水管道的安装施工过程"@zh ;
    skos:broader con-skos:IndoorWaterSupply ;
    skos:relatedMatch con-skos:Pipe, con-skos:Valve, con-skos:WaterMeter ;
    con:workFlow "管道预制 → 管道支架安装 → 管道连接 → 阀门安装 → 试压" .

# 给水设备安装
con-skos:WaterEquipmentInstallation a skos:Concept ;
    skos:prefLabel "给水设备安装"@zh ;
    skos:definition "给水泵、水箱等给水设备的安装施工过程"@zh ;
    skos:broader con-skos:IndoorWaterSupply ;
    skos:relatedMatch con-skos:WaterPump, con-skos:WaterTank ;
    con:workFlow "设备就位 → 设备找平 → 设备固定 → 管道连接 → 试运行" .

# 水压试验
con-skos:WaterPressureTest a skos:Concept ;
    skos:prefLabel "水压试验"@zh ;
    skos:definition "给水管道和设备的水压强度试验和严密性试验过程"@zh ;
    skos:broader con-skos:IndoorWaterSupply ;
    skos:relatedMatch con-skos:PressureGauge ;
    con:workFlow "系统充水 → 升压 → 检查 → 保压 → 卸压 → 验收" .

# === 室内排水 ===
con-skos:IndoorDrainage a skos:Concept ;
    skos:prefLabel "室内排水"@zh ;
    skos:definition "建筑物内部排水管道及通气管的安装施工过程"@zh ;
    skos:broader con-skos:PlumbingConstruction ;
    skos:narrower con-skos:DrainPipeInstallation, con-skos:VentPipeInstallation,
                  con-skos:BallTest .

# 排水管道安装
con-skos:DrainPipeInstallation a skos:Concept ;
    skos:prefLabel "排水管道安装"@zh ;
    skos:definition "室内排水管道的安装施工过程"@zh ;
    skos:broader con-skos:IndoorDrainage ;
    skos:relatedMatch con-skos:Pipe, con-skos:DrainagePipe ;
    con:workFlow "管道预制 → 管道支架安装 → 管道连接 → 坡度调整 → 封口" .

# 排水通气管安装
con-skos:VentPipeInstallation a skos:Concept ;
    skos:prefLabel "排水通气管安装"@zh ;
    skos:definition "排水通气管的安装施工过程"@zh ;
    skos:broader con-skos:IndoorDrainage ;
    skos:relatedMatch con-skos:VentPipe ;
    con:workFlow "管道预制 → 管道安装 → 伸顶通气 → 验收" .

# 通球试验
con-skos:BallTest a skos:Concept ;
    skos:prefLabel "通球试验"@zh ;
    skos:definition "排水管道通球试验，检查管道畅通性的过程"@zh ;
    skos:broader con-skos:IndoorDrainage ;
    skos:relatedMatch con-skos:DrainagePipe ;
    con:workFlow "试验准备 → 通球试验 → 球体回收 → 检查记录 → 验收" .

# === 消防给水 ===
con-skos:FireWaterSupply a skos:Concept ;
    skos:prefLabel "消防给水"@zh ;
    skos:definition "建筑物消防给水系统的安装施工过程"@zh ;
    skos:broader con-skos:PlumbingConstruction ;
    skos:narrower con-skos:HydrantSystemInstallation, con-skos:SprinklerSystemInstallation,
                  con-skos:FirePumpInstallation .

# 消火栓系统安装
con-skos:HydrantSystemInstallation a skos:Concept ;
    skos:prefLabel "消火栓系统安装"@zh ;
    skos:definition "室内消火栓系统的安装施工过程"@zh ;
    skos:broader con-skos:FireWaterSupply ;
    skos:relatedMatch con-skos:FireHydrant, con-skos:FireHose ;
    con:workFlow "管道安装 → 消火栓箱安装 → 水带安装 → 试压 → 验收" .

# 自动喷淋系统安装
con-skos:SprinklerSystemInstallation a skos:Concept ;
    skos:prefLabel "自动喷淋系统安装"@zh ;
    skos:definition "自动喷水灭火系统的安装施工过程"@zh ;
    skos:broader con-skos:FireWaterSupply ;
    skos:relatedMatch con-skos:Sprinkler, con-skos:AlarmValve ;
    con:workFlow "管道安装 → 喷头安装 → 报警阀安装 → 试压 → 验收" .

# 消防水泵安装
con-skos:FirePumpInstallation a skos:Concept ;
    skos:prefLabel "消防水泵安装"@zh ;
    skos:definition "消防水泵的安装施工过程"@zh ;
    skos:broader con-skos:FireWaterSupply ;
    skos:relatedMatch con-skos:FirePump ;
    con:workFlow "设备就位 → 设备找平 → 设备固定 → 管道连接 → 试运行 → 验收" .

# === 卫生器具 ===
con-skos:SanitaryFixtures a skos:Concept ;
    skos:prefLabel "卫生器具"@zh ;
    skos:definition "卫生洁具的安装施工过程"@zh ;
    skos:broader con-skos:PlumbingConstruction ;
    skos:narrower con-skos:FixtureInstallation, con-skos:FixtureAccessoryInstallation,
                  con-skos:WaterTest .

# 洁具安装
con-skos:FixtureInstallation a skos:Concept ;
    skos:prefLabel "洁具安装"@zh ;
    skos:definition "卫生洁具的安装施工过程"@zh ;
    skos:broader con-skos:SanitaryFixtures ;
    skos:relatedMatch con-skos:Toilet, con-skos:Washbasin, con-skos:Bathtub ;
    con:workFlow "洁具就位 → 洁具固定 → 管道连接 → 验收" .

# 配件安装
con-skos:FixtureAccessoryInstallation a skos:Concept ;
    skos:prefLabel "配件安装"@zh ;
    skos:definition "卫生洁具配件的安装施工过程"@zh ;
    skos:broader con-skos:SanitaryFixtures ;
    skos:relatedMatch con-skos:Faucet, con-skos:Drain ;
    con:workFlow "配件就位 → 配件固定 → 调试 → 验收" .

# 通水试验
con-skos:WaterTest a skos:Concept ;
    skos:prefLabel "通水试验"@zh ;
    skos:definition "卫生洁具通水试验，检查使用功能的过程"@zh ;
    skos:broader con-skos:SanitaryFixtures ;
    skos:relatedMatch con-skos:SanitaryFixtures ;
    con:workFlow "系统充水 → 通水试验 → 检查排水 → 检查密封 → 验收" .
```

---

## 三、电气工程术语

### 3.1 术语层次结构

```
电气工程
├── 强电工程
│   ├── 配电柜安装
│   ├── 配电箱安装
│   ├── 电缆敷设
│   ├── 桥架安装
│   └── 穿管配线
├── 照明工程
│   ├── 灯具安装
│   ├── 开关插座安装
│   └── 照明调试
├── 防雷接地
│   ├── 接地装置安装
│   ├── 接地干线安装
│   └── 避雷带安装
└── 弱电工程
    ├── 综合布线
    ├── 电话网络
    └── 智能家居
```

### 3.2 术语定义

```turtle
# === 电气工程顶层概念 ===
con-skos:ElectricalConstruction a skos:Concept ;
    skos:prefLabel "电气工程"@zh ;
    skos:definition "建筑物强电、弱电等电气系统的安装施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:HighVoltageElectrical, con-skos:Lighting,
                  con-skos:LightningProtection, con-skos:LowVoltageElectrical .

# === 强电工程 ===
con-skos:HighVoltageElectrical a skos:Concept ;
    skos:prefLabel "强电工程"@zh ;
    skos:definition "建筑物强电系统的安装施工过程"@zh ;
    skos:broader con-skos:ElectricalConstruction ;
    skos:narrower con-skos:DistributionCabinetInstallation, con-skos:DistributionBoxInstallation,
                  con-skos:CableLaying, con-skos:CableTrayInstallation, con-skos:ConduitWiring .

# 配电柜安装
con-skos:DistributionCabinetInstallation a skos:Concept ;
    skos:prefLabel "配电柜安装"@zh ;
    skos:definition "配电柜的安装施工过程"@zh ;
    skos:broader con-skos:HighVoltageElectrical ;
    skos:relatedMatch con-skos:DistributionCabinet ;
    con:workFlow "柜体就位 → 柜体找平 → 柜体固定 → 母线安装 → 接线 → 调试 → 验收" .

# 配电箱安装
con-skos:DistributionBoxInstallation a skos:Concept ;
    skos:prefLabel "配电箱安装"@zh ;
    skos:definition "配电箱的安装施工过程"@zh ;
    skos:broader con-skos:HighVoltageElectrical ;
    skos:relatedMatch con-skos:DistributionBox ;
    con:workFlow "箱体就位 → 箱体固定 → 元器件安装 → 接线 → 调试 → 验收" .

# 电缆敷设
con-skos:CableLaying a skos:Concept ;
    skos:prefLabel "电缆敷设"@zh ;
    skos:definition "电缆的敷设施工过程"@zh ;
    skos:broader con-skos:HighVoltageElectrical ;
    skos:relatedMatch con-skos:Cable, con-skos:PowerCable ;
    con:workFlow "电缆检查 → 电缆敷设 → 电缆固定 → 电缆头制作 → 试验 → 验收" .

# 桥架安装
con-skos:CableTrayInstallation a skos:Concept ;
    skos:prefLabel "桥架安装"@zh ;
    skos:definition "电缆桥架的安装施工过程"@zh ;
    skos:broader con-skos:HighVoltageElectrical ;
    skos:relatedMatch con-skos:CableTray ;
    con:workFlow "桥架放样 → 支架安装 → 桥架安装 → 桥架接地 → 验收" .

# 穿管配线
con-skos:ConduitWiring a skos:Concept ;
    skos:prefLabel "穿管配线"@zh ;
    skos:definition "电线穿管敷设的施工过程"@zh ;
    skos:broader con-skos:HighVoltageElectrical ;
    skos:relatedMatch con-skos:Conduit, con-skos:Wire ;
    con:workFlow "管路敷设 → 穿线 → 接线 → 绝缘测试 → 验收" .

# === 照明工程 ===
con-skos:Lighting a skos:Concept ;
    skos:prefLabel "照明工程"@zh ;
    skos:definition "建筑物照明系统的安装施工过程"@zh ;
    skos:broader con-skos:ElectricalConstruction ;
    skos:narrower con-skos:LightingFixtureInstallation, con-skos:SwitchSocketInstallation,
                  con-skos:LightingCommissioning .

# 灯具安装
con-skos:LightingFixtureInstallation a skos:Concept ;
    skos:prefLabel "灯具安装"@zh ;
    skos:definition "照明灯具的安装施工过程"@zh ;
    skos:broader con-skos:Lighting ;
    skos:relatedMatch con-skos:Light, con-skos:CeilingLight, con-skos:WallLight ;
    con:workFlow "灯具检查 → 灯具安装 → 接线 → 调试 → 验收" .

# 开关插座安装
con-skos:SwitchSocketInstallation a skos:Concept ;
    skos:prefLabel "开关插座安装"@zh ;
    skos:definition "开关和插座的安装施工过程"@zh ;
    skos:broader con-skos:Lighting ;
    skos:relatedMatch con-skos:Switch, con-skos:Socket ;
    con:workFlow "底盒安装 → 接线 → 面板安装 → 调试 → 验收" .

# 照明调试
con-skos:LightingCommissioning a skos:Concept ;
    skos:prefLabel "照明调试"@zh ;
    skos:definition "照明系统的调试和检测过程"@zh ;
    skos:broader con-skos:Lighting ;
    skos:relatedMatch con-skos:Light ;
    con:workFlow "回路检查 → 灯具调试 → 开关调试 → 照度测试 → 验收" .

# === 防雷接地 ===
con-skos:LightningProtection a skos:Concept ;
    skos:prefLabel "防雷接地"@zh ;
    skos:definition "建筑物防雷接地系统的安装施工过程"@zh ;
    skos:broader con-skos:ElectricalConstruction ;
    skos:narrower con-skos:GroundingDeviceInstallation, con-skos:GroundingMainInstallation,
                  con-skos:LightningBeltInstallation .

# 接地装置安装
con-skos:GroundingDeviceInstallation a skos:Concept ;
    skos:prefLabel "接地装置安装"@zh ;
    skos:definition "接地装置的安装施工过程"@zh ;
    skos:broader con-skos:LightningProtection ;
    skos:relatedMatch con-skos:GroundingElectrode ;
    con:workFlow "接地体安装 → 接地线连接 → 焊接 → 防腐处理 → 电阻测试 → 验收" .

# 接地干线安装
con-skos:GroundingMainInstallation a skos:Concept ;
    skos:prefLabel "接地干线安装"@zh ;
    skos:definition "接地干线的安装施工过程"@zh ;
    skos:broader con-skos:LightningProtection ;
    skos:relatedMatch con-skos:GroundingWire ;
    con:workFlow "干线敷设 → 干线连接 → 焊接 → 防腐处理 → 验收" .

# 避雷带安装
con-skos:LightningBeltInstallation a skos:Concept ;
    skos:prefLabel "避雷带安装"@zh ;
    skos:definition "屋面避雷带的安装施工过程"@zh ;
    skos:broader con-skos:LightningProtection ;
    skos:relatedMatch con-skos:LightningBelt ;
    con:workFlow "避雷带预制 → 避雷带安装 → 焊接 → 防腐处理 → 验收" .

# === 弱电工程 ===
con-skos:LowVoltageElectrical a skos:Concept ;
    skos:prefLabel "弱电工程"@zh ;
    skos:definition "建筑物弱电系统的安装施工过程"@zh ;
    skos:broader con-skos:ElectricalConstruction ;
    skos:narrower con-skos:StructuredCabling, con-skos:PhoneNetwork,
                  con-skos:SmartHome .

# 综合布线
con-skos:StructuredCabling a skos:Concept ;
    skos:prefLabel "综合布线"@zh ;
    skos:definition "建筑物综合布线系统的安装施工过程"@zh ;
    skos:broader con-skos:LowVoltageElectrical ;
    skos:relatedMatch con-skos:NetworkCable, con-skos:FiberOpticCable ;
    con:workFlow "管路敷设 → 线缆敷设 → 线缆端接 → 测试 → 验收" .

# 电话网络
con-skos:PhoneNetwork a skos:Concept ;
    skos:prefLabel "电话网络"@zh ;
    skos:definition "电话和网络系统的安装施工过程"@zh ;
    skos:broader con-skos:LowVoltageElectrical ;
    skos:relatedMatch con-skos:Phone, con-skos:Network, con-skos:Router ;
    con:workFlow "设备就位 → 线缆敷设 → 设备安装 → 调试 → 验收" .

# 智能家居
con-skos:SmartHome a skos:Concept ;
    skos:prefLabel "智能家居"@zh ;
    skos:definition "智能家居系统的安装施工过程"@zh ;
    skos:broader con-skos:LowVoltageElectrical ;
    skos:relatedMatch con-skos:SmartSwitch, con-skos:SmartSensor ;
    con:workFlow "设备安装 → 线路连接 → 系统配置 → 调试 → 验收" .
```

---

## 四、暖通工程术语

### 4.1 术语层次结构

```
暖通工程
├── 供暖工程
│   ├── 供暖管道安装
│   ├── 散热器安装
│   └── 地板辐射供暖
├── 通风工程
│   ├── 风管制作
│   ├── 风管安装
│   └── 风机安装
└── 空调工程
    ├── 空调风管安装
    ├── 空调水管安装
    ├── 空调设备安装
    └── 空调调试
```

### 4.2 术语定义

```turtle
# === 暖通工程顶层概念 ===
con-skos:HVACConstruction a skos:Concept ;
    skos:prefLabel "暖通工程"@zh ;
    skos:altLabel "暖通空调工程"@zh ;
    skos:definition "建筑物供暖、通风、空调等系统的安装施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:HeatingConstruction, con-skos:VentilationConstruction,
                  con-skos:AirConditioningConstruction .

# === 供暖工程 ===
con-skos:HeatingConstruction a skos:Concept ;
    skos:prefLabel "供暖工程"@zh ;
    skos:definition "建筑物供暖系统的安装施工过程"@zh ;
    skos:broader con-skos:HVACConstruction ;
    skos:narrower con-skos:HeatingPipeInstallation, con-skos:RadiatorInstallation,
                  con-skos:RadiantFloorHeating .

# 供暖管道安装
con-skos:HeatingPipeInstallation a skos:Concept ;
    skos:prefLabel "供暖管道安装"@zh ;
    skos:definition "供暖管道的安装施工过程"@zh ;
    skos:broader con-skos:HeatingConstruction ;
    skos:relatedMatch con-skos:HeatingPipe ;
    con:workFlow "管道预制 → 管道支架安装 → 管道连接 → 阀门安装 → 试压 → 保温 → 验收" .

# 散热器安装
con-skos:RadiatorInstallation a skos:Concept ;
    skos:prefLabel "散热器安装"@zh ;
    skos:definition "散热器的安装施工过程"@zh ;
    skos:broader con-skos:HeatingConstruction ;
    skos:relatedMatch con-skos:Radiator ;
    con:workFlow "散热器就位 → 散热器固定 → 管道连接 → 阀门安装 → 试压 → 验收" .

# 地板辐射供暖
con-skos:RadiantFloorHeating a skos:Concept ;
    skos:prefLabel "地板辐射供暖"@zh ;
    skos:definition "地板辐射供暖系统的安装施工过程"@zh ;
    skos:broader con-skos:HeatingConstruction ;
    skos:relatedMatch con-skos:HeatingPipe, con-skos:InsulationBoard ;
    con:workFlow "保温层铺设 → 反射层铺设 → 盘管敷设 → 回填 → 试压 → 验收" .

# === 通风工程 ===
con-skos:VentilationConstruction a skos:Concept ;
    skos:prefLabel "通风工程"@zh ;
    skos:definition "建筑物通风系统的安装施工过程"@zh ;
    skos:broader con-skos:HVACConstruction ;
    skos:narrower con-skos:DuctFabrication, con-skos:DuctInstallation,
                  con-skos:FanInstallation .

# 风管制作
con-skos:DuctFabrication a skos:Concept ;
    skos:prefLabel "风管制作"@zh ;
    skos:definition "通风风管的制作加工过程"@zh ;
    skos:broader con-skos:VentilationConstruction ;
    skos:relatedMatch con-skos:GalvanizedSheet, con-skos:Duct ;
    con:workFlow "材料下料 → 风管成型 → 法兰制作 → 风管组装 → 检验" .

# 风管安装
con-skos:DuctInstallation a skos:Concept ;
    skos:prefLabel "风管安装"@zh ;
    skos:definition "通风风管的安装施工过程"@zh ;
    skos:broader con-skos:VentilationConstruction ;
    skos:relatedMatch con-skos:Duct, con-skos:SupportBracket ;
    con:workFlow "风管吊装 → 风管连接 → 支架固定 → 保温 → 密封 → 验收" .

# 风机安装
con-skos:FanInstallation a skos:Concept ;
    skos:prefLabel "风机安装"@zh ;
    skos:definition "通风机的安装施工过程"@zh ;
    skos:broader con-skos:VentilationConstruction ;
    skos:relatedMatch con-skos:Fan ;
    con:workFlow "风机就位 → 风机找平 → 风机固定 → 风管连接 → 软连接安装 → 试运行 → 验收" .

# === 空调工程 ===
con-skos:AirConditioningConstruction a skos:Concept ;
    skos:prefLabel "空调工程"@zh ;
    skos:definition "建筑物空调系统的安装施工过程"@zh ;
    skos:broader con-skos:HVACConstruction ;
    skos:narrower con-skos:ACDuctInstallation, con-skos:ACPipeInstallation,
                  con-skos:ACEquipmentInstallation, con-skos:ACCommissioning .

# 空调风管安装
con-skos:ACDuctInstallation a skos:Concept ;
    skos:prefLabel "空调风管安装"@zh ;
    skos:definition "空调风管的安装施工过程"@zh ;
    skos:broader con-skos:AirConditioningConstruction ;
    skos:relatedMatch con-skos:Duct ;
    con:workFlow "风管预制 → 风管吊装 → 风管连接 → 保温 → 风口安装 → 验收" .

# 空调水管安装
con-skos:ACPipeInstallation a skos:Concept ;
    skos:prefLabel "空调水管安装"@zh ;
    skos:definition "空调水管的安装施工过程"@zh ;
    skos:broader con-skos:AirConditioningConstruction ;
    skos:relatedMatch con-skos:Pipe, con-skos:InsulationMaterial ;
    con:workFlow "管道预制 → 管道支架安装 → 管道连接 → 阀门安装 → 试压 → 保温 → 验收" .

# 空调设备安装
con-skos:ACEquipmentInstallation a skos:Concept ;
    skos:prefLabel "空调设备安装"@zh ;
    skos:definition "空调主机、末端设备的安装施工过程"@zh ;
    skos:broader con-skos:AirConditioningConstruction ;
    skos:relatedMatch con-skos:ACUnit, con-skos:FCU, con-skos:AHU ;
    con:workFlow "设备就位 → 设备找平 → 设备固定 → 管道连接 → 电气连接 → 试运行 → 验收" .

# 空调调试
con-skos:ACCommissioning a skos:Concept ;
    skos:prefLabel "空调调试"@zh ;
    skos:definition "空调系统的调试和检测过程"@zh ;
    skos:broader con-skos:AirConditioningConstruction ;
    skos:relatedMatch con-skos:ACUnit ;
    con:workFlow "系统检查 → 单机调试 → 联合调试 → 性能测试 → 验收" .
```

---

## 五、智能建筑术语

### 5.1 术语层次结构

```
智能建筑
├── 楼宇自控
│   ├── 传感器安装
│   ├── 执行器安装
│   └── 控制器安装
├── 安防系统
│   ├── 视频监控
│   ├── 入侵报警
│   └── 门禁系统
└── 消防报警
    ├── 探测器安装
    ├── 报警主机安装
    └── 联动调试
```

### 5.2 术语定义

```turtle
# === 智能建筑顶层概念 ===
con-skos:SmartBuilding a skos:Concept ;
    skos:prefLabel "智能建筑"@zh ;
    skos:definition "建筑物智能化系统的安装施工过程"@zh ;
    skos:broader con-skos:ConstructionProcess ;
    skos:narrower con-skos:BuildingAutomation, con-skos:SecuritySystem,
                  con-skos:FireAlarm .

# === 楼宇自控 ===
con-skos:BuildingAutomation a skos:Concept ;
    skos:prefLabel "楼宇自控"@zh ;
    skos:definition "建筑物自动化控制系统的安装施工过程"@zh ;
    skos:broader con-skos:SmartBuilding ;
    skos:narrower con-skos:SensorInstallation, con-skos:ActuatorInstallation,
                  con-skos:ControllerInstallation .

# 传感器安装
con-skos:SensorInstallation a skos:Concept ;
    skos:prefLabel "传感器安装"@zh ;
    skos:definition "温度、湿度、压力等传感器的安装施工过程"@zh ;
    skos:broader con-skos:BuildingAutomation ;
    skos:relatedMatch con-skos:Sensor, con-skos:TemperatureSensor, con-skos:HumiditySensor ;
    con:workFlow "传感器定位 → 传感器安装 → 线路连接 → 调试 → 验收" .

# 执行器安装
con-skos:ActuatorInstallation a skos:Concept ;
    skos:prefLabel "执行器安装"@zh ;
    skos:definition "阀门、风阀等执行器的安装施工过程"@zh ;
    skos:broader con-skos:BuildingAutomation ;
    skos:relatedMatch con-skos:Actuator, con-skos:ControlValve ;
    con:workFlow "执行器定位 → 执行器安装 → 线路连接 → 调试 → 验收" .

# 控制器安装
con-skos:ControllerInstallation a skos:Concept ;
    skos:prefLabel "控制器安装"@zh ;
    skos:definition "楼宇自控控制器的安装施工过程"@zh ;
    skos:broader con-skos:BuildingAutomation ;
    skos:relatedMatch con-skos:Controller, con-skos:DDC ;
    con:workFlow "控制器就位 → 控制器固定 → 线路连接 → 配置 → 调试 → 验收" .

# === 安防系统 ===
con-skos:SecuritySystem a skos:Concept ;
    skos:prefLabel "安防系统"@zh ;
    skos:definition "建筑物安防系统的安装施工过程"@zh ;
    skos:broader con-skos:SmartBuilding ;
    skos:narrower con-skos:VideoSurveillance, con-skos:IntrusionAlarm,
                  con-skos:AccessControl .

# 视频监控
con-skos:VideoSurveillance a skos:Concept ;
    skos:prefLabel "视频监控"@zh ;
    skos:definition "视频监控系统的安装施工过程"@zh ;
    skos:broader con-skos:SecuritySystem ;
    skos:relatedMatch con-skos:Camera, con-skos:VideoRecorder ;
    con:workFlow "摄像机定位 → 摄像机安装 → 线缆敷设 → 录像机安装 → 调试 → 验收" .

# 入侵报警
con-skos:IntrusionAlarm a skos:Concept ;
    skos:prefLabel "入侵报警"@zh ;
    skos:definition "入侵报警系统的安装施工过程"@zh ;
    skos:broader con-skos:SecuritySystem ;
    skos:relatedMatch con-skos:Detector, con-skos:AlarmPanel ;
    con:workFlow "探测器定位 → 探测器安装 → 报警主机安装 → 线路连接 → 调试 → 验收" .

# 门禁系统
con-skos:AccessControl a skos:Concept ;
    skos:prefLabel "门禁系统"@zh ;
    skos:definition "门禁系统的安装施工过程"@zh ;
    skos:broader con-skos:SecuritySystem ;
    skos:relatedMatch con-skos:AccessControlPanel, con-skos:CardReader ;
    con:workFlow "读卡器定位 → 读卡器安装 → 控制器安装 → 线路连接 → 调试 → 验收" .

# === 消防报警 ===
con-skos:FireAlarm a skos:Concept ;
    skos:prefLabel "消防报警"@zh ;
    skos:definition "建筑物消防报警系统的安装施工过程"@zh ;
    skos:broader con-skos:SmartBuilding ;
    skos:narrower con-skos:DetectorInstallation, con-skos:FireAlarmPanelInstallation,
                  con-skos:LinkageCommissioning .

# 探测器安装
con-skos:DetectorInstallation a skos:Concept ;
    skos:prefLabel "探测器安装"@zh ;
    skos:definition "火灾探测器的安装施工过程"@zh ;
    skos:broader con-skos:FireAlarm ;
    skos:relatedMatch con-skos:SmokeDetector, con-skos:HeatDetector ;
    con:workFlow "探测器定位 → 探测器安装 → 线路连接 → 调试 → 验收" .

# 报警主机安装
con-skos:FireAlarmPanelInstallation a skos:Concept ;
    skos:prefLabel "报警主机安装"@zh ;
    skos:definition "消防报警主机的安装施工过程"@zh ;
    skos:broader con-skos:FireAlarm ;
    skos:relatedMatch con-skos:FireAlarmPanel ;
    con:workFlow "主机就位 → 主机固定 → 线路连接 → 配置 → 调试 → 验收" .

# 联动调试
con-skos:LinkageCommissioning a skos:Concept ;
    skos:prefLabel "联动调试"@zh ;
    skos:definition "消防报警系统与其他系统的联动调试过程"@zh ;
    skos:broader con-skos:FireAlarm ;
    skos:relatedMatch con-skos:FireAlarm, con-skos:FireWaterSupply, con-skos:ACUnit ;
    con:workFlow "系统检查 → 联动测试 → 性能测试 → 验收" .
```

---

## 六、术语统计

### 6.1 新增术语统计

| 类别 | 术语数量 |
|------|---------|
| 给排水工程 | 12 |
| 电气工程 | 15 |
| 暖通工程 | 12 |
| 智能建筑 | 11 |
| **总计** | **50** |

### 6.2 术语属性统计

每个机电安装术语包含以下属性：
- prefLabel：首选标签
- altLabel：备选标签
- definition：定义
- broader：上级概念
- narrower：下级概念
- relatedMatch：相关概念（材料、构件等）
- workFlow：工作流程（RDF属性）

---

## 七、机电安装材料映射

### 7.1 主要机电安装材料

| 类别 | 主要材料 | 关联术语 |
|------|---------|---------|
| 给水管材 | 镀锌钢管、PPR管、PE管、不锈钢管 | 给水管道安装 |
| 排水管材 | UPVC管、铸铁管、混凝土管 | 排水管道安装 |
| 电缆 | 电力电缆、控制电缆、网络电缆 | 电缆敷设、综合布线 |
| 导线 | BV线、BVR线、RVS线 | 穿管配线 |
| 电线管 | PVC管、KBG管、JDG管 | 穿管配线、桥架安装 |
| 风管 | 镀锌钢板风管、不锈钢风管、玻璃钢风管 | 风管制作、风管安装 |
| 保温材料 | 橡塑保温板、玻璃棉、岩棉 | 空调水管保温、风管保温 |
| 配电设备 | 配电柜、配电箱、开关柜 | 配电柜安装、配电箱安装 |
| 暖通设备 | 空调主机、风机、水泵 | 空调设备安装、风机安装 |
| 消防设备 | 消火栓、喷头、报警阀 | 消火栓系统安装、自动喷淋系统安装 |

---

## 八、下一步计划

### 8.1 待完成术语类别

- [x] 装饰装修术语（43个）✅
- [x] 机电安装术语（50个）✅
- [ ] 质量检测术语（15个）
- [ ] 安全管理术语（10个）
- [ ] 屋面工程术语（10个）
- [ ] 室外工程术语（10个）
- [ ] 竣工验收术语（10个）

### 8.2 术语映射

将机电安装术语与以下内容进行映射：
- [ ] 与构件术语的映射（流程-构件关联）
- [ ] 与材料术语的映射（流程-材料关联）
- [ ] 与规范术语的映射（流程-规范关联）
- [ ] 与IFC施工过程的映射

---

**版本历史**:
- v1.0 (2026-03-14): 初始机电安装术语扩展方案，50个术语

**下一步**:
- 定义质量检测术语
- 定义安全管理术语
- 建立机电安装与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 07:40
