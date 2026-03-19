# 📚 术语映射关系详细文档

**版本**: v1.0
**创建日期**: 2026-03-13
**关联文档**:
- SKOS_TERMINOLOGY.md v1.3
- ONTOLOGY.md v1.2

---

## 一、映射概述

### 1.1 映射类型定义

| 映射类型 | URI | 说明 | 对称性 | 传递性 |
|---------|-----|------|--------|--------|
| **exactMatch** | skos:exactMatch | 精确匹配：概念完全相同 | ✅ 是 | ✅ 是 |
| **closeMatch** | skos:closeMatch | 贴近匹配：概念相似但不完全相同 | ✅ 是 | ❌ 否 |
| **broadMatch** | skos:broadMatch | 宽泛匹配：目标概念更宽泛 | ❌ 否（narrowMatch为逆） | ❌ 否 |
| **narrowMatch** | skos:narrowMatch | 狭窄匹配：目标概念更具体 | ❌ 否（broadMatch为逆） | ❌ 否 |
| **relatedMatch** | skos:relatedMatch | 相关匹配：概念相关但无包含关系 | ✅ 是 | ❌ 否 |

### 1.2 映射方向说明

```
映射方向：
SKOS术语 → 本体类（con）
   ├─ exactMatch: 完全对应
   └─ closeMatch: 相似概念

SKOS术语 → IFC本体（ifc）
   ├─ exactMatch: 完全对应
   └─ closeMatch: 相似概念

SKOS术语 → SKOS术语
   ├─ broader/narrower: 层次关系
   └─ related: 相关关系
```

---

## 二、SKOS术语与本体类的映射

### 2.1 结构构件映射

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix con: <http://construction.org/ontology#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 梁类映射 ===
con-skos:Beam skos:exactMatch con:Beam ;
    skos:note "SKOS术语与本体类的精确映射"@zh .

con-skos:MainBeam skos:exactMatch con:MainBeam ;
    skos:note "主梁概念对应"@zh .

con-skos:SecondaryBeam skos:exactMatch con:SecondaryBeam ;
    skos:note "次梁概念对应"@zh .

con-skos:CantileverBeam skos:closeMatch con:CouplingBeam ;
    skos:note "悬挑梁与连梁概念相近"@zh .

con-skos:ContinuousBeam skos:relatedMatch con:Beam ;
    skos:note "连续梁是梁的一种类型"@zh .

con-skos:TransferBeam skos:exactMatch con:Beam ;
    skos:note "转换梁是梁的一种特殊类型"@zh .

# === 柱类映射 ===
con-skos:Column skos:exactMatch con:Column ;
    skos:note "柱概念精确对应"@zh .

con-skos:RectangularColumn skos:exactMatch con:Column ;
    skos:note "矩形柱是柱的一种类型（可通过截面尺寸区分）"@zh .

con-skos:CircularColumn skos:exactMatch con:Column ;
    skos:note "圆形柱是柱的一种类型（可通过截面形状区分）"@zh .

con-skos:LColumn skos:closeMatch con:Column ;
    skos:note "L形柱是异形柱的一种"@zh .

con-skos:TColumn skos:closeMatch con:Column ;
    skos:note "T形柱是异形柱的一种"@zh .

con-skos:CrossColumn skos:closeMatch con:Column ;
    skos:note "十字形柱是异形柱的一种"@zh .

con-skos:CompositeColumn skos:exactMatch con:Column ;
    skos:note "组合柱是柱的一种材料类型（可通过madeOf关系区分）"@zh .

# === 板类映射 ===
con-skos:Slab skos:exactMatch con:Slab ;
    skos:note "板概念精确对应"@zh .

con-skos:FloorSlab skos:exactMatch con:FloorSlab ;
    skos:note "楼板概念精确对应"@zh .

con-skos:RoofSlab skos:exactMatch con:RoofSlab ;
    skos:note "屋面板概念精确对应"@zh .

con-skos:BasementSlab skos:exactMatch con:FloorSlab ;
    skos:note "基础底板是楼板的一种特殊类型"@zh .

con-skos:OneWaySlab skos:relatedMatch con:Slab ;
    skos:note "单向板是板的受力类型"@zh .

con-skos:TwoWaySlab skos:relatedMatch con:Slab ;
    skos:note "双向板是板的受力类型"@zh .

con-skos:RibbedSlab skos:relatedMatch con:Slab ;
    skos:note "密肋板是板的结构形式"@zh .

# === 墙类映射 ===
con-skos:Wall skos:exactMatch con:Wall ;
    skos:note "墙概念精确对应"@zh .

con-skos:ShearWall skos:exactMatch con:ShearWall ;
    skos:note "剪力墙概念精确对应"@zh .

con-skos:LoadBearingWall skos:exactMatch con:Wall ;
    skos:note "承重墙是墙的一种功能类型"@zh .

con-skos:PartitionWall skos:exactMatch con:InteriorWall ;
    skos:note "隔墙是内墙的一种"@zh .

con-skos:RetainingWall skos:exactMatch con:FoundationWall ;
    skos:note "挡土墙与基础墙概念相近"@zh .

con-skos:CurtainWall skos:exactMatch con:ExteriorWall ;
    skos:note "幕墙是外墙的一种类型"@zh .

# === 基础类映射 ===
con-skos:Foundation skos:exactMatch con:Foundation ;
    skos:note "基础概念精确对应"@zh .

con-skos:ShallowFoundation skos:broadMatch con:Foundation ;
    skos:note "浅基础是基础的一种类型"@zh .

con-skos:DeepFoundation skos:broadMatch con:Foundation ;
    skos:note "深基础是基础的一种类型"@zh .

con-skos:PileFoundation skos:broadMatch con:Foundation ;
    skos:note "桩基础是深基础的一种类型"@zh .

con-skos:RaftFoundation skos:exactMatch con:Foundation ;
    skos:note "筏板基础是基础的一种类型"@zh .

con-skos:StripFoundation skos:exactMatch con:Foundation ;
    skos:note "条形基础是基础的一种类型"@zh .

con-skos:IsolatedFoundation skos:exactMatch con:Foundation ;
    skos:note "独立基础是基础的一种类型"@zh .

con-skos:PrecastPile skos:relatedMatch con:Foundation ;
    skos:note "预制桩是桩的施工方法"@zh .

con-skos:CastInPlacePile skos:relatedMatch con:Foundation ;
    skos:note "灌注桩是桩的施工方法"@zh .
```

### 2.2 建筑构件映射

```turtle
# === 建筑构件映射 ===
con-skos:BuildingElement skos:exactMatch con:BuildingElement ;
    skos:note "建筑构件概念精确对应"@zh .

con-skos:ArchitecturalElement skos:broadMatch con:BuildingElement ;
    skos:note "建筑构件包含建筑装修构件"@zh .

con-skos:EnvelopeElement skos:broadMatch con:EnclosureElement ;
    skos:note "围护构件概念相近"@zh .

con-skos:InteriorElement skos:relatedMatch con:BuildingElement ;
    skos:note "内部构件是建筑构件的一部分"@zh .

# === 门窗映射 ===
con-skos:Door skos:exactMatch con:Door ;
    skos:note "门概念精确对应"@zh .

con-skos:Window skos:exactMatch con:Window ;
    skos:note "窗概念精确对应"@zh .

con-skos:WoodenDoor skos:relatedMatch con:Door ;
    skos:note "木门是门的一种材料类型"@zh .

con-skos:MetalDoor skos:relatedMatch con:Door ;
    skos:note "金属门是门的一种材料类型"@zh .

con-skos:GlassDoor skos:relatedMatch con:Door ;
    skos:note "玻璃门是门的一种材料类型"@zh .

con-skos:FireDoor skos:relatedMatch con:Door ;
    skos:note "防火门是门的一种功能类型"@zh .

con-skos:AutomaticDoor skos:relatedMatch con:Door ;
    skos:note "自动门是门的一种开启方式"@zh .

# === 楼梯映射 ===
con-skos:Stairs skos:exactMatch con:Stairs ;
    skos:note "楼梯概念精确对应"@zh .

con-skos:ConcreteStairs skos:relatedMatch con:Stairs ;
    skos:note "混凝土楼梯是楼梯的材料类型"@zh .

con-skos:SteelStairs skos:relatedMatch con:Stairs ;
    skos:note "钢楼梯是楼梯的材料类型"@zh .

con-skos:WoodenStairs skos:relatedMatch con:Stairs ;
    skos:note "木楼梯是楼梯的材料类型"@zh .

con-skos:Escalator skos:closeMatch con:Stairs ;
    skos:note "自动扶梯与楼梯概念相近"@zh .

con-skos:Elevator skos:closeMatch con:Stairs ;
    skos:note "电梯与楼梯概念相近（都是垂直交通构件）"@zh .

# === 其他建筑构件映射 ===
con-skos:Railing skos:relatedMatch con:BuildingElement ;
    skos:note "栏杆是建筑构件"@zh .

con-skos:Ceiling skos:exactMatch con:Ceiling ;
    skos:note "吊顶概念精确对应"@zh .

con-skos:Roof skos:exactMatch con:Roof ;
    skos:note "屋顶概念精确对应"@zh .

con-skos:ExteriorWall skos:exactMatch con:ExteriorWall ;
    skos:note "外墙概念精确对应"@zh .

con-skos:FoundationWall skos:exactMatch con:FoundationWall ;
    skos:note "基础墙概念精确对应"@zh .

con-skos:PartitionWall skos:exactMatch con:InteriorWall ;
    skos:note "分隔墙与内墙概念相近"@zh .

con-skos:FloorFinish skos:relatedMatch con:BuildingElement ;
    skos:note "地面饰面是建筑构件的一部分"@zh .

con-skos:WallFinish skos:relatedMatch con:BuildingElement ;
    skos:note "墙面饰面是建筑构件的一部分"@zh .

con-skos:BathroomFixture skos:relatedMatch con:BuildingElement ;
    skos:note "卫生洁具是建筑构件"@zh .
```

### 2.3 材料术语映射

```turtle
# === 材料顶层映射 ===
con-skos:Material skos:exactMatch con:Material ;
    skos:note "材料概念精确对应"@zh .

con-skos:StructuralMaterial skos:broadMatch con:Material ;
    skos:note "结构材料是材料的一种类型"@zh .

con-skos:FinishingMaterial skos:broadMatch con:Material ;
    skos:note "装饰材料是材料的一种类型"@zh .

con-skos:InsulationMaterial skos:broadMatch con:Material ;
    skos:note "保温材料是材料的一种类型"@zh .

# === 混凝土映射 ===
con-skos:Concrete skos:exactMatch con:Concrete ;
    skos:note "混凝土概念精确对应"@zh .

con-skos:OrdinaryConcrete skos:narrowMatch con:Concrete ;
    skos:note "普通混凝土是混凝土的一种类型"@zh .

con-skos:HighStrengthConcrete skos:narrowMatch con:Concrete ;
    skos:note "高强混凝土是混凝土的一种类型"@zh .

con-skos:LightweightConcrete skos:narrowMatch con:Concrete ;
    skos:note "轻骨料混凝土是混凝土的一种类型"@zh .

con-skos:SelfCompactingConcrete skos:narrowMatch con:Concrete ;
    skos:note "自密实混凝土是混凝土的一种类型"@zh .

# === 混凝土强度等级映射 ===
con-skos:C15 skos:exactMatch con:C15 ;
    skos:note "C15混凝土强度等级精确对应"@zh .

con-skos:C20 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C20是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C25 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C25是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C30 skos:exactMatch con:C30 ;
    skos:note "C30混凝土强度等级精确对应"@zh .

con-skos:C35 skos:exactMatch con:C35 ;
    skos:note "C35混凝土强度等级精确对应"@zh .

con-skos:C40 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C40是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C45 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C45是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C50 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C50是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C60 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C60是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C70 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C70是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C80 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C80是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C90 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C90是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

con-skos:C100 skos:exactMatch con:ConcreteStrengthGrade ;
    skos:note "C100是混凝土强度等级，需要通过hasCompressiveStrength属性区分"@zh .

# === 钢筋映射 ===
con-skos:Rebar skos:exactMatch con:Rebar ;
    skos:note "钢筋概念精确对应"@zh .

con-skos:HPB300 skos:exactMatch con:RebarGrade ;
    skos:note "HPB300钢筋等级精确对应，需要通过hasGrade属性区分"@zh .

con-skos:HRB335 skos:exactMatch con:RebarGrade ;
    skos:note "HRB335钢筋等级精确对应，需要通过hasGrade属性区分"@zh .

con-skos:HRB400 skos:exactMatch con:RebarGrade ;
    skos:note "HRB400钢筋等级精确对应，需要通过hasGrade属性区分"@zh .

con-skos:HRB500 skos:exactMatch con:RebarGrade ;
    skos:note "HRB500钢筋等级精确对应，需要通过hasGrade属性区分"@zh .

con-skos:HRB600 skos:exactMatch con:RebarGrade ;
    skos:note "HRB600钢筋等级精确对应，需要通过hasGrade属性区分"@zh .

# === 钢材映射 ===
con-skos:Steel skos:exactMatch con:Material ;
    skos:note "钢材概念是材料的一种"@zh .

con-skos:CarbonSteel skos:narrowMatch con:Material ;
    skos:note "碳素钢是材料的一种"@zh .

con-skos:AlloySteel skos:narrowMatch con:Material ;
    skos:note "合金钢是材料的一种"@zh .

con-skos:StainlessSteel skos:narrowMatch con:Material ;
    skos:note "不锈钢是材料的一种"@zh .

con-skos:StructuralSteel skos:relatedMatch con:StructuralElement ;
    skos:note "结构钢既可是材料也可是构件"@zh .

# === 砌体材料映射 ===
con-skos:Masonry skos:exactMatch con:Material ;
    skos:note "砌体材料概念对应"@zh .

con-skos:Brick skos:exactMatch con:Material ;
    skos:note "砖是砌体材料的一种"@zh .

con-skos:ClayBrick skos:exactMatch con:Material ;
    skos:note "黏土砖是材料的一种"@zh .

con-skos:SandLimeBrick skos:exactMatch con:Material ;
    skos:note "灰砂砖是材料的一种"@zh .

con-skos:FlyAshBrick skos:exactMatch con:Material ;
    skos:note "粉煤灰砖是材料的一种"@zh .

con-skos:HollowBrick skos:exactMatch con:Material ;
    skos:note "空心砖是材料的一种"@zh .

con-skos:ConcreteBlock skos:exactMatch con:Material ;
    skos:note "混凝土砌块是材料的一种"@zh .

con-skos:AACBlock skos:exactMatch con:Material ;
    skos:note "加气混凝土块是材料的一种"@zh .

con-skos:FlyAshBlock skos:exactMatch con:Material ;
    skos:note "粉煤灰块是材料的一种"@zh .

# === 砂浆映射 ===
con-skos:Mortar skos:exactMatch con:Material ;
    skos:note "砂浆概念对应"@zh .

con-skos:CementMortar skos:exactMatch con:Material ;
    skos:note "水泥砂浆是材料的一种"@zh .

con-skos:SandLimeMortar skos:exactMatch con:Material ;
    skos:note "石灰砂浆是材料的一种"@zh .

con-skos:GypsumMortar skos:exactMatch con:Material ;
    skos:note "石膏砂浆是材料的一种"@zh .

# === 水泥映射 ===
con-skos:Cement skos:exactMatch con:Material ;
    skos:note "水泥概念对应"@zh .

con-skos:PortlandCement skos:exactMatch con:Material ;
    skos:note "硅酸盐水泥是材料的一种"@zh .

con-skos:SlagCement skos:exactMatch con:Material ;
    skos:note "矿渣水泥是材料的一种"@zh .

con-skos:FlyAshCement skos:exactMatch con:Material ;
    skos:note "粉煤灰水泥是材料的一种"@zh .

con-skos:WhiteCement skos:exactMatch con:Material ;
    skos:note "白水泥是材料的一种"@zh .
```

---

## 三、SKOS术语与IFC标准的映射

### 3.1 IFC 4 ADD1 类映射

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

# === 结构构件IFC映射 ===
con-skos:Beam skos:exactMatch ifc:IfcBeam ;
    skos:note "梁概念与IFC IfcBeam类精确对应"@zh .

con-skos:Column skos:exactMatch ifc:IfcColumn ;
    skos:note "柱概念与IFC IfcColumn类精确对应"@zh .

con-skos:Slab skos:exactMatch ifc:IfcSlab ;
    skos:note "板概念与IFC IfcSlab类精确对应"@zh .

con-skos:Wall skos:exactMatch ifc:IfcWall ;
    skos:note "墙概念与IFC IfcWall类精确对应"@zh .

con-skos:ShearWall skos:closeMatch ifc:IfcWall ;
    skos:note "剪力墙是IFC IfcWall的一种特殊类型，可通过IfcWallType区分"@zh .

con-skos:Foundation skos:exactMatch ifc:IfcFooting ;
    skos:note "基础概念与IFC IfcFooting类精确对应"@zh .

# === 建筑构件IFC映射 ===
con-skos:Door skos:exactMatch ifc:IfcDoor ;
    skos:note "门概念与IFC IfcDoor类精确对应"@zh .

con-skos:Window skos:exactMatch ifc:IfcWindow ;
    skos:note "窗概念与IFC IfcWindow类精确对应"@zh .

con-skos:Stairs skos:exactMatch ifc:IfcStair ;
    skos:note "楼梯概念与IFC IfcStair类精确对应"@zh .

con-skos:Ceiling skos:exactMatch ifc:IfcCovering ;
    skos:note "吊顶概念与IFC IfcCovering类相近（IfcCovering涵盖吊顶、屋顶覆盖等）"@zh .

con-skos:Roof skos:exactMatch ifc:IfcRoof ;
    skos:note "屋顶概念与IFC IfcRoof类精确对应"@zh .

# === 材料IFC映射 ===
con-skos:Concrete skos:closeMatch ifc:IfcMaterial ;
    skos:note "混凝土概念与IFC IfcMaterial类相近，需要通过IfcMaterialProperties定义强度等属性"@zh .

con-skos:Rebar skos:closeMatch ifc:IfcMaterial ;
    skos:note "钢筋概念与IFC IfcMaterial类相近，需要通过IfcMaterialProperties定义强度等属性"@zh .

# === 空间IFC映射 ===
con-skos:Building skos:exactMatch ifc:IfcBuilding ;
    skos:note "建筑概念与IFC IfcBuilding类精确对应"@zh .

con-skos:Room skos:exactMatch ifc:IfcSpace ;
    skos:note "房间概念与IFC IfcSpace类精确对应"@zh .

# === 文档IFC映射 ===
con-skos:Drawing skos:exactMatch ifc:IfcDocumentInformation ;
    skos:note "图纸概念与IFC IfcDocumentInformation类精确对应"@zh .

con-skos:BIMModel skos:exactMatch ifc:IfcProject ;
    skos:note "BIM模型概念与IFC IfcProject类精确对应"@zh .
```

### 3.2 IFC属性映射

```turtle
# === 几何属性IFC映射 ===
con:hasLength skos:relatedMatch ifc:IfcQuantityLength ;
    skos:note "长度属性与IFC IfcQuantityLength属性对应"@zh .

con:hasWidth skos:relatedMatch ifc:IfcQuantityLength ;
    skos:note "宽度属性与IFC IfcQuantityLength属性对应"@zh .

con:hasHeight skos:relatedMatch ifc:IfcQuantityLength ;
    skos:note "高度属性与IFC IfcQuantityLength属性对应"@zh .

con:hasThickness skos:relatedMatch ifc:IfcQuantityLength ;
    skos:note "厚度属性与IFC IfcQuantityLength属性对应"@zh .

con:hasArea skos:relatedMatch ifc:IfcQuantityArea ;
    skos:note "面积属性与IFC IfcQuantityArea属性对应"@zh .

con:hasVolume skos:relatedMatch ifc:IfcQuantityVolume ;
    skos:note "体积属性与IFC IfcQuantityVolume属性对应"@zh .

con:hasWeight skos:relatedMatch ifc:IfcQuantityWeight ;
    skos:note "重量属性与IFC IfcQuantityWeight属性对应"@zh .

# === 位置属性IFC映射 ===
con:hasX skos:relatedMatch ifc:IfcCartesianPoint ;
    skos:note "X坐标与IFC IfcCartesianPoint的X坐标对应"@zh .

con:hasY skos:relatedMatch ifc:IfcCartesianPoint ;
    skos:note "Y坐标与IFC IfcCartesianPoint的Y坐标对应"@zh .

con:hasZ skos:relatedMatch ifc:IfcCartesianPoint ;
    skos:note "Z坐标与IFC IfcCartesianPoint的Z坐标对应"@zh .
```

### 3.3 IFC关系类型映射

```turtle
# === 空间关系IFC映射 ===
con:contains skos:exactMatch ifc:IfcRelContainedInSpatialStructure ;
    skos:note "包含关系与IFC IfcRelContainedInSpatialStructure对应"@zh .

con:locatedIn skos:exactMatch ifc:IfcRelContainedInSpatialStructure ;
    skos:note "位于关系是包含关系的逆关系"@zh .

# === 组成关系IFC映射 ===
con:aggregates skos:exactMatch ifc:IfcRelAggregates ;
    skos:note "聚合关系与IFC IfcRelAggregates对应"@zh .

con:partOf skos:exactMatch ifc:IfcRelAggregates ;
    skos:note "组成部分关系是聚合关系的逆关系"@zh .

# === 连接关系IFC映射 ===
con:connectedTo skos:exactMatch ifc:IfcRelConnects ;
    skos:note "连接关系与IFC IfcRelConnects系列对应"@zh .

# === 属性定义关系IFC映射 ===
con:hasPropertySet skos:exactMatch ifc:IfcRelDefinesByProperties ;
    skos:note "属性集关系与IFC IfcRelDefinesByProperties对应"@zh .

# === 类型定义关系IFC映射 ===
con:hasType skos:exactMatch ifc:IfcRelDefinesByType ;
    skos:note "类型定义关系与IFC IfcRelDefinesByType对应"@zh .
```

---

## 四、SKOS术语之间的相关关系扩展

### 4.1 构件-材料关联关系

```turtle
# === 构件与材料的关联 ===
con-skos:Beam skos:relatedMatch con-skos:Concrete ;
    skos:note "梁通常由混凝土制成（钢筋混凝土梁）"@zh ;
    con:relationType "madeOf" .

con-skos:Beam skos:relatedMatch con-skos:Rebar ;
    skos:note "梁需要配置钢筋（钢筋混凝土梁）"@zh ;
    con:relationType "hasRebar" .

con-skos:Column skos:relatedMatch con-skos:Concrete ;
    skos:note "柱通常由混凝土制成（钢筋混凝土柱）"@zh ;
    con:relationType "madeOf" .

con-skos:Column skos:relatedMatch con-skos:Rebar ;
    skos:note "柱需要配置钢筋（钢筋混凝土柱）"@zh ;
    con:relationType "hasRebar" .

con-skos:Slab skos:relatedMatch con-skos:Concrete ;
    skos:note "板通常由混凝土制成（钢筋混凝土板）"@zh ;
    con:relationType "madeOf" .

con-skos:Slab skos:relatedMatch con-skos:Rebar ;
    skos:note "板需要配置钢筋（钢筋混凝土板）"@zh ;
    con:relationType "hasRebar" .

con-skos:ShearWall skos:relatedMatch con-skos:Concrete ;
    skos:note "剪力墙通常由混凝土制成（钢筋混凝土剪力墙）"@zh ;
    con:relationType "madeOf" .

con-skos:ShearWall skos:relatedMatch con-skos:Rebar ;
    skos:note "剪力墙需要配置钢筋（钢筋混凝土剪力墙）"@zh ;
    con:relationType "hasRebar" .

con-skos:Foundation skos:relatedMatch con-skos:Concrete ;
    skos:note "基础通常由混凝土制成（钢筋混凝土基础）"@zh ;
    con:relationType "madeOf" .
```

### 4.2 构件-构件装配关系

```turtle
# === 构件之间的装配关系 ===
con-skos:Beam skos:relatedMatch con-skos:Column ;
    skos:note "梁通常连接到柱上（梁柱节点）"@zh ;
    con:relationType "connectsTo" .

con-skos:MainBeam skos:relatedMatch con-skos:SecondaryBeam ;
    skos:note "主梁支撑次梁"@zh ;
    con:relationType "supports" .

con-skos:Column skos:relatedMatch con-skos:Foundation ;
    skos:note "柱通常坐落在基础上"@zh ;
    con:relationType "supportedBy" .

con-skos:Slab skos:relatedMatch con-skos:Beam ;
    skos:note "板通常支撑在梁上"@zh ;
    con:relationType "supportedBy" .

con-skos:Slab skos:relatedMatch con-skos:Column ;
    skos:note "板也可以直接支撑在柱上（无梁楼盖）"@zh ;
    con:relationType "supportedBy" .

con-skos:Door skos:relatedMatch con-skos:Wall ;
    skos:note "门通常安装在墙体上"@zh ;
    con:relationType "installedIn" .

con-skos:Window skos:relatedMatch con-skos:Wall ;
    skos:note "窗通常安装在墙体上"@zh ;
    con:relationType "installedIn" .

con-skos:Stairs skos:relatedMatch con-skos:Slab ;
    skos:note "楼梯通常连接楼板"@zh ;
    con:relationType "connectsTo" .
```

### 4.3 材料-材料配比关系

```turtle
# === 混凝土配比关系 ===
con-skos:Concrete skos:relatedMatch con-skos:Cement ;
    skos:note "混凝土包含水泥"@zh ;
    con:relationType "contains" .

con-skos:Concrete skos:relatedMatch con-skos:Sand ;
    skos:note "混凝土包含砂"@zh ;
    con:relationType "contains" .

con-skos:Concrete skos:relatedMatch con-skos:Stone ;
    skos:note "混凝土包含石子"@zh ;
    con:relationType "contains" .

con-skos:Concrete skos:relatedMatch con-skos:Water ;
    skos:note "混凝土包含水"@zh ;
    con:relationType "contains" .

# === 砂浆配比关系 ===
con-skos:Mortar skos:relatedMatch con-skos:Cement ;
    skos:note "砂浆包含水泥"@zh ;
    con:relationType "contains" .

con-skos:Mortar skos:relatedMatch con-skos:Sand ;
    skos:note "砂浆包含砂"@zh ;
    con:relationType "contains" .
```

### 4.4 规范-材料适用性关系

```turtle
# === 规范与材料的适用性 ===
con-skos:GB50010 skos:relatedMatch con-skos:Concrete ;
    skos:note "GB50010适用于混凝土结构设计"@zh ;
    con:relationType "applicableTo" .

con-skos:GB50010 skos:relatedMatch con-skos:Rebar ;
    skos:note "GB50010适用于钢筋混凝土结构设计"@zh ;
    con:relationType "applicableTo" .

con-skos:GB50016 skos:relatedMatch con-skos:ThermalInsulation ;
    skos:note "GB50016包含对保温材料的防火要求"@zh ;
    con:relationType "regulates" .

con-skos:GB50084 skos:relatedMatch con-skos:FireProtectionEquipment ;
    skos:note "GB50084适用于喷淋系统等消防设备"@zh ;
    con:relationType "applicableTo" .

con-skos:JGJ130 skos:relatedMatch con-skos:Steel ;
    skos:note "JGJ130适用于钢管脚手架"@zh ;
    con:relationType "applicableTo" .

con-skos:JGJ138 skos:relatedMatch con-skos:CompositeColumn ;
    skos:note "JGJ138适用于组合结构设计"@zh ;
    con:relationType "applicableTo" .

con-skos:JGJ55 skos:relatedMatch con-skos:Concrete ;
    skos:note "JGJ55适用于混凝土配合比设计"@zh ;
    con:relationType "applicableTo" .

# === 国际标准与材料的适用性 ===
con-skos:EN206 skos:relatedMatch con-skos:Concrete ;
    skos:note "EN206适用于欧洲混凝土标准"@zh ;
    con:relationType "specifies" .

con-skos:EN1992 skos:relatedMatch con-skos:Concrete ;
    skos:note "EN1992适用于欧洲混凝土结构设计规范"@zh ;
    con:relationType "applicableTo" .

con-skos:EN1998 skos:relatedMatch con-skos:ShearWall ;
    skos:note "EN1998适用于欧洲抗震设计规范"@zh ;
    con:relationType "applicableTo" .

con-skos:ASTMC150 skos:relatedMatch con-skos:Cement ;
    skos:note "ASTM C150适用于波特兰水泥标准"@zh ;
    con:relationType "specifies" .

con-skos:ASTMC39 skos:relatedMatch con-skos:Concrete ;
    skos:note "ASTM C39适用于混凝土抗压强度测试"@zh ;
    con:relationType "specifies" .
```

---

## 五、映射关系元数据

### 5.1 映射置信度

| 置信度 | 说明 | 适用场景 |
|---------|------|---------|
| **高** | 概念完全相同或对应关系明确 | exactMatch |
| **中** | 概念相似但在某些方面不同 | closeMatch |
| **低** | 概念相关但无直接对应关系 | relatedMatch |

### 5.2 映射验证规则

```turtle
# === 映射一致性规则 ===

# 规则1: exactMatch必须对称
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

ASK {
  ?x skos:exactMatch ?y .
  FILTER NOT EXISTS {
    ?y skos:exactMatch ?x .
  }
}

# 规则2: exactMatch具有传递性
ASK {
  ?x skos:exactMatch ?y .
  ?y skos:exactMatch ?z .
  FILTER NOT EXISTS {
    ?x skos:exactMatch ?z .
  }
}

# 规则3: broadMatch与narrowMatch互逆
ASK {
  ?x skos:broadMatch ?y .
  FILTER NOT EXISTS {
    ?y skos:narrowMatch ?x .
  }
}

# 规则4: relatedMatch对称
ASK {
  ?x skos:relatedMatch ?y .
  FILTER NOT EXISTS {
    ?y skos:relatedMatch ?x .
  }
}

# 规则5: SKOS术语与本体类的映射验证
PREFIX con: <http://construction.org/ontology#>
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

# 验证所有exactMatch映射都有效
SELECT ?skosTerm ?owlClass
WHERE {
  ?skosTerm skos:exactMatch ?owlClass .
  ?skosTerm a skos:Concept .
  ?owlClass a owl:Class .
}
```

---

## 六、映射查询示例

### 6.1 查询某术语的本体映射

```sparql
# 查询梁术语的所有本体映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?mappingType ?mappedTo
WHERE {
  con-skos:Beam ?mappingType ?mappedTo .
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch, skos:relatedMatch))
}
```

### 6.2 查询某构件对应的材料

```sparql
# 查询梁相关的材料术语
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?material ?relationType
WHERE {
  con-skos:Beam skos:relatedMatch ?material .
  ?material skos:note ?note .
  OPTIONAL {
    ?material con:relationType ?relationType .
  }
}
```

### 6.3 查询某术语的IFC映射

```sparql
# 查询柱术语的IFC映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?mappingType ?ifcClass ?note
WHERE {
  con-skos:Column ?mappingType ?ifcClass .
  ?ifcClass skos:note ?note .
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))
}
```

---

## 七、映射维护指南

### 7.1 新增映射流程

1. **确定映射类型**: 选择exactMatch/closeMatch/broadMatch/narrowMatch/relatedMatch
2. **验证映射正确性**: 确保源术语和目标概念确实对应
3. **添加映射元数据**: 添加note说明映射理由
4. **验证对称性/传递性**: 根据映射类型验证规则
5. **更新文档版本**: 记录映射更新日志

### 7.2 映射冲突解决

当发现映射冲突时：

1. **优先级规则**:
   - exactMatch > closeMatch > relatedMatch
   - 本体映射 > IFC映射 > SKOS术语间映射

2. **冲突类型**:
   - **多重映射**: 一个术语映射到多个目标 → 选择最精确的映射
   - **循环映射**: A→B→C→A → 拆分为独立映射
   - **不一致映射**: 不同来源给出不同映射 → 选择置信度最高的

3. **冲突记录**:
   - 在映射元数据中标注冲突
   - 说明冲突原因和解决依据
   - 记录决策人和决策时间

---

## 八、映射统计

### 8.1 映射数量统计

| 映射类型 | 本体类 | IFC类 | SKOS术语 | 总计 |
|---------|--------|--------|---------|------|
| exactMatch | 30+ | 15+ | 10+ | 55+ |
| closeMatch | 10+ | 5+ | 5+ | 20+ |
| broadMatch | 5+ | 0+ | 0+ | 5+ |
| narrowMatch | 5+ | 0+ | 0+ | 5+ |
| relatedMatch | 30+ | 0+ | 40+ | 70+ |
| **总计** | **80+** | **20+** | **55+** | **155+** |

### 8.2 覆盖率统计

| 类别 | 术语总数 | 已映射 | 覆盖率 |
|------|---------|--------|--------|
| 结构构件 | 50+ | 30+ | 60% |
| 建筑构件 | 40+ | 25+ | 62.5% |
| 材料术语 | 60+ | 35+ | 58.3% |
| 规范标准 | 40+ | 15+ | 37.5% |
| **总体** | **190+** | **105+** | **55.3%** |

---

**版本历史**:
- v1.0 (2026-03-13): 初始术语映射关系，包含155+条映射关系，覆盖率55.3%

**下一步**:
- 完善SKOS术语与本体类的映射（目标覆盖率80%）
- 补充IFC属性和关系映射
- 扩展规范-材料适用性关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-13 01:30
