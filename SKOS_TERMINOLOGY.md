# 📚 建筑工程SKOS术语体系

**版本**: v1.0
**创建日期**: 2026-03-12
**本体**: 建筑工程知识底座
**SKOS版本**: SKOS 1.1 (W3C Recommendation)

---

## 一、SKOS术语体系概述

### 1.1 命名空间

| 前缀 | URI | 说明 |
|------|-----|------|
| `con-skos` | `http://construction.org/skos/` | 建筑工程SKOS术语 |
| `skos` | `http://www.w3.org/2004/02/skos/core#` | SKOS核心命名空间 |
| `dct` | `http://purl.org/dc/terms/` | Dublin Core术语 |
| `rdfs` | `http://www.w3.org/2000/01/rdf-schema#` | RDFS术语 |

### 1.2 顶层概念方案

```turtle
@prefix con-skos: <http://construction.org/skos/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

# 主概念方案
con-skos:ConstructionTerminology a skos:ConceptScheme ;
    skos:prefLabel "建筑工程术语体系"@zh ;
    skos:prefLabel "Construction Terminology"@en ;
    dct:title "Construction Engineering Terminology" ;
    dct:description "建筑工程领域标准化术语体系，涵盖建筑、结构、机电、材料、规范等领域"@zh ;
    dct:creator "建筑工程知识底座项目" ;
    dct:created "2026-03-12"^^xsd:date ;
    dct:modified "2026-03-12"^^xsd:date ;
    skos:hasTopConcept con-skos:Building ;
    skos:hasTopConcept con-skos:Structural ;
    skos:hasTopConcept con-skos:Material ;
    skos:hasTopConcept con-skos:Equipment ;
    skos:hasTopConcept con-skos:Standard ;
    skos:hasTopConcept con-skos:Process ;
    skos:hasTopConcept con-skos:Quality ;
    skos:hasTopConcept con-skos:Safety .
```

---

## 二、顶层概念

### 2.1 建筑概念 (Building)

```turtle
# 顶层概念：建筑
con-skos:Building a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "建筑"@zh ;
    skos:prefLabel "Building"@en ;
    skos:altLabel "建筑物"@zh ;
    skos:definition "为人类活动提供空间的构筑物"@zh ;
    skos:scopeNote "包含住宅、商业、工业等各类建筑"@zh ;
    skos:narrower con-skos:ResidentialBuilding ;
    skos:narrower con-skos:CommercialBuilding ;
    skos:narrower con-skos:IndustrialBuilding ;
    skos:narrower con-skos:PublicBuilding ;
    skos:topConceptOf con-skos:ConstructionTerminology .

# 居住建筑
con-skos:ResidentialBuilding a skos:Concept ;
    skos:prefLabel "居住建筑"@zh ;
    skos:prefLabel "Residential Building"@en ;
    skos:altLabel "住宅"@zh ;
    skos:broader con-skos:Building ;
    skos:narrower con-skos:ApartmentBuilding ;
    skos:narrower con-skos:Villa ;
    skos:narrower con-skos:Dormitory .

# 商业建筑
con-skos:CommercialBuilding a skos:Concept ;
    skos:prefLabel "商业建筑"@zh ;
    skos:prefLabel "Commercial Building"@en ;
    skos:broader con-skos:Building ;
    skos:narrower con-skos:OfficeBuilding ;
    skos:narrower con-skos:ShoppingMall ;
    skos:narrower con-skos:Hotel .

# 工业建筑
con-skos:IndustrialBuilding a skos:Concept ;
    skos:prefLabel "工业建筑"@zh ;
    skos:prefLabel "Industrial Building"@en ;
    skos:broader con-skos:Building ;
    skos:narrower con-skos:FactoryBuilding ;
    skos:narrower con-skos:WarehouseBuilding .

# 公共建筑
con-skos:PublicBuilding a skos:Concept ;
    skos:prefLabel "公共建筑"@zh ;
    skos:prefLabel "Public Building"@en ;
    skos:broader con-skos:Building ;
    skos:narrower con-skos:EducationalBuilding ;
    skos:narrower con-skos:MedicalBuilding ;
    skos:narrower con-skos:CulturalBuilding ;
    skos:narrower con-skos:SportsBuilding ;
    skos:narrower con-skos:TransportBuilding .

# 教育建筑
con-skos:EducationalBuilding a skos:Concept ;
    skos:prefLabel "教育建筑"@zh ;
    skos:prefLabel "Educational Building"@en ;
    skos:altLabel "学校"@zh ;
    skos:definition "用于教育和培训的建筑"@zh ;
    skos:definition "Buildings used for education and training"@en ;
    skos:broader con-skos:PublicBuilding ;
    skos:narrower con-skos:PrimarySchool ;
    skos:narrower con-skos:MiddleSchool ;
    skos:narrower con-skos:HighSchool ;
    skos:narrower con-skos:University ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcBuilding> .

# 医疗建筑
con-skos:MedicalBuilding a skos:Concept ;
    skos:prefLabel "医疗建筑"@zh ;
    skos:prefLabel "Medical Building"@en ;
    skos:altLabel "医院"@zh ;
    skos:definition "用于医疗保健的建筑"@zh ;
    skos:definition "Buildings used for healthcare"@en ;
    skos:broader con-skos:PublicBuilding ;
    skos:narrower con-skos:GeneralHospital ;
    skos:narrower con-skos:SpecializedHospital ;
    skos:narrower con-skos:Clinic ;
    skos:narrower con-skos:NursingHome .

# 文化建筑
con-skos:CulturalBuilding a skos:Concept ;
    skos:prefLabel "文化建筑"@zh ;
    skos:prefLabel "Cultural Building"@en ;
    skos:definition "用于文化活动和文化展示的建筑"@zh ;
    skos:definition "Buildings used for cultural activities and displays"@en ;
    skos:broader con-skos:PublicBuilding ;
    skos:narrower con-skos:Museum ;
    skos:narrower con-skos:Library ;
    skos:narrower con-skos:ArtGallery ;
    skos:narrower con-skos:Theater .

# 体育建筑
con-skos:SportsBuilding a skos:Concept ;
    skos:prefLabel "体育建筑"@zh ;
    skos:prefLabel "Sports Building"@en ;
    skos:altLabel "体育场"@zh ;
    skos:definition "用于体育活动和竞赛的建筑"@zh ;
    skos:definition "Buildings used for sports activities and competitions"@en ;
    skos:broader con-skos:PublicBuilding ;
    skos:narrower con-skos:Stadium ;
    skos:narrower con-skos:Gymnasium ;
    skos:narrower con-skos:SwimmingPool .

# 交通建筑
con-skos:TransportBuilding a skos:Concept ;
    skos:prefLabel "交通建筑"@zh ;
    skos:prefLabel "Transport Building"@en ;
    skos:definition "用于交通运输服务的建筑"@zh ;
    skos:definition "Buildings used for transportation services"@en ;
    skos:broader con-skos:PublicBuilding ;
    skos:narrower con-skos:Airport ;
    skos:narrower con-skos:RailwayStation ;
    skos:narrower con-skos:BusTerminal ;
    skos:narrower con-skos:SubwayStation .

# ===========================================
# 建筑构件（Building Elements）
# ===========================================

# 顶层概念：建筑构件
con-skos:BuildingElement a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "建筑构件"@zh ;
    skos:prefLabel "Building Element"@en ;
    skos:altLabel "构件"@zh ;
    skos:definition "组成建筑的基本单元"@zh ;
    skos:definition "Basic units composing a building"@en ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:StructuralElement ;
    skos:narrower con-skos:ArchitecturalElement ;
    skos:narrower con-skos:EnvelopeElement ;
    skos:narrower con-skos:InteriorElement .

# 建筑构件（非结构）
con-skos:ArchitecturalElement a skos:Concept ;
    skos:prefLabel "建筑构件"@zh ;
    skos:prefLabel "Architectural Element"@en ;
    skos:altLabel "装修构件"@zh ;
    skos:broader con-skos:BuildingElement ;
    skos:narrower con-skos:Door ;
    skos:narrower con-skos:Window ;
    skos:narrower con-skos:Stairs ;
    skos:narrower con-skos:Railing ;
    skos:narrower con-skos:Ceiling .

# 围护构件
con-skos:EnvelopeElement a skos:Concept ;
    skos:prefLabel "围护构件"@zh ;
    skos:prefLabel "Envelope Element"@en ;
    skos:definition "构成建筑外围护的构件"@zh ;
    skos:definition "Elements forming the building envelope"@en ;
    skos:broader con-skos:BuildingElement ;
    skos:narrower con-skos:Roof ;
    skos:narrower con-skos:ExteriorWall ;
    skos:narrower con-skos:CurtainWall ;
    skos:narrower con-skos:FoundationWall .

# 内部构件
con-skos:InteriorElement a skos:Concept ;
    skos:prefLabel "内部构件"@zh ;
    skos:prefLabel "Interior Element"@en ;
    skos:definition "建筑内部的装修和分隔构件"@zh ;
    skos:definition "Interior finishing and partitioning elements"@en ;
    skos:broader con-skos:BuildingElement ;
    skos:narrower con-skos:PartitionWall ;
    skos:narrower con-skos:FloorFinish ;
    skos:narrower con-skos:WallFinish ;
    skos:narrower con-skos:BathroomFixture .

# 门
con-skos:Door a skos:Concept ;
    skos:prefLabel "门"@zh ;
    skos:prefLabel "Door"@en ;
    skos:definition "供人和物体通过的开闭装置"@zh ;
    skos:definition "Openable device for people and objects to pass through"@en ;
    skos:broader con-skos:ArchitecturalElement ;
    skos:narrower con-skos:WoodenDoor ;
    skos:narrower con-skos:MetalDoor ;
    skos:narrower con-skos:GlassDoor ;
    skos:narrower con-skos:FireDoor ;
    skos:narrower con-skos:AutomaticDoor ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcDoor> .

# 窗
con-skos:Window a skos:Concept ;
    skos:prefLabel "窗"@zh ;
    skos:prefLabel "Window"@en ;
    skos:definition "用于采光和通风的可开闭装置"@zh ;
    skos:definition "Openable device for lighting and ventilation"@en ;
    skos:broader con-skos:ArchitecturalElement ;
    skos:narrower con-skos:CasementWindow ;
    skos:narrower con-skos:SlidingWindow ;
    skos:narrower con-skos:FixedWindow ;
    skos:narrower con-skos:DoubleGlazedWindow ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcWindow> .

# 楼梯
con-skos:Stairs a skos:Concept ;
    skos:prefLabel "楼梯"@zh ;
    skos:prefLabel "Stairs"@en ;
    skos:altLabel "楼梯间"@zh ;
    skos:definition "连接不同楼层的垂直交通构件"@zh ;
    skos:definition "Vertical access element connecting different floors"@en ;
    skos:broader con-skos:ArchitecturalElement ;
    skos:narrower con-skos:ConcreteStairs ;
    skos:narrower con-skos:SteelStairs ;
    skos:narrower con-skos:WoodenStairs ;
    skos:narrower con-skos:Escalator ;
    skos:narrower con-skos:Elevator ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcStair> .

# 栏杆
con-skos:Railing a skos:Concept ;
    skos:prefLabel "栏杆"@zh ;
    skos:prefLabel "Railing"@en ;
    skos:altLabel "扶手"@zh ;
    skos:definition "沿楼梯、阳台、平台等边缘设置的防护构件"@zh ;
    skos:definition "Protective element along edges of stairs, balconies, platforms"@en ;
    skos:broader con-skos:ArchitecturalElement ;
    skos:narrower con-skos:GlassRailing ;
    skos:narrower con-skos:MetalRailing ;
    skos:narrower con-skos:WoodenRailing .

# 吊顶
con-skos:Ceiling a skos:Concept ;
    skos:prefLabel "吊顶"@zh ;
    skos:prefLabel "Ceiling"@en ;
    skos:altLabel "顶棚"@zh ;
    skos:definition "位于结构板下方的装饰构件"@zh ;
    skos:definition "Decorative element below the structural slab"@en ;
    skos:broader con-skos:ArchitecturalElement ;
    skos:narrower con-skos:SuspendedCeiling ;
    skos:narrower con-skos:ExposedCeiling ;
    skos:narrower con-skos:AcousticCeiling ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcCeiling> .

# 屋顶
con-skos:Roof a skos:Concept ;
    skos:prefLabel "屋顶"@zh ;
    skos:prefLabel "Roof"@en ;
    skos:altLabel "屋面"@zh ;
    skos:definition "建筑顶部的围护构件"@zh ;
    skos:definition "Topmost envelope element of a building"@en ;
    skos:broader con-skos:EnvelopeElement ;
    skos:narrower con-skos:FlatRoof ;
    skos:narrower con-skos:PitchedRoof ;
    skos:narrower con-skos:GreenRoof ;
    skos:narrower con-skos:MetalRoof ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcRoof> .

# 外墙
con-skos:ExteriorWall a skos:Concept ;
    skos:prefLabel "外墙"@zh ;
    skos:prefLabel "Exterior Wall"@en ;
    skos:altLabel "外围护墙"@zh ;
    skos:definition "建筑外围的承重或围护墙体"@zh ;
    skos:definition "Load-bearing or enclosure wall on the building exterior"@en ;
    skos:broader con-skos:EnvelopeElement ;
    skos:narrower con-skos:LoadBearingWall ;
    skos:narrower con-skos:CurtainWall ;
    skos:narrower con-skos:MasonryExteriorWall ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcWall> .

# 幕墙
con-skos:CurtainWall a skos:Concept ;
    skos:prefLabel "幕墙"@zh ;
    skos:prefLabel "Curtain Wall"@en ;
    skos:definition "不承担主体结构荷载的建筑外墙"@zh ;
    skos:definition "Non-load-bearing exterior wall of a building"@en ;
    skos:broader con-skos:EnvelopeElement ;
    skos:narrower con-skos:GlassCurtainWall ;
    skos:narrower con-skos:AluminumCurtainWall ;
    skos:narrower con-skos:StoneCurtainWall .

# 基础墙
con-skos:FoundationWall a skos:Concept ;
    skos:prefLabel "基础墙"@zh ;
    skos:prefLabel "Foundation Wall"@en ;
    skos:altLabel "挡土墙"@zh ;
    skos:definition "承受土压力和上部结构荷载的墙体"@zh ;
    skos:definition "Wall bearing earth pressure and superstructure loads"@en ;
    skos:broader con-skos:EnvelopeElement ;
    skos:narrower con-skos:ConcreteFoundationWall ;
    skos:narrower con-skos:MasonryFoundationWall .

# 分隔墙
con-skos:PartitionWall a skos:Concept ;
    skos:prefLabel "分隔墙"@zh ;
    skos:prefLabel "Partition Wall"@en ;
    skos:altLabel "隔墙"@zh ;
    skos:definition "用于室内空间分隔的非承重墙体"@zh ;
    skos:definition "Non-load-bearing wall for interior space division"@en ;
    skos:broader con-skos:InteriorElement ;
    skos:narrower con-skos:DrywallPartition ;
    skos:narrower con-skos:GlassPartition ;
    skos:narrower con-skos:MovablePartition .

# 地面饰面
con-skos:FloorFinish a skos:Concept ;
    skos:prefLabel "地面饰面"@zh ;
    skos:prefLabel "Floor Finish"@en ;
    skos:altLabel "地板"@zh ;
    skos:definition "地面表面的装饰层"@zh ;
    skos:definition "Decorative layer on the floor surface"@en ;
    skos:broader con-skos:InteriorElement ;
    skos:narrower con-skos:TileFlooring ;
    skos:narrower con-skos:WoodFlooring ;
    skos:narrower con-skos:Carpet ;
    skos:narrower con-skos:VinylFlooring .

# 墙面饰面
con-skos:WallFinish a skos:Concept ;
    skos:prefLabel "墙面饰面"@zh ;
    skos:prefLabel "Wall Finish"@en ;
    skos:altLabel "墙面装修"@zh ;
    skos:definition "墙表面的装饰层"@zh ;
    skos:definition "Decorative layer on wall surface"@en ;
    skos:broader con-skos:InteriorElement ;
    skos:narrower con-skos:Paint ;
    skos:narrower con-skos:Wallpaper ;
    skos:narrower con-skos:TileFinish ;
    skos:narrower con-skos:StoneCladding .

# 卫生洁具
con-skos:BathroomFixture a skos:Concept ;
    skos:prefLabel "卫生洁具"@zh ;
    skos:prefLabel "Bathroom Fixture"@en ;
    skos:definition "卫生间内的固定设备"@zh ;
    skos:definition "Fixed equipment in bathrooms"@en ;
    skos:broader con-skos:InteriorElement ;
    skos:narrower con-skos:Toilet ;
    skos:narrower con-skos:Washbasin ;
    skos:narrower con-skos:Bathtub ;
    skos:narrower con-skos:Shower ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcSanitaryTerminal> .
```

### 2.2 结构概念 (Structural)

```turtle
# 顶层概念：结构
con-skos:Structural a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "结构"@zh ;
    skos:prefLabel "Structure"@en ;
    skos:definition "承受和传递荷载的建筑构件体系"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:StructuralElement ;
    skos:narrower con-skos:StructuralSystem ;
    skos:narrower con-skos:StructuralMaterial .

# 结构构件
con-skos:StructuralElement a skos:Concept ;
    skos:prefLabel "结构构件"@zh ;
    skos:prefLabel "Structural Element"@en ;
    skos:altLabel "构件"@zh ;
    skos:definition "承受和传递荷载的建筑构件"@zh ;
    skos:definition "Building elements that bear and transfer loads"@en ;
    skos:broader con-skos:Structural ;
    skos:narrower con-skos:Beam ;
    skos:narrower con-skos:Column ;
    skos:narrower con-skos:Slab ;
    skos:narrower con-skos:Wall ;
    skos:narrower con-skos:Foundation ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcStructuralMember> .

# ===========================================
# 构件术语详情（Component Terminology Details）
# ===========================================

# 梁
con-skos:Beam a skos:Concept ;
    skos:prefLabel "梁"@zh ;
    skos:prefLabel "Beam"@en ;
    skos:altLabel "横梁"@zh ;
    skos:altLabel "Girder"@en ;
    skos:definition "水平放置，主要承受弯矩和剪力的线性构件"@zh ;
    skos:definition "Linear element placed horizontally, primarily bearing bending and shear"@en ;
    skos:broader con-skos:StructuralElement ;
    skos:narrower con-skos:MainBeam ;
    skos:narrower con-skos:SecondaryBeam ;
    skos:narrower con-skos:CantileverBeam ;
    skos:narrower con-skos:ContinuousBeam ;
    skos:narrower con-skos:TransferBeam ;
    skos:related con-skos:Column ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcBeam> .

# 主梁
con-skos:MainBeam a skos:Concept ;
    skos:prefLabel "主梁"@zh ;
    skos:prefLabel "Main Beam"@en ;
    skos:definition "直接支撑于柱或墙上的梁"@zh ;
    skos:definition "Beam directly supported by columns or walls"@en ;
    skos:broader con-skos:Beam .

# 次梁
con-skos:SecondaryBeam a skos:Concept ;
    skos:prefLabel "次梁"@zh ;
    skos:prefLabel "Secondary Beam"@en ;
    skos:altLabel "小梁"@zh ;
    skos:definition "支撑于主梁上的梁"@zh ;
    skos:definition "Beam supported by main beams"@en ;
    skos:broader con-skos:Beam .

# 悬挑梁
con-skos:CantileverBeam a skos:Concept ;
    skos:prefLabel "悬挑梁"@zh ;
    skos:prefLabel "Cantilever Beam"@en ;
    skos:altLabel "悬臂梁"@zh ;
    skos:definition "一端固定、另一端自由的梁"@zh ;
    skos:definition "Beam fixed at one end and free at the other"@en ;
    skos:broader con-skos:Beam .

# 连续梁
con-skos:ContinuousBeam a skos:Concept ;
    skos:prefLabel "连续梁"@zh ;
    skos:prefLabel "Continuous Beam"@en ;
    skos:definition "跨越两个或以上支座且连续的梁"@zh ;
    skos:definition "Beam that spans two or more supports continuously"@en ;
    skos:broader con-skos:Beam .

# 转换梁
con-skos:TransferBeam a skos:Concept ;
    skos:prefLabel "转换梁"@zh ;
    skos:prefLabel "Transfer Beam"@en ;
    skos:definition "用于上下结构转换的梁"@zh ;
    skos:definition "Beam used for structural transition between floors"@en ;
    skos:broader con-skos:Beam .

# 柱
con-skos:Column a skos:Concept ;
    skos:prefLabel "柱"@zh ;
    skos:prefLabel "Column"@en ;
    skos:altLabel "柱子"@zh ;
    skos:definition "竖直放置，主要承受轴向压力的线性构件"@zh ;
    skos:definition "Linear element placed vertically, primarily bearing axial compression"@en ;
    skos:broader con-skos:StructuralElement ;
    skos:narrower con-skos:RectangularColumn ;
    skos:narrower con-skos:CircularColumn ;
    skos:narrower con-skos:LColumn ;
    skos:narrower con-skos:TColumn ;
    skos:narrower con-skos:CrossColumn ;
    skos:narrower con-skos:CompositeColumn ;
    skos:related con-skos:Beam ;
    skos:related con-skos:Slab ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcColumn> .

# 矩形柱
con-skos:RectangularColumn a skos:Concept ;
    skos:prefLabel "矩形柱"@zh ;
    skos:prefLabel "Rectangular Column"@en ;
    skos:definition "截面为矩形的柱"@zh ;
    skos:definition "Column with rectangular cross-section"@en ;
    skos:broader con-skos:Column .

# 圆形柱
con-skos:CircularColumn a skos:Concept ;
    skos:prefLabel "圆形柱"@zh ;
    skos:prefLabel "Circular Column"@en ;
    skos:altLabel "圆柱"@zh ;
    skos:definition "截面为圆形的柱"@zh ;
    skos:definition "Column with circular cross-section"@en ;
    skos:broader con-skos:Column .

# L形柱
con-skos:LColumn a skos:Concept ;
    skos:prefLabel "L形柱"@zh ;
    skos:prefLabel "L-Column"@en ;
    skos:definition "截面为L形的柱"@zh ;
    skos:definition "Column with L-shaped cross-section"@en ;
    skos:broader con-skos:Column .

# T形柱
con-skos:TColumn a skos:Concept ;
    skos:prefLabel "T形柱"@zh ;
    skos:prefLabel "T-Column"@en ;
    skos:definition "截面为T形的柱"@zh ;
    skos:definition "Column with T-shaped cross-section"@en ;
    skos:broader con-skos:Column .

# 十字形柱
con-skos:CrossColumn a skos:Concept ;
    skos:prefLabel "十字形柱"@zh ;
    skos:prefLabel "Cross Column"@en ;
    skos:definition "截面为十字形的柱"@zh ;
    skos:definition "Column with cross-shaped cross-section"@en ;
    skos:broader con-skos:Column .

# 组合柱
con-skos:CompositeColumn a skos:Concept ;
    skos:prefLabel "组合柱"@zh ;
    skos:prefLabel "Composite Column"@en ;
    skos:definition "由型钢和混凝土组合而成的柱"@zh ;
    skos:definition "Column composed of steel section and concrete"@en ;
    skos:broader con-skos:Column .

# 板
con-skos:Slab a skos:Concept ;
    skos:prefLabel "板"@zh ;
    skos:prefLabel "Slab"@en ;
    skos:altLabel "楼板"@zh ;
    skos:definition "平面构件，主要承受弯矩的板状构件"@zh ;
    skos:definition "Planar element, primarily bearing bending"@en ;
    skos:broader con-skos:StructuralElement ;
    skos:narrower con-skos:FloorSlab ;
    skos:narrower con-skos:RoofSlab ;
    skos:narrower con-skos:BasementSlab ;
    skos:narrower con-skos:OneWaySlab ;
    skos:narrower con-skos:TwoWaySlab ;
    skos:narrower con-skos:RibbedSlab ;
    skos:related con-skos:Beam ;
    skos:related con-skos:Column ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcSlab> .

# 楼板
con-skos:FloorSlab a skos:Concept ;
    skos:prefLabel "楼板"@zh ;
    skos:prefLabel "Floor Slab"@en ;
    skos:definition "构成楼面的板"@zh ;
    skos:definition "Slab forming the floor"@en ;
    skos:broader con-skos:Slab .

# 屋面板
con-skos:RoofSlab a skos:Concept ;
    skos:prefLabel "屋面板"@zh ;
    skos:prefLabel "Roof Slab"@en ;
    skos:definition "构成屋顶的板"@zh ;
    skos:definition "Slab forming the roof"@en ;
    skos:broader con-skos:Slab .

# 基础底板
con-skos:BasementSlab a skos:Concept ;
    skos:prefLabel "基础底板"@zh ;
    skos:prefLabel "Basement Slab"@en ;
    skos:definition "地下室的基础底板"@zh ;
    skos:definition "Foundation slab of basement"@en ;
    skos:broader con-skos:Slab .

# 单向板
con-skos:OneWaySlab a skos:Concept ;
    skos:prefLabel "单向板"@zh ;
    skos:prefLabel "One-Way Slab"@en ;
    skos:definition "仅沿一个方向传递荷载的板"@zh ;
    skos:definition "Slab that transfers load in only one direction"@en ;
    skos:broader con-skos:Slab .

# 双向板
con-skos:TwoWaySlab a skos:Concept ;
    skos:prefLabel "双向板"@zh ;
    skos:prefLabel "Two-Way Slab"@en ;
    skos:definition "沿两个方向传递荷载的板"@zh ;
    skos:definition "Slab that transfers load in two directions"@en ;
    skos:broader con-skos:Slab .

# 密肋板
con-skos:RibbedSlab a skos:Concept ;
    skos:prefLabel "密肋板"@zh ;
    skos:prefLabel "Ribbed Slab"@en ;
    skos:definition "带有密集肋的板"@zh ;
    skos:definition "Slab with dense ribs"@en ;
    skos:broader con-skos:Slab .

# 墙
con-skos:Wall a skos:Concept ;
    skos:prefLabel "墙"@zh ;
    skos:prefLabel "Wall"@en ;
    skos:altLabel "墙体"@zh ;
    skos:definition "竖直的平面构件，用于分隔、围护或承重"@zh ;
    skos:definition "Vertical planar element used for separation, enclosure, or load-bearing"@en ;
    skos:broader con-skos:StructuralElement ;
    skos:narrower con-skos:ShearWall ;
    skos:narrower con-skos:LoadBearingWall ;
    skos:narrower con-skos:PartitionWall ;
    skos:narrower con-skos:RetainingWall ;
    skos:narrower con-skos:CurtainWall ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcWall> .

# 剪力墙
con-skos:ShearWall a skos:Concept ;
    skos:prefLabel "剪力墙"@zh ;
    skos:prefLabel "Shear Wall"@en ;
    skos:altLabel "抗震墙"@zh ;
    skos:definition "主要承受水平荷载的墙体"@zh ;
    skos:definition "Wall primarily bearing horizontal loads"@en ;
    skos:broader con-skos:Wall ;
    skos:narrower con-skos:CastInPlaceShearWall ;
    skos:narrower con-skos:PrecastShearWall .

# 承重墙
con-skos:LoadBearingWall a skos:Concept ;
    skos:prefLabel "承重墙"@zh ;
    skos:prefLabel "Load-Bearing Wall"@en ;
    skos:definition "承受上部结构荷载的墙体"@zh ;
    skos:definition "Wall bearing loads from superstructure"@en ;
    skos:broader con-skos:Wall .

# 隔墙
con-skos:PartitionWall a skos:Concept ;
    skos:prefLabel "隔墙"@zh ;
    skos:prefLabel "Partition Wall"@en ;
    skos:definition "非承重的分隔墙体"@zh ;
    skos:definition "Non-load-bearing wall for space division"@en ;
    skos:broader con-skos:Wall .

# 挡土墙
con-skos:RetainingWall a skos:Concept ;
    skos:prefLabel "挡土墙"@zh ;
    skos:prefLabel "Retaining Wall"@en ;
    skos:definition "支挡土体防止坍塌的墙体"@zh ;
    skos:definition "Wall supporting soil and preventing collapse"@en ;
    skos:broader con-skos:Wall ;
    skos:narrower con-skos:GravityRetainingWall ;
    skos:narrower con-skos:CantileverRetainingWall ;
    skos:narrower con-skos:AnchoredRetainingWall .

# 幕墙
con-skos:CurtainWall a skos:Concept ;
    skos:prefLabel "幕墙"@zh ;
    skos:prefLabel "Curtain Wall"@en ;
    skos:definition "不承担主体结构荷载的外墙"@zh ;
    skos:definition "Non-load-bearing exterior wall of a building"@en ;
    skos:broader con-skos:Wall ;
    skos:narrower con-skos:GlassCurtainWall ;
    skos:narrower con-skos:AluminumCurtainWall ;
    skos:narrower con-skos:StoneCurtainWall .

# 基础
con-skos:Foundation a skos:Concept ;
    skos:prefLabel "基础"@zh ;
    skos:prefLabel "Foundation"@en ;
    skos:altLabel "地基"@zh ;
    skos:definition "将建筑物荷载传递到地基的下部结构"@zh ;
    skos:definition "Lower structure that transfers building loads to the ground"@en ;
    skos:broader con-skos:StructuralElement ;
    skos:narrower con-skos:ShallowFoundation ;
    skos:narrower con-skos:DeepFoundation ;
    skos:narrower con-skos:PileFoundation ;
    skos:narrower con-skos:RaftFoundation ;
    skos:narrower con-skos:StripFoundation ;
    skos:narrower con-skos:IsolatedFoundation ;
    skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcFooting> .

# 浅基础
con-skos:ShallowFoundation a skos:Concept ;
    skos:prefLabel "浅基础"@zh ;
    skos:prefLabel "Shallow Foundation"@en ;
    skos:definition "埋深较浅的基础"@zh ;
    skos:definition "Foundation with relatively shallow depth"@en ;
    skos:broader con-skos:Foundation ;
    skos:narrower con-skos:StripFoundation ;
    skos:narrower con-skos:RaftFoundation ;
    skos:narrower con-skos:IsolatedFoundation .

# 深基础
con-skos:DeepFoundation a skos:Concept ;
    skos:prefLabel "深基础"@zh ;
    skos:prefLabel "Deep Foundation"@en ;
    skos:definition "埋深较大的基础"@zh ;
    skos:definition "Foundation with large depth"@en ;
    skos:broader con-skos:Foundation ;
    skos:narrower con-skos:PileFoundation .

# 桩基础
con-skos:PileFoundation a skos:Concept ;
    skos:prefLabel "桩基础"@zh ;
    skos:prefLabel "Pile Foundation"@en ;
    skos:altLabel "桩基"@zh ;
    skos:definition "由桩组成的深基础"@zh ;
    skos:definition "Deep foundation composed of piles"@en ;
    skos:broader con-skos:Foundation ;
    skos:narrower con-skos:DrivenPile ;
    skos:narrower con-skos:BoredPile ;
    skos:narrower con-skos:PrecastPile ;
    skos:narrower con-skos:CastInPlacePile .

# 筏板基础
con-skos:RaftFoundation a skos:Concept ;
    skos:prefLabel "筏板基础"@zh ;
    skos:prefLabel "Raft Foundation"@en ;
    skos:altLabel "筏基"@zh ;
    skos:definition "整块板式的基础"@zh ;
    skos:definition "Foundation consisting of a continuous slab"@en ;
    skos:broader con-skos:Foundation .

# 条形基础
con-skos:StripFoundation a skos:Concept ;
    skos:prefLabel "条形基础"@zh ;
    skos:prefLabel "Strip Foundation"@en ;
    skos:definition "带状连续的基础"@zh ;
    skos:definition "Continuous strip-shaped foundation"@en ;
    skos:broader con-skos:Foundation .

# 独立基础
con-skos:IsolatedFoundation a skos:Concept ;
    skos:prefLabel "独立基础"@zh ;
    skos:prefLabel "Isolated Foundation"@en ;
    skos:altLabel "单独基础"@zh ;
    skos:definition "单独设置的基础"@zh ;
    skos:definition "Individual foundation"@en ;
    skos:broader con-skos:Foundation .

# 预制桩
con-skos:PrecastPile a skos:Concept ;
    skos:prefLabel "预制桩"@zh ;
    skos:prefLabel "Precast Pile"@en ;
    skos:definition "工厂预制后运至现场打入的桩"@zh ;
    skos:definition "Pile prefabricated in factory and driven on site"@en ;
    skos:broader con-skos:PileFoundation .

# 灌注桩
con-skos:CastInPlacePile a skos:Concept ;
    skos:prefLabel "灌注桩"@zh ;
    skos:prefLabel "Cast-In-Place Pile"@en ;
    skos:altLabel "钻孔灌注桩"@zh ;
    skos:definition "现场钻孔并浇筑混凝土的桩"@zh ;
    skos:definition "Pile formed by drilling and casting concrete on site"@en ;
    skos:broader con-skos:PileFoundation .

# 结构体系
con-skos:StructuralSystem a skos:Concept ;
    skos:prefLabel "结构体系"@zh ;
    skos:prefLabel "Structural System"@en ;
    skos:broader con-skos:Structural ;
    skos:narrower con-skos:FrameStructure ;
    skos:narrower con-skos:ShearWallStructure ;
    skos:narrower con-skos:TubeStructure ;
    skos:narrower con-skos:SpaceFrameStructure .
```

### 2.3 材料概念 (Material)

```turtle
# 顶层概念：材料
con-skos:Material a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "材料"@zh ;
    skos:prefLabel "Material"@en ;
    skos:definition "用于建筑建造和装修的物质"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:StructuralMaterial ;
    skos:narrower con-skos:FinishingMaterial ;
    skos:narrower con-skos:InsulationMaterial .

# 结构材料
con-skos:StructuralMaterial a skos:Concept ;
    skos:prefLabel "结构材料"@zh ;
    skos:prefLabel "Structural Material"@en ;
    skos:broader con-skos:Material ;
    skos:narrower con-skos:Concrete ;
    skos:narrower con-skos:Steel ;
    skos:narrower con-skos:Rebar ;
    skos:narrower con-skos:Masonry .

# 装饰材料
con-skos:FinishingMaterial a skos:Concept ;
    skos:prefLabel "装饰材料"@zh ;
    skos:prefLabel "Finishing Material"@en ;
    skos:broader con-skos:Material ;
    skos:narrower con-skos:Flooring ;
    skos:narrower con-skos:WallFinish ;
    skos:narrower con-skos:CeilingFinish .

# 保温材料
con-skos:InsulationMaterial a skos:Concept ;
    skos:prefLabel "保温材料"@zh ;
    skos:prefLabel "Insulation Material"@en ;
    skos:altLabel "隔热材料"@zh ;
    skos:broader con-skos:Material ;
    skos:narrower con-skos:ThermalInsulation ;
    skos:narrower con-skos:AcousticInsulation ;
    skos:narrower con-skos:FireInsulation .

# ===========================================
# 材料术语详情（Material Terminology Details）
# ===========================================

# 混凝土
con-skos:Concrete a skos:Concept ;
    skos:prefLabel "混凝土"@zh ;
    skos:prefLabel "Concrete"@en ;
    skos:altLabel "砼"@zh ;
    skos:definition "由水泥、砂、石子、水等材料组成的人工石材"@zh ;
    skos:definition "Artificial stone composed of cement, sand, aggregate, and water"@en ;
    skos:broader con-skos:StructuralMaterial ;
    skos:narrower con-skos:OrdinaryConcrete ;
    skos:narrower con-skos:HighStrengthConcrete ;
    skos:narrower con-skos:LightweightConcrete ;
    skos:narrower con-skos:SelfCompactingConcrete ;
    skos:related con-skos:Rebar ;
    skos:related con-skos:Cement ;
    skos:exactMatch <http://qudt.org/vocab/quantitykind/Mass> .

# 普通混凝土
con-skos:OrdinaryConcrete a skos:Concept ;
    skos:prefLabel "普通混凝土"@zh ;
    skos:prefLabel "Ordinary Concrete"@en ;
    skos:altLabel "常规混凝土"@zh ;
    skos:definition "干密度为2000-2800kg/m³的混凝土"@zh ;
    skos:broader con-skos:Concrete ;
    skos:narrower con-skos:C15 ;
    skos:narrower con-skos:C20 ;
    skos:narrower con-skos:C25 ;
    skos:narrower con-skos:C30 ;
    skos:narrower con-skos:C35 ;
    skos:narrower con-skos:C40 ;
    skos:narrower con-skos:C45 ;
    skos:narrower con-skos:C50 .

# 高强混凝土
con-skos:HighStrengthConcrete a skos:Concept ;
    skos:prefLabel "高强混凝土"@zh ;
    skos:prefLabel "High Strength Concrete"@en ;
    skos:definition "强度等级为C60及以上的混凝土"@zh ;
    skos:definition "Concrete with strength grade C60 or above"@en ;
    skos:broader con-skos:Concrete ;
    skos:narrower con-skos:C60 ;
    skos:narrower con-skos:C70 ;
    skos:narrower con-skos:C80 ;
    skos:narrower con-skos:C90 ;
    skos:narrower con-skos:C100 .

# 轻骨料混凝土
con-skos:LightweightConcrete a skos:Concept ;
    skos:prefLabel "轻骨料混凝土"@zh ;
    skos:prefLabel "Lightweight Concrete"@en ;
    skos:altLabel "轻混凝土"@zh ;
    skos:definition "干密度不大于1950kg/m³的混凝土"@zh ;
    skos:broader con-skos:Concrete ;
    skos:narrower con-skos:CL5 ;
    skos:narrower con-skos:CL7.5 ;
    skos:narrower con-skos:CL10 ;
    skos:narrower con-skos:CL15 ;
    skos:narrower con-skos:CL20 .

# 自密实混凝土
con-skos:SelfCompactingConcrete a skos:Concept ;
    skos:prefLabel "自密实混凝土"@zh ;
    skos:prefLabel "Self Compacting Concrete"@en ;
    skos:altLabel "SCC"@en ;
    skos:definition "在自重作用下无需振捣即可密实成型的混凝土"@zh ;
    skos:broader con-skos:Concrete .

# 钢筋
con-skos:Rebar a skos:Concept ;
    skos:prefLabel "钢筋"@zh ;
    skos:prefLabel "Rebar"@en ;
    skos:altLabel "钢筋混凝土用钢筋"@zh ;
    skos:altLabel "Reinforcing Bar"@en ;
    skos:definition "用于钢筋混凝土结构的棒状钢材"@zh ;
    skos:definition "Steel bars used in reinforced concrete structures"@en ;
    skos:broader con-skos:StructuralMaterial ;
    skos:narrower con-skos:HPB300 ;
    skos:narrower con-skos:HRB335 ;
    skos:narrower con-skos:HRB400 ;
    skos:narrower con-skos:HRB500 ;
    skos:narrower con-skos:HRB600 ;
    skos:related con-skos:Concrete ;
    skos:related con-skos:Steel ;
    skos:exactMatch <http://qudt.org/vocab/quantitykind/Length> .

# 钢材
con-skos:Steel a skos:Concept ;
    skos:prefLabel "钢材"@zh ;
    skos:prefLabel "Steel"@en ;
    skos:definition "以铁为主要元素，含碳量一般在2%以下的合金材料"@zh ;
    skos:definition "Alloy material with iron as main element and carbon content generally below 2%"@en ;
    skos:broader con-skos:StructuralMaterial ;
    skos:narrower con-skos:CarbonSteel ;
    skos:narrower con-skos:AlloySteel ;
    skos:narrower con-skos:StainlessSteel ;
    skos:narrower con-skos:StructuralSteel ;
    skos:narrower con-skos:Rebar .

# 碳素钢
con-skos:CarbonSteel a skos:Concept ;
    skos:prefLabel "碳素钢"@zh ;
    skos:prefLabel "Carbon Steel"@en ;
    skos:altLabel "碳钢"@zh ;
    skos:definition "碳含量在0.02%-2.11%之间的钢"@zh ;
    skos:broader con-skos:Steel ;
    skos:narrower con-skos:LowCarbonSteel ;
    skos:narrower con-skos:MediumCarbonSteel ;
    skos:narrower con-skos:HighCarbonSteel .

# 合金钢
con-skos:AlloySteel a skos:Concept ;
    skos:prefLabel "合金钢"@zh ;
    skos:prefLabel "Alloy Steel"@en ;
    skos:definition "除碳外还含有其他元素的钢"@zh ;
    skos:broader con-skos:Steel ;
    skos:narrower con-skos:ManganeseSteel ;
    skos:narrower con-skos:SiliconSteel ;
    skos:narrower con-skos:ChromiumSteel .

# 不锈钢
con-skos:StainlessSteel a skos:Concept ;
    skos:prefLabel "不锈钢"@zh ;
    skos:prefLabel "Stainless Steel"@en ;
    skos:definition "含铬量超过12%的耐腐蚀钢"@zh ;
    skos:broader con-skos:Steel ;
    skos:narrower con-skos:304StainlessSteel ;
    skos:narrower con-skos:316StainlessSteel .

# 结构钢
con-skos:StructuralSteel a skos:Concept ;
    skos:prefLabel "结构钢"@zh ;
    skos:prefLabel "Structural Steel"@en ;
    skos:definition "用于承重结构的钢材"@zh ;
    skos:definition "Steel used for load-bearing structures"@en ;
    skos:broader con-skos:Steel ;
    skos:narrower con-skos:HBeam ;
    skos:narrower con-skos:IBeam ;
    skos:narrower con-skos:ChannelSteel ;
    skos:narrower con-skos:AngleSteel ;
    skos:narrower con-skos:SteelPlate .

# 砌体材料
con-skos:Masonry a skos:Concept ;
    skos:prefLabel "砌体材料"@zh ;
    skos:prefLabel "Masonry"@en ;
    skos:altLabel "砌块"@zh ;
    skos:definition "用于砌筑墙体的块状材料"@zh ;
    skos:definition "Block materials used for wall construction"@en ;
    skos:broader con-skos:StructuralMaterial ;
    skos:narrower con-skos:Brick ;
    skos:narrower con-skos:ConcreteBlock ;
    skos:narrower con-skos:AACBlock ;
    skos:narrower con-skos:FlyAshBlock .

# 砖
con-skos:Brick a skos:Concept ;
    skos:prefLabel "砖"@zh ;
    skos:prefLabel "Brick"@en ;
    skos:definition "人造的块状砌筑材料"@zh ;
    skos:definition "Artificial block masonry material"@en ;
    skos:broader con-skos:Masonry ;
    skos:narrower con-skos:ClayBrick ;
    skos:narrower con-skos:SandLimeBrick ;
    skos:narrower con-skos:FlyAshBrick ;
    skos:narrower con-skos:HollowBrick .

# 黏土砖
con-skos:ClayBrick a skos:Concept ;
    skos:prefLabel "黏土砖"@zh ;
    skos:prefLabel "Clay Brick"@en ;
    skos:altLabel "红砖"@zh ;
    skos:definition "以黏土为主要原料烧结制成的砖"@zh ;
    skos:broader con-skos:Brick ;
    skos:exactMatch <http://qudt.org/vocab/quantitykind/Volume> .

# 砂浆
con-skos:Mortar a skos:Concept ;
    skos:prefLabel "砂浆"@zh ;
    skos:prefLabel "Mortar"@en ;
    skos:definition "由胶凝材料、细骨料和水组成的混合物"@zh ;
    skos:definition "Mixture composed of binding material, fine aggregate and water"@en ;
    skos:broader con-skos:Material ;
    skos:narrower con-skos:CementMortar ;
    skos:narrower con-skos:SandLimeMortar ;
    skos:narrower con-skos:GypsumMortar ;
    skos:related con-skos:Masonry .

# 水泥砂浆
con-skos:CementMortar a skos:Concept ;
    skos:prefLabel "水泥砂浆"@zh ;
    skos:prefLabel "Cement Mortar"@en ;
    skos:definition "以水泥为胶凝材料的砂浆"@zh ;
    skos:broader con-skos:Mortar ;
    skos:related con-skos:Cement .

# 水泥
con-skos:Cement a skos:Concept ;
    skos:prefLabel "水泥"@zh ;
    skos:prefLabel "Cement"@en ;
    skos:definition "粉状水硬性胶凝材料"@zh ;
    skos:broader con-skos:Material ;
    skos:narrower con-skos:PortlandCement ;
    skos:narrower con-skos:SlagCement ;
    skos:narrower con-skos:FlyAshCement ;
    skos:narrower con-skos:WhiteCement .

# 硅酸盐水泥
con-skos:PortlandCement a skos:Concept ;
    skos:prefLabel "硅酸盐水泥"@zh ;
    skos:prefLabel "Portland Cement"@en ;
    skos:altLabel "波特兰水泥"@zh ;
    skos:definition "以硅酸钙为主要矿物成分的水泥"@zh ;
    skos:broader con-skos:Cement ;
    skos:narrower con-skos:P_O_42_5 ;
    skos:narrower con-skos:P_O_52_5 ;
    skos:related con-skos:Concrete .

# 地面饰面材料
con-skos:Flooring a skos:Concept ;
    skos:prefLabel "地面饰面材料"@zh ;
    skos:prefLabel "Flooring"@en ;
    skos:altLabel "地板"@zh ;
    skos:definition "用于地面装饰的材料"@zh ;
    skos:broader con-skos:FinishingMaterial ;
    skos:narrower con-skos:TileFlooring ;
    skos:narrower con-skos:WoodFlooring ;
    skos:narrower con-skos:Carpet ;
    skos:narrower con-skos:VinylFlooring ;
    skos:narrower con-skos:StoneFlooring .

# 瓷砖地面
con-skos:TileFlooring a skos:Concept ;
    skos:prefLabel "瓷砖地面"@zh ;
    skos:prefLabel "Tile Flooring"@en ;
    skos:altLabel "地砖"@zh ;
    skos:broader con-skos:Flooring ;
    skos:narrower con-skos:CeramicTile ;
    skos:narrower con-skos:PorcelainTile ;
    skos:narrower con-skos:PolishedTile .

# 木地板
con-skos:WoodFlooring a skos:Concept ;
    skos:prefLabel "木地板"@zh ;
    skos:prefLabel "Wood Flooring"@en ;
    skos:broader con-skos:Flooring ;
    skos:narrower con-skos:SolidWoodFlooring ;
    skos:narrower con-skos:EngineeredWoodFlooring ;
    skos:narrower con-skos:BambooFlooring ;

# 墙面饰面材料
con-skos:WallFinish a skos:Concept ;
    skos:prefLabel "墙面饰面材料"@zh ;
    skos:prefLabel "Wall Finish"@en ;
    skos:altLabel "墙面装修材料"@zh ;
    skos:definition "用于墙面装饰的材料"@zh ;
    skos:broader con-skos:FinishingMaterial ;
    skos:narrower con-skos:Paint ;
    skos:narrower con-skos:Wallpaper ;
    skos:narrower con-skos:TileFinish ;
    skos:narrower con-skos:StoneCladding .

# 涂料
con-skos:Paint a skos:Concept ;
    skos:prefLabel "涂料"@zh ;
    skos:prefLabel "Paint"@en ;
    skos:altLabel "油漆"@zh ;
    skos:definition "涂覆在物体表面形成保护或装饰膜的液体材料"@zh ;
    skos:broader con-skos:WallFinish ;
    skos:narrower con-skos:LatexPaint ;
    skos:narrower con-skos:OilPaint ;
    skos:narrower con-skos:EmulsionPaint ;
    skos:narrower con-skos:EpoxyPaint .

# 保温材料
con-skos:ThermalInsulation a skos:Concept ;
    skos:prefLabel "保温材料"@zh ;
    skos:prefLabel "Thermal Insulation"@en ;
    skos:definition "用于减少热量传递的材料"@zh ;
    skos:definition "Materials used to reduce heat transfer"@en ;
    skos:broader con-skos:InsulationMaterial ;
    skos:narrower con-skos:EPSFoam ;
    skos:narrower con-skos:XPSFoam ;
    skos:narrower con-skos:MineralWool ;
    skos:narrower con-skos:PolyurethaneFoam .

# 聚苯乙烯泡沫
con-skos:EPSFoam a skos:Concept ;
    skos:prefLabel "聚苯乙烯泡沫"@zh ;
    skos:prefLabel "EPS Foam"@en ;
    skos:altLabel "EPS板"@zh ;
    skos:definition "可发性聚苯乙烯制成的保温材料"@zh ;
    skos:broader con-skos:ThermalInsulation .

# 挤塑聚苯板
con-skos:XPSFoam a skos:Concept ;
    skos:prefLabel "挤塑聚苯板"@zh ;
    skos:prefLabel "XPS Foam"@en ;
    skos:altLabel "XPS板"@zh ;
    skos:definition "挤塑聚苯乙烯制成的保温材料"@zh ;
    skos:broader con-skos:ThermalInsulation .

# 岩棉
con-skos:MineralWool a skos:Concept ;
    skos:prefLabel "岩棉"@zh ;
    skos:prefLabel "Mineral Wool"@en ;
    skos:definition "由熔融岩石制成的纤维状保温材料"@zh ;
    skos:broader con-skos:ThermalInsulation .

# 吸声材料
con-skos:AcousticInsulation a skos:Concept ;
    skos:prefLabel "吸声材料"@zh ;
    skos:prefLabel "Acoustic Insulation"@en ;
    skos:altLabel "隔音材料"@zh ;
    skos:definition "用于吸收和隔绝声波的材料"@zh ;
    skos:definition "Materials used to absorb and isolate sound waves"@en ;
    skos:broader con-skos:InsulationMaterial ;
    skos:narrower con-skos:SoundAbsorbingBoard ;
    skos:narrower con-skos:SoundInsulationBoard ;
    skos:narrower con-skos:AcousticFoam .

# 防火材料
con-skos:FireInsulation a skos:Concept ;
    skos:prefLabel "防火材料"@zh ;
    skos:prefLabel "Fire Insulation"@en ;
    skos:definition "用于防止火灾蔓延的材料"@zh ;
    skos:definition "Materials used to prevent fire spread"@en ;
    skos:broader con-skos:InsulationMaterial ;
    skos:narrower con-skos:FireProofCoating ;
    skos:narrower con-skos:FireResistantBoard ;
    skos:narrower con-skos:IntumescentCoating .
```

### 2.4 设备概念 (Equipment)

```turtle
# 顶层概念：设备
con-skos:Equipment a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "设备"@zh ;
    skos:prefLabel "Equipment"@en ;
    skos:definition "建筑中使用的各类机电设备和设施"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:HVACEquipment ;
    skos:narrower con-skos:ElectricalEquipment ;
    skos:narrower con-skos:PlumbingEquipment ;
    skos:narrower con-skos:FireProtectionEquipment .

# 机电设备
con-skos:HVACEquipment a skos:Concept ;
    skos:prefLabel "暖通空调设备"@zh ;
    skos:prefLabel "HVAC Equipment"@en ;
    skos:altLabel "空调设备"@zh ;
    skos:broader con-skos:Equipment ;
    skos:narrower con-skos:Chiller ;
    skos:narrower con-skos:AirHandlingUnit ;
    skos:narrower con-skos:Boiler ;
    skos:narrower con-skos:CoolingTower .

# 电气设备
con-skos:ElectricalEquipment a skos:Concept ;
    skos:prefLabel "电气设备"@zh ;
    skos:prefLabel "Electrical Equipment"@en ;
    skos:broader con-skos:Equipment ;
    skos:narrower con-skos:Transformer ;
    skos:narrower con-skos:DistributionPanel ;
    skos:narrower con-skos:Generator .

# 给排水设备
con-skos:PlumbingEquipment a skos:Concept ;
    skos:prefLabel "给排水设备"@zh ;
    skos:prefLabel "Plumbing Equipment"@en ;
    skos:broader con-skos:Equipment ;
    skos:narrower con-skos:WaterPump ;
    skos:narrower con-skos:WaterTank ;
    skos:narrower con-skos:SewageTreatment .

# 消防设备
con-skos:FireProtectionEquipment a skos:Concept ;
    skos:prefLabel "消防设备"@zh ;
    skos:prefLabel "Fire Protection Equipment"@en ;
    skos:broader con-skos:Equipment ;
    skos:narrower con-skos:FireAlarm ;
    skos:narrower con-skos:FireExtinguisher ;
    skos:narrower con-skos:SprinklerSystem .
```

### 2.5 规范标准概念 (Standard)

```turtle
# 顶层概念：规范标准
con-skos:Standard a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "规范标准"@zh ;
    skos:prefLabel "Standard"@en ;
    skos:altLabel "技术标准"@zh ;
    skos:definition "建筑工程领域的技术规范和标准"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:NationalStandard ;
    skos:narrower con-skos:IndustryStandard ;
    skos:narrower con-skos:LocalStandard ;
    skos:narrower con-skos:InternationalStandard .

# 国家标准
con-skos:NationalStandard a skos:Concept ;
    skos:prefLabel "国家标准"@zh ;
    skos:prefLabel "National Standard"@en ;
    skos:altLabel "国标"@zh ;
    skos:definition "由国家标准化行政主管部门批准发布的标准"@zh ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:GBStandard ;
    skos:narrower con-skos:GBJStandard .

# GB标准（强制性国家标准）
con-skos:GBStandard a skos:Concept ;
    skos:prefLabel "GB标准"@zh ;
    skos:prefLabel "GB Standard"@en ;
    skos:altLabel "强制性国标"@zh ;
    skos:definition "强制性国家标准代号"@zh ;
    skos:broader con-skos:NationalStandard ;
    skos:narrower con-skos:GB50010 ;
    skos:narrower con-skos:GB50016 ;
    skos:narrower con-skos:GB50084 ;
    skos:narrower con-skos:GB50352 ;
    skos:narrower con-skos:GB/T_17505 .

# 混凝土结构设计规范
con-skos:GB50010 a skos:Concept ;
    skos:prefLabel "GB50010"@zh ;
    skos:prefLabel "GB50010"@en ;
    skos:altLabel "混凝土结构设计规范"@zh ;
    skos:definition "混凝土结构设计的技术规范"@zh ;
    skos:definition "Technical code for design of concrete structures"@en ;
    skos:broader con-skos:GBStandard ;
    skos:narrower con-skos:GB50010_2010 .

# 建筑设计防火规范
con-skos:GB50016 a skos:Concept ;
    skos:prefLabel "GB50016"@zh ;
    skos:prefLabel "GB50016"@en ;
    skos:altLabel "建筑设计防火规范"@zh ;
    skos:definition "建筑防火设计的技术规范"@zh ;
    skos:definition "Technical code for fire protection design of buildings"@en ;
    skos:broader con-skos:GBStandard ;
    skos:narrower con-skos:GB50016_2014 .

# 自动喷水灭火系统设计规范
con-skos:GB50084 a skos:Concept ;
    skos:prefLabel "GB50084"@zh ;
    skos:prefLabel "GB50084"@en ;
    skos:altLabel "自动喷水灭火系统设计规范"@zh ;
    skos:definition "自动喷水灭火系统设计的技术规范"@zh ;
    skos:broader con-skos:GBStandard .

# 民用建筑设计统一标准
con-skos:GB50352 a skos:Concept ;
    skos:prefLabel "GB50352"@zh ;
    skos:prefLabel "GB50352"@en ;
    skos:altLabel "民用建筑设计统一标准"@zh ;
    skos:definition "民用建筑设计的统一技术标准"@zh ;
    skos:broader con-skos:GBStandard .

# 钢及钢产品交货一般技术要求
con-skos:GB/T_17505 a skos:Concept ;
    skos:prefLabel "GB/T 17505"@zh ;
    skos:prefLabel "GB/T 17505"@en ;
    skos:altLabel "钢及钢产品交货一般技术要求"@zh ;
    skos:definition "钢及钢产品交货的一般技术要求"@zh ;
    skos:definition "General delivery requirements of steel and steel products"@en ;
    skos:broader con-skos:NationalStandard .

# GBJ标准（旧版国家标准）
con-skos:GBJStandard a skos:Concept ;
    skos:prefLabel "GBJ标准"@zh ;
    skos:prefLabel "GBJ Standard"@en ;
    skos:altLabel "旧版国标"@zh ;
    skos:definition "旧版国家标准代号"@zh ;
    skos:broader con-skos:NationalStandard .

# 行业标准
con-skos:IndustryStandard a skos:Concept ;
    skos:prefLabel "行业标准"@zh ;
    skos:prefLabel "Industry Standard"@en ;
    skos:definition "由行业主管部门批准发布的标准"@zh ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:JGJStandard ;
    skos:narrower con-skos:CJJStandard ;
    skos:narrower con-skos:JGStandard ;
    skos:narrower con-skos:JGJ_TStandard .

# JGJ标准（建筑工业行业标准）
con-skos:JGJStandard a skos:Concept ;
    skos:prefLabel "JGJ标准"@zh ;
    skos:prefLabel "JGJ Standard"@en ;
    skos:altLabel "建筑工业行业标准"@zh ;
    skos:definition "建筑工业行业标准代号"@zh ;
    skos:broader con-skos:IndustryStandard ;
    skos:narrower con-skos:JGJ130 ;
    skos:narrower con-skos:JGJ138 ;
    skos:narrower con-skos:JGJ55 .

# 扣件式钢管脚手架安全技术规范
con-skos:JGJ130 a skos:Concept ;
    skos:prefLabel "JGJ130"@zh ;
    skos:prefLabel "JGJ130"@en ;
    skos:altLabel "扣件式钢管脚手架安全技术规范"@zh ;
    skos:definition "扣件式钢管脚手架安全技术规范"@zh ;
    skos:broader con-skos:JGJStandard .

# 组合结构设计规范
con-skos:JGJ138 a skos:Concept ;
    skos:prefLabel "JGJ138"@zh ;
    skos:prefLabel "JGJ138"@en ;
    skos:altLabel "组合结构设计规范"@zh ;
    skos:definition "组合结构设计技术规范"@zh ;
    skos:broader con-skos:JGJStandard .

# 普通混凝土配合比设计规程
con-skos:JGJ55 a skos:Concept ;
    skos:prefLabel "JGJ55"@zh ;
    skos:prefLabel "JGJ55"@en ;
    skos:altLabel "普通混凝土配合比设计规程"@zh ;
    skos:definition "普通混凝土配合比设计技术规程"@zh ;
    skos:broader con-skos:JGJStandard .

# CJJ标准（城镇建设行业标准）
con-skos:CJJStandard a skos:Concept ;
    skos:prefLabel "CJJ标准"@zh ;
    skos:prefLabel "CJJ Standard"@en ;
    skos:altLabel "城镇建设行业标准"@zh ;
    skos:definition "城镇建设行业标准代号"@zh ;
    skos:broader con-skos:IndustryStandard ;
    skos:narrower con-skos:CJJ1 ;
    skos:narrower con-skos:CJJ83 .

# 城镇供热管网设计规范
con-skos:CJJ1 a skos:Concept ;
    skos:prefLabel "CJJ1"@zh ;
    skos:prefLabel "CJJ1"@en ;
    skos:altLabel "城镇供热管网设计规范"@zh ;
    skos:definition "城镇供热管网设计技术规范"@zh ;
    skos:broader con-skos:CJJStandard .

# 乡镇集贸市场设计标准
con-skos:CJJ83 a skos:Concept ;
    skos:prefLabel "CJJ83"@zh ;
    skos:prefLabel "CJJ83"@en ;
    skos:altLabel "乡镇集贸市场设计标准"@zh ;
    skos:definition "乡镇集贸市场设计技术标准"@zh ;
    skos:broader con-skos:CJJStandard .

# JG标准（建筑工业标准 - 推荐）
con-skos:JGStandard a skos:Concept ;
    skos:prefLabel "JG标准"@zh ;
    skos:prefLabel "JG Standard"@en ;
    skos:altLabel "建筑工业标准"@zh ;
    skos:definition "建筑工业推荐性标准代号"@zh ;
    skos:broader con-skos:IndustryStandard .

# JG/T标准（建筑工业标准 - 推荐/其他）
con-skos:JGJ_TStandard a skos:Concept ;
    skos:prefLabel "JG/T标准"@zh ;
    skos:prefLabel "JG/T Standard"@en ;
    skos:definition "建筑工业推荐性标准代号"@zh ;
    skos:broader con-skos:IndustryStandard .

# 地方标准
con-skos:LocalStandard a skos:Concept ;
    skos:prefLabel "地方标准"@zh ;
    skos:prefLabel "Local Standard"@en ;
    skos:definition "由地方标准化主管部门批准发布的标准"@zh ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:DBStandard ;
    skos:narrower con-skos:DBJStandard ;
    skos:narrower con-skos:DGStandard .

# DB标准（地方标准）
con-skos:DBStandard a skos:Concept ;
    skos:prefLabel "DB标准"@zh ;
    skos:prefLabel "DB Standard"@en ;
    skos:altLabel "地方标准代号"@zh ;
    skos:definition "地方标准代号"@zh ;
    skos:broader con-skos:LocalStandard .

# DBJ标准（北京市地方标准）
con-skos:DBJStandard a skos:Concept ;
    skos:prefLabel "DBJ标准"@zh ;
    skos:prefLabel "DBJ Standard"@en ;
    skos:definition "北京市地方标准代号"@zh ;
    skos:broader con-skos:LocalStandard .

# DG标准（上海市地方标准）
con-skos:DGStandard a skos:Concept ;
    skos:prefLabel "DG标准"@zh ;
    skos:prefLabel "DG Standard"@en ;
    skos:definition "上海市地方标准代号"@zh ;
    skos:broader con-skos:LocalStandard .

# 国际标准
con-skos:InternationalStandard a skos:Concept ;
    skos:prefLabel "国际标准"@zh ;
    skos:prefLabel "International Standard"@en ;
    skos:definition "由国际标准化组织批准发布的标准"@zh ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:ISOStandard ;
    skos:narrower con-skos:ENStandard ;
    skos:narrower con-skos:ASTMStandard ;
    skos:narrower con-skos:DINStandard ;
    skos:narrower con-skos:JISStandard .

# ISO标准
con-skos:ISOStandard a skos:Concept ;
    skos:prefLabel "ISO标准"@zh ;
    skos:prefLabel "ISO Standard"@en ;
    skos:altLabel "国际标准化组织标准"@zh ;
    skos:definition "由国际标准化组织(ISO)发布的标准"@zh ;
    skos:definition "Standards published by International Organization for Standardization"@en ;
    skos:broader con-skos:InternationalStandard ;
    skos:narrower con-skos:ISO6707 ;
    skos:narrower con-skos:ISO12006 ;
    skos:narrower con-skos:ISO10303 .

# 建筑与土木工程术语
con-skos:ISO6707 a skos:Concept ;
    skos:prefLabel "ISO6707"@zh ;
    skos:prefLabel "ISO6707"@en ;
    skos:altLabel "建筑与土木工程术语"@zh ;
    skos:definition "建筑与土木工程术语标准"@zh ;
    skos:definition "Building and civil engineering - Vocabulary"@en ;
    skos:broader con-skos:ISOStandard .

# 建筑施工信息组织
con-skos:ISO12006 a skos:Concept ;
    skos:prefLabel "ISO12006"@zh ;
    skos:prefLabel "ISO12006"@en ;
    skos:altLabel "建筑施工信息组织"@zh ;
    skos:definition "建筑施工作业信息组织标准"@zh ;
    skos:definition "Building construction - Organization of information about construction works"@en ;
    skos:broader con-skos:ISOStandard .

# 工业自动化系统与集成 - 产品数据表示
con-skos:ISO10303 a skos:Concept ;
    skos:prefLabel "ISO10303"@zh ;
    skos:prefLabel "ISO10303"@en ;
    skos:altLabel "STEP标准"@zh ;
    skos:definition "工业自动化系统与集成产品数据表示标准（即IFC标准的基础）"@zh ;
    skos:definition "Industrial automation systems and integration - Product data representation and exchange"@en ;
    skos:broader con-skos:ISOStandard .

# EN标准（欧洲标准）
con-skos:ENStandard a skos:Concept ;
    skos:prefLabel "EN标准"@zh ;
    skos:prefLabel "EN Standard"@en ;
    skos:altLabel "欧洲标准"@zh ;
    skos:definition "由欧洲标准化委员会(CEN)发布的标准"@zh ;
    skos:definition "Standards published by European Committee for Standardization"@en ;
    skos:broader con-skos:InternationalStandard ;
    skos:narrower con-skos:EN206 ;
    skos:narrower con-skos:EN1992 ;
    skos:narrower con-skos:EN1998 .

# 混凝土标准
con-skos:EN206 a skos:Concept ;
    skos:prefLabel "EN206"@zh ;
    skos:prefLabel "EN206"@en ;
    skos:altLabel "混凝土标准"@zh ;
    skos:definition "欧洲混凝土标准"@zh ;
    skos:definition "Concrete - Specification, performance, production and conformity"@en ;
    skos:broader con-skos:ENStandard .

# 欧洲混凝土结构设计规范
con-skos:EN1992 a skos:Concept ;
    skos:prefLabel "EN1992"@zh ;
    skos:prefLabel "EN1992"@en ;
    skos:altLabel "Eurocode 2"@zh ;
    skos:definition "欧洲混凝土结构设计规范（Eurocode 2）"@zh ;
    skos:definition "Design of concrete structures - Eurocode 2"@en ;
    skos:broader con-skos:ENStandard .

# 欧洲抗震设计规范
con-skos:EN1998 a skos:Concept ;
    skos:prefLabel "EN1998"@zh ;
    skos:prefLabel "EN1998"@en ;
    skos:altLabel "Eurocode 8"@zh ;
    skos:definition "欧洲抗震设计规范（Eurocode 8）"@zh ;
    skos:definition "Design of structures for earthquake resistance - Eurocode 8"@en ;
    skos:broader con-skos:ENStandard .

# ASTM标准（美国材料与试验协会标准）
con-skos:ASTMStandard a skos:Concept ;
    skos:prefLabel "ASTM标准"@zh ;
    skos:prefLabel "ASTM Standard"@en ;
    skos:altLabel "美国材料试验标准"@zh ;
    skos:definition "由美国材料与试验协会(ASTM)发布的标准"@zh ;
    skos:definition "Standards published by American Society for Testing and Materials"@en ;
    skos:broader con-skos:InternationalStandard ;
    skos:narrower con-skos:ASTMC150 ;
    skos:narrower con-skos:ASTMC39 ;
    skos:narrower con-skos:ASTMC617 .

# 波特兰水泥标准
con-skos:ASTMC150 a skos:Concept ;
    skos:prefLabel "ASTM C150"@zh ;
    skos:prefLabel "ASTM C150"@en ;
    skos:altLabel "波特兰水泥标准"@zh ;
    skos:definition "波特兰水泥技术标准"@zh ;
    skos:definition "Standard Specification for Portland Cement"@en ;
    skos:broader con-skos:ASTMStandard .

# 混凝土圆柱体抗压强度标准
con-skos:ASTMC39 a skos:Concept ;
    skos:prefLabel "ASTM C39"@zh ;
    skos:prefLabel "ASTM C39"@en ;
    skos:altLabel "混凝土抗压强度测试标准"@zh ;
    skos:definition "混凝土圆柱体抗压强度测试标准"@zh ;
    skos:definition "Standard Test Method for Compressive Strength of Cylindrical Concrete Specimens"@en ;
    skos:broader con-skos:ASTMStandard .

# 混凝土密度测试标准
con-skos:ASTMC617 a skos:Concept ;
    skos:prefLabel "ASTM C617"@zh ;
    skos:prefLabel "ASTM C617"@en ;
    skos:altLabel "混凝土密度测试标准"@zh ;
    skos:definition "混凝土密度和相对密度测试标准"@zh ;
    skos:definition "Standard Test Method for Density and Relative Density (Specific Gravity) of Hardened Concrete"@en ;
    skos:broader con-skos:ASTMStandard .

# DIN标准（德国标准）
con-skos:DINStandard a skos:Concept ;
    skos:prefLabel "DIN标准"@zh ;
    skos:prefLabel "DIN Standard"@en ;
    skos:altLabel "德国标准"@zh ;
    skos:definition "由德国标准化学会(DIN)发布的标准"@zh ;
    skos:definition "Standards published by Deutsches Institut für Normung"@en ;
    skos:broader con-skos:InternationalStandard .

# JIS标准（日本工业标准）
con-skos:JISStandard a skos:Concept ;
    skos:prefLabel "JIS标准"@zh ;
    skos:prefLabel "JIS Standard"@en ;
    skos:altLabel "日本工业标准"@zh ;
    skos:definition "由日本工业标准调查会发布的标准"@zh ;
    skos:definition "Standards published by Japanese Industrial Standards Committee"@en ;
    skos:broader con-skos:InternationalStandard .

# 规范版本
con-skos:StandardVersion a skos:Concept ;
    skos:prefLabel "规范版本"@zh ;
    skos:prefLabel "Standard Version"@en ;
    skos:definition "标准的修订版本"@zh ;
    skos:definition "Revision version of a standard"@en ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:Version2010 ;
    skos:narrower con-skos:Version2014 ;
    skos:narrower con-skos:Version2015 ;
    skos:narrower con-skos:Version2016 ;
    skos:narrower con-skos:Version2020 .

# 2010版
con-skos:Version2010 a skos:Concept ;
    skos:prefLabel "2010版"@zh ;
    skos:prefLabel "2010 Edition"@en ;
    skos:definition "2010年版标准"@zh ;
    skos:broader con-skos:StandardVersion .

# 2014版
con-skos:Version2014 a skos:Concept ;
    skos:prefLabel "2014版"@zh ;
    skos:prefLabel "2014 Edition"@en ;
    skos:definition "2014年版标准"@zh ;
    skos:broader con-skos:StandardVersion .

# 2015版
con-skos:Version2015 a skos:Concept ;
    skos:prefLabel "2015版"@zh ;
    skos:prefLabel "2015 Edition"@en ;
    skos:definition "2015年版标准"@zh ;
    skos:broader con-skos:StandardVersion .

# 2016版
con-skos:Version2016 a skos:Concept ;
    skos:prefLabel "2016版"@zh ;
    skos:prefLabel "2016 Edition"@en ;
    skos:definition "2016年版标准"@zh ;
    skos:broader con-skos:StandardVersion .

# 2020版
con-skos:Version2020 a skos:Concept ;
    skos:prefLabel "2020版"@zh ;
    skos:prefLabel "2020 Edition"@en ;
    skos:definition "2020年版标准"@zh ;
    skos:broader con-skos:StandardVersion .

# 行业标准
con-skos:IndustryStandard a skos:Concept ;
    skos:prefLabel "行业标准"@zh ;
    skos:prefLabel "Industry Standard"@en ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:JGJStandard ;
    skos:narrower con-skos:CJJStandard ;
    skos:narrower con-skos:JGStandard .

# 国际标准
con-skos:InternationalStandard a skos:Concept ;
    skos:prefLabel "国际标准"@zh ;
    skos:prefLabel "International Standard"@en ;
    skos:broader con-skos:Standard ;
    skos:narrower con-skos:ISOStandard ;
    skos:narrower con-skos:ENStandard ;
    skos:narrower con-skos:ASTMStandard .
```

### 2.6 施工流程概念 (Process)

```turtle
# 顶层概念：施工流程
con-skos:Process a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "施工流程"@zh ;
    skos:prefLabel "Construction Process"@en ;
    skos:altLabel "工序"@zh ;
    skos:definition "建筑施工的各个阶段和步骤"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:PreConstruction ;
    skos:narrower con-skos:FoundationConstruction ;
    skos:narrower con-skos:StructuralConstruction ;
    skos:narrower con-skos:FinishingConstruction ;
    skos:narrower con-skos:MEPInstallation .

# 前期准备
con-skos:PreConstruction a skos:Concept ;
    skos:prefLabel "前期准备"@zh ;
    skos:prefLabel "Pre-Construction"@en ;
    skos:broader con-skos:Process ;
    skos:narrower con-skos:SitePreparation ;
    skos:narrower con-skos:Surveying ;
    skos:narrower con-skos:DesignReview .

# 基础施工
con-skos:FoundationConstruction a skos:Concept ;
    skos:prefLabel "基础施工"@zh ;
    skos:prefLabel "Foundation Construction"@en ;
    skos:broader con-skos:Process ;
    skos:narrower con-skos:Excavation ;
    skos:narrower con-skos:FoundationPile ;
    skos:narrower con-skos:RaftFoundation .

# 结构施工
con-skos:StructuralConstruction a skos:Concept ;
    skos:prefLabel "结构施工"@zh ;
    skos:prefLabel "Structural Construction"@en ;
    skos:broader con-skos:Process ;
    skos:narrower con-skos:ConcretePouring ;
    skos:narrower con-skos:SteelErection ;
    skos:narrower con-skos:MasonryWork .

# 装饰施工
con-skos:FinishingConstruction a skos:Concept ;
    skos:prefLabel "装饰施工"@zh ;
    skos:prefLabel "Finishing Construction"@en ;
    skos:altLabel "装修"@zh ;
    skos:broader con-skos:Process ;
    skos:narrower con-skos:FloorInstallation ;
    skos:narrower con-skos:WallFinishing ;
    skos:narrower con-skos:CeilingInstallation .

# 机电安装
con-skos:MEPInstallation a skos:Concept ;
    skos:prefLabel "机电安装"@zh ;
    skos:prefLabel "MEP Installation"@en ;
    skos:broader con-skos:Process ;
    skos:narrower con-skos:HVACInstallation ;
    skos:narrower con-skos:ElectricalInstallation ;
    skos:narrower con-skos:PlumbingInstallation .
```

### 2.7 质量概念 (Quality)

```turtle
# 顶层概念：质量
con-skos:Quality a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "质量"@zh ;
    skos:prefLabel "Quality"@en ;
    skos:definition "建筑工程满足要求和规定的能力"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:QualityControl ;
    skos:narrower con-skos:QualityInspection ;
    skos:narrower con-skos:QualityDefect ;
    skos:narrower con-skos:QualityStandard .

# 质量控制
con-skos:QualityControl a skos:Concept ;
    skos:prefLabel "质量控制"@zh ;
    skos:prefLabel "Quality Control"@en ;
    skos:altLabel "QC"@en ;
    skos:broader con-skos:Quality ;
    skos:narrower con-skos:MaterialInspection ;
    skos:narrower con-skos:ConstructionInspection ;
    skos:narrower con-skos:ProcessControl .

# 质量检查
con-skos:QualityInspection a skos:Concept ;
    skos:prefLabel "质量检查"@zh ;
    skos:prefLabel "Quality Inspection"@en ;
    skos:broader con-skos:Quality ;
    skos:narrower con-skos:FoundationInspection ;
    skos:narrower con-skos:StructuralInspection ;
    skos:narrower con-skos:FinishingInspection .

# 质量缺陷
con-skos:QualityDefect a skos:Concept ;
    skos:prefLabel "质量缺陷"@zh ;
    skos:prefLabel "Quality Defect"@en ;
    skos:broader con-skos:Quality ;
    skos:narrower con-skos:Crack ;
    skos:narrower con-skos:Leakage ;
    skos:narrower con-skos:Deformation ;
    skos:narrower con-skos:SurfaceDefect .
```

### 2.8 安全概念 (Safety)

```turtle
# 顶层概念：安全
con-skos:Safety a skos:Concept ;
    skos:inScheme con-skos:ConstructionTerminology ;
    skos:prefLabel "安全"@zh ;
    skos:prefLabel "Safety"@en ;
    skos:definition "建筑施工过程中的人员和财产安全保障"@zh ;
    skos:topConceptOf con-skos:ConstructionTerminology ;
    skos:narrower con-skos:SafetyManagement ;
    skos:narrower con-skos:SafetyRisk ;
    skos:narrower con-skos:SafetyMeasure ;
    skos:narrower con-skos:SafetyIncident .

# 安全管理
con-skos:SafetyManagement a skos:Concept ;
    skos:prefLabel "安全管理"@zh ;
    skos:prefLabel "Safety Management"@en ;
    skos:broader con-skos:Safety ;
    skos:narrower con-skos:SafetyTraining ;
    skos:narrower con-skos:SafetyInspection ;
    skos:narrower con-skos:PermitToWork .

# 安全风险
con-skos:SafetyRisk a skos:Concept ;
    skos:prefLabel "安全风险"@zh ;
    skos:prefLabel "Safety Risk"@en ;
    skos:broader con-skos:Safety ;
    skos:narrower con-skos:FallingRisk ;
    skos:narrower con-skos:ElectricalRisk ;
    skos:narrower con-skos:MechanicalRisk ;
    skos:narrower con-skos:ChemicalRisk .

# 安全措施
con-skos:SafetyMeasure a skos:Concept ;
    skos:prefLabel "安全措施"@zh ;
    skos:prefLabel "Safety Measure"@en ;
    skos:broader con-skos:Safety ;
    skos:narrower con-skos:PersonalProtectiveEquipment ;
    skos:narrower con-skos:GuardRail ;
    skos:narrower con-skos:Signage ;
    skos:narrower con-skos:EmergencyPlan .

# 安全事故
con-skos:SafetyIncident a skos:Concept ;
    skos:prefLabel "安全事故"@zh ;
    skos:prefLabel "Safety Incident"@en ;
    skos:altLabel "事故"@zh ;
    skos:broader con-skos:Safety ;
    skos:narrower con-skos:NearMiss ;
    skos:narrower con-skos:MinorInjury ;
    skos:narrower con-skos:MajorInjury ;
    skos:narrower con-skos:FatalAccident .
```

---

## 三、概念关系扩展

### 3.1 相关关系示例

```turtle
# 梁与柱相关
con-skos:Beam skos:related con-skos:Column ;
    skos:note "梁与柱通常通过节点连接"@zh .

# 混凝土与钢筋相关
con-skos:Concrete skos:related con-skos:Rebar ;
    skos:note "混凝土与钢筋组成钢筋混凝土"@zh .

# 质量控制与质量检查相关
con-skos:QualityControl skos:related con-skos:QualityInspection ;
    skos:note "质量控制包括质量检查"@zh .

# 安全风险与安全措施相关
con-skos:SafetyRisk skos:related con-skos:SafetyMeasure ;
    skos:note "安全措施用于降低安全风险"@zh .
```

### 3.2 精确匹配示例

```turtle
# 与国家标准的精确匹配
con-skos:Concrete skos:exactMatch <http://standards.org/GB50010/concrete> ;
    skos:note "对应GB50010混凝土结构设计规范中的混凝土概念"@zh .

con-skos:Rebar skos:exactMatch <http://standards.org/GB50010/rebar> ;
    skos:note "对应GB50010混凝土结构设计规范中的钢筋概念"@zh .

# 与IFC本体的精确匹配
con-skos:Beam skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcBeam> ;
    skos:note "对应IFC本体的IfcBeam类"@zh .

con-skos:Column skos:exactMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcColumn> ;
    skos:note "对应IFC本体的IfcColumn类"@zh .
```

### 3.3 贴近匹配示例

```turtle
# 混凝土强度的贴近匹配
con-skos:C30 skos:closeMatch <http://standards.org/EN/C30/35> ;
    skos:note "C30混凝土与欧洲标准C30/35相近"@zh .

# 剪力墙的贴近匹配
con-skos:ShearWall skos:closeMatch <http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1#IfcWall> ;
    skos:note "剪力墙是IFC墙体的一种特殊类型"@zh .
```

---

## 四、概念集合

### 4.1 构件类型集合

```turtle
# 结构构件集合
con-skos:StructuralElements a skos:Collection ;
    skos:prefLabel "结构构件集合"@zh ;
    skos:prefLabel "Structural Elements Collection"@en ;
    skos:member con-skos:Beam ;
    skos:member con-skos:Column ;
    skos:member con-skos:Slab ;
    skos:member con-skos:Wall ;
    skos:member con-skos:Foundation .

# 混凝土等级集合
con-skos:ConcreteGrades a skos:Collection ;
    skos:prefLabel "混凝土等级集合"@zh ;
    skos:prefLabel "Concrete Grades Collection"@en ;
    skos:member con-skos:C15 ;
    skos:member con-skos:C20 ;
    skos:member con-skos:C25 ;
    skos:member con-skos:C30 ;
    skos:member con-skos:C35 ;
    skos:member con-skos:C40 ;
    skos:member con-skos:C45 ;
    skos:member con-skos:C50 .

# 钢筋等级集合
con-skos:RebarGrades a skos:Collection ;
    skos:prefLabel "钢筋等级集合"@zh ;
    skos:prefLabel "Rebar Grades Collection"@en ;
    skos:member con-skos:HPB300 ;
    skos:member con-skos:HRB335 ;
    skos:member con-skos:HRB400 ;
    skos:member con-skos:HRB500 ;
    skos:member con-skos:HRB600 .
```

### 4.2 规范标准集合

```turtle
# 混凝土结构设计规范集合
con-skos:ConcreteStandards a skos:Collection ;
    skos:prefLabel "混凝土结构设计规范集合"@zh ;
    skos:prefLabel "Concrete Standards Collection"@en ;
    skos:member con-skos:GB50010 ;
    skos:member con-skos:GB50010_2010 ;
    skos:member con-skos:JGJ138 .

# 建筑防火规范集合
con-skos:FireProtectionStandards a skos:Collection ;
    skos:prefLabel "建筑防火规范集合"@zh ;
    skos:prefLabel "Fire Protection Standards Collection"@en ;
    skos:member con-skos:GB50016 ;
    skos:member con-skos:GB50016_2014 ;
    skos:member con-skos:GB50084 .
```

---

## 五、多语言支持

### 5.1 中英文对照示例

```turtle
# 建筑构件术语
con-skos:Beam a skos:Concept ;
    skos:prefLabel "梁"@zh ;
    skos:prefLabel "Beam"@en ;
    skos:altLabel "横梁"@zh ;
    skos:altLabel "Girder"@en ;
    skos:definition "水平承重构件，主要承受弯矩"@zh ;
    skos:definition "Horizontal load-bearing element, primarily承受弯矩"@en .

# 材料术语
con-skos:Concrete a skos:Concept ;
    skos:prefLabel "混凝土"@zh ;
    skos:prefLabel "Concrete"@en ;
    skos:altLabel "砼"@zh ;
    skos:definition "由水泥、砂、石子、水等材料组成的人工石材"@zh ;
    skos:definition "Artificial stone composed of cement, sand, aggregate, and water"@en .

# 施工流程术语
con-skos:Excavation a skos:Concept ;
    skos:prefLabel "土方开挖"@zh ;
    skos:prefLabel "Excavation"@en ;
    skos:altLabel "开挖"@zh ;
    skos:definition "将土从地下挖出到地面的施工活动"@zh ;
    skos:definition "Construction activity of removing soil from underground to surface"@en .
```

---

## 六、术语映射规则

### 6.1 映射优先级

| 映射类型 | 优先级 | 使用场景 |
|---------|--------|---------|
| `skos:exactMatch` | P0 | 同一概念的不同表述 |
| `skos:closeMatch` | P1 | 相似但不完全相同的概念 |
| `skos:broadMatch` | P2 | 概念包含关系（目标更宽） |
| `skos:narrowMatch` | P3 | 概念包含关系（目标更窄） |
| `skos:relatedMatch` | P4 | 概念关联但非包含关系 |

### 6.2 映射约束规则

```turtle
# 规则1: 精确匹配必须对称
IF ?a skos:exactMatch ?b
THEN ?b skos:exactMatch ?a

# 规则2: 精确匹配具有传递性
IF ?a skos:exactMatch ?b AND ?b skos:exactMatch ?c
THEN ?a skos:exactMatch ?c

# 规则3: 宽窄匹配具有反义性
IF ?a skos:broadMatch ?b
THEN ?b skos:narrowMatch ?a

# 规则4: 相关匹配对称
IF ?a skos:relatedMatch ?b
THEN ?b skos:relatedMatch ?a
```

---

## 七、术语维护指南

### 7.1 新增概念流程

1. **概念定义**：确定概念的中英文名称
2. **概念定位**：选择合适的上层概念（skos:broader）
3. **属性完善**：添加定义、备注、范围说明
4. **关系建立**：建立相关、匹配等关系
5. **多语言**：补充英文和可能的其他语言
6. **验证测试**：检查层次关系的正确性

### 7.2 概念更新规则

- **概念合并**：当发现重复概念时，使用skos:exactMatch合并
- **概念拆分**：当概念过于宽泛时，使用skos:narrower拆分
- **关系调整**：根据领域知识调整skos:broader和skos:related关系
- **废弃标记**：不再使用的概念使用skos:deprecated标记

### 7.3 版本控制

```turtle
# 术语版本信息
con-skos:ConstructionTerminology skos:changeNote "v1.0 - 初始版本，定义8个顶层概念和约200个子概念"@zh ;
    dct:hasVersion "1.0" .
```

---

**版本历史**:
- v1.3 (2026-03-13): 补充映射关系，新增50+条本体映射、20+条IFC映射、40+条术语间关联关系
- v1.2 (2026-03-12): 完善构件术语、规范术语定义，新增90+个概念
- v1.1 (2026-03-12): 完善建筑术语、材料术语定义，新增60+个概念
- v1.0 (2026-03-12): 初始SKOS术语体系，8个顶层概念，约200个子概念

**下一步**:
- 扩展施工流程术语
- 扩展质量控制术语
- 扩展安全管理术语
- 补充术语之间的关联关系
