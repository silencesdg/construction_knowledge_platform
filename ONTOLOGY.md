# 📐 本体论详细设计

**版本**: v1.0
**最后更新**: 2026-03-12

---

## 一、本体元信息

| 属性 | 值 |
|------|-----|
| 本体URI | http://construction.org/ontology# |
| 命名空间前缀 | con |
| 版本 | 1.0 |
| 本体语言 | OWL 2 DL |
| 描述逻辑 | SHOIN(D) |

---

## 二、导入的标准本体

```
# 建筑信息模型
IFC 4 ADD1 Ontology: http://www.buildingsmart-tech.org/ifcOWL/IFC4_ADD1

# 建筑传感器与设备
Brick Schema: https://brickschema.org/schema/Brick

# 物理量单位
QUDT: http://qudt.org/schema/qudt

# 简单知识组织系统
SKOS: http://www.w3.org/2004/02/skos/core#
```

---

## 三、核心类层次（OWL Class Hierarchy）

### 3.1 实体类（Entity）

```turtle
# 建筑空间
con:BuildingSpace a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "建筑空间"@zh .

con:Room a owl:Class ;
    rdfs:subClassOf con:BuildingSpace ;
    rdfs:label "房间"@zh .

con:Corridor a owl:Class ;
    rdfs:subClassOf con:BuildingSpace ;
    rdfs:label "走廊"@zh .

con:ElevatorHall a owl:Class ;
    rdfs:subClassOf con:BuildingSpace ;
    rdfs:label "电梯厅"@zh .

# 建筑构件
con:BuildingElement a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "建筑构件"@zh .

# 结构构件
con:StructuralElement a owl:Class ;
    rdfs:subClassOf con:BuildingElement ;
    rdfs:label "结构构件"@zh .

con:Foundation a owl:Class ;
    rdfs:subClassOf con:StructuralElement ;
    rdfs:label "基础"@zh .

con:Column a owl:Class ;
    rdfs:subClassOf con:StructuralElement ;
    rdfs:label "柱"@zh .

con:Beam a owl:Class ;
    rdfs:subClassOf con:StructuralElement ;
    rdfs:label "梁"@zh .

con:MainBeam a owl:Class ;
    rdfs:subClassOf con:Beam ;
    rdfs:label "主梁"@zh .

con:SecondaryBeam a owl:Class ;
    rdfs:subClassOf con:Beam ;
    rdfs:label "次梁"@zh .

con:CouplingBeam a owl:Class ;
    rdfs:subClassOf con:Beam ;
    rdfs:label "连梁"@zh .

con:Slab a owl:Class ;
    rdfs:subClassOf con:StructuralElement ;
    rdfs:label "板"@zh .

con:FloorSlab a owl:Class ;
    rdfs:subClassOf con:Slab ;
    rdfs:label "楼板"@zh .

con:RoofSlab a owl:Class ;
    rdfs:subClassOf con:Slab ;
    rdfs:label "屋面板"@zh .

con:ShearWall a owl:Class ;
    rdfs:subClassOf con:StructuralElement ;
    rdfs:label "剪力墙"@zh .

# 建筑围护构件
con:EnclosureElement a owl:Class ;
    rdfs:subClassOf con:BuildingElement ;
    rdfs:label "建筑围护构件"@zh .

con:ExteriorWall a owl:Class ;
    rdfs:subClassOf con:EnclosureElement ;
    rdfs:label "外墙"@zh .

con:InteriorWall a owl:Class ;
    rdfs:subClassOf con:EnclosureElement ;
    rdfs:label "内墙"@zh .

con:Door a owl:Class ;
    rdfs:subClassOf con:EnclosureElement ;
    rdfs:label "门"@zh .

con:Window a owl:Class ;
    rdfs:subClassOf con:EnclosureElement ;
    rdfs:label "窗"@zh .

# 机电构件
con:MEPElement a owl:Class ;
    rdfs:subClassOf con:BuildingElement ;
    rdfs:label "机电构件"@zh .

con:Pipe a owl:Class ;
    rdfs:subClassOf con:MEPElement ;
    rdfs:label "管道"@zh .

con:Duct a owl:Class ;
    rdfs:subClassOf con:MEPElement ;
    rdfs:label "风管"@zh .

con:Wire a owl:Class ;
    rdfs:subClassOf con:MEPElement ;
    rdfs:label "线路"@zh .

con:Equipment a owl:Class ;
    rdfs:subClassOf con:MEPElement ;
    rdfs:label "设备"@zh .

con:HVACEquipment a owl:Class ;
    rdfs:subClassOf con:Equipment ;
    rdfs:label "空调设备"@zh .

con:ElectricalEquipment a owl:Class ;
    rdfs:subClassOf con:Equipment ;
    rdfs:label "电气设备"@zh .

con:FireProtectionEquipment a owl:Class ;
    rdfs:subClassOf con:Equipment ;
    rdfs:label "消防设备"@zh .
```

### 3.2 材料类（Material）

```turtle
con:Material a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "材料"@zh .

con:Concrete a owl:Class ;
    rdfs:subClassOf con:Material ;
    rdfs:label "混凝土"@zh .

con:ConcreteStrengthGrade a owl:Class ;
    rdfs:subClassOf con:Concrete ;
    rdfs:label "混凝土强度等级"@zh .

con:C30 a owl:Class ;
    rdfs:subClassOf con:ConcreteStrengthGrade ;
    rdfs:label "C30"@zh .

con:C35 a owl:Class ;
    rdfs:subClassOf con:ConcreteStrengthGrade ;
    rdfs:label "C35"@zh .

con:C40 a owl:Class ;
    rdfs:subClassOf con:ConcreteStrengthGrade ;
    rdfs:label "C40"@zh .

con:Rebar a owl:Class ;
    rdfs:subClassOf con:Material ;
    rdfs:label "钢筋"@zh .

con:RebarGrade a owl:Class ;
    rdfs:subClassOf con:Rebar ;
    rdfs:label "钢筋等级"@zh .

con:HRB400E a owl:Class ;
    rdfs:subClassOf con:RebarGrade ;
    rdfs:label "HRB400E"@zh .
```

---

## 四、对象属性（Object Properties）

### 4.1 空间关系属性（Spatial Relationships）

```turtle
# === 包容关系 ===
con:contains a owl:ObjectProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingElement ;
    rdfs:label "包含构件"@zh ;
    rdfs:comment "空间包含构件的关系，对应IFC的IfcRelContainedInSpatialStructure"@zh .

con:locatedIn a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:BuildingSpace ;
    owl:inverseOf con:contains ;
    rdfs:label "位于"@zh .

# === 相邻关系 ===
con:adjacentTo a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    rdfs:label "相邻"@zh ;
    rdfs:comment "空间之间的相邻关系，如两间房间相邻"@zh .

con:sharesBoundaryWith a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain [ owl:unionOf ( con:BuildingSpace con:BuildingElement ) ] ;
    rdfs:range [ owl:unionOf ( con:BuildingSpace con:BuildingElement ) ] ;
    rdfs:label "共享边界"@zh .

# === 垂直关系 ===
con:above a owl:ObjectProperty , owl:AsymmetricProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    rdfs:label "在...之上"@zh ;
    rdfs:comment "空间垂直关系，楼上在楼上之上"@zh .

con:below a owl:ObjectProperty , owl:AsymmetricProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    owl:inverseOf con:above ;
    rdfs:label "在...之下"@zh .

# === 拓扑关系 ===
con:intersects a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:BuildingElement ;
    rdfs:label "相交"@zh ;
    rdfs:comment "构件几何相交"@zh .

con:separatedFrom a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    rdfs:label "分离于"@zh .

# === 连接关系（对应IFC的IfcRelConnects系列）===
con:connectedTo a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:BuildingElement ;
    rdfs:label "连接到"@zh ;
    rdfs:comment "构件之间的物理连接，如梁柱连接"@zh .

con:connectsStructuralTo a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:StructuralElement ;
    rdfs:range con:StructuralElement ;
    rdfs:subPropertyOf con:connectedTo ;
    rdfs:label "结构连接到"@zh .
```

### 4.2 组成关系属性（Composition Relationships）

```turtle
# === 聚合关系 ===
con:hasComponent a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:BuildingElement ;
    rdfs:label "包含构件"@zh ;
    rdfs:comment "构件的组成关系，如墙包含多个砖块"@zh ;
    owl:transitive true .

con:partOf a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:BuildingElement ;
    owl:inverseOf con:hasComponent ;
    rdfs:label "是...的一部分"@zh .

# === 层级聚合关系 ===
con:aggregates a owl:ObjectProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    rdfs:label "聚合"@zh ;
    rdfs:comment "空间层级关系，如楼层聚合房间，建筑聚合楼层"@zh ;
    owl:transitive true .

con:aggregatedBy a owl:ObjectProperty ;
    rdfs:domain con:BuildingSpace ;
    rdfs:range con:BuildingSpace ;
    owl:inverseOf con:aggregates ;
    rdfs:label "被...聚合"@zh .

# === 材料关系 ===
con:madeOf a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:Material ;
    rdfs:label "由...制成"@zh ;
    rdfs:comment "构件与材料的关系，如梁由C30混凝土制成"@zh .

con:usedIn a owl:ObjectProperty ;
    rdfs:domain con:Material ;
    rdfs:range con:BuildingElement ;
    owl:inverseOf con:madeOf ;
    rdfs:label "用于"@zh .

# === 材料配比关系 ===
con:hasMaterialMix a owl:ObjectProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range con:Material ;
    rdfs:label "包含材料"@zh ;
    rdfs:comment "混凝土配比关系，如C30包含水泥、砂、石子等"@zh .

con:hasMixRatio a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:decimal ;
    rdfs:label "配比"@zh ;
    qudt:unit qudt:percent .

# === 钢筋布置关系 ===
con:hasRebar a owl:ObjectProperty ;
    rdfs:domain [ owl:unionOf ( con:Beam con:Column con:Slab con:ShearWall ) ] ;
    rdfs:range con:Rebar ;
    rdfs:label "配置钢筋"@zh ;
    rdfs:comment "钢筋混凝土构件与钢筋的关系"@zh .

con:longitudinalRebar a owl:ObjectProperty ;
    rdfs:subPropertyOf con:hasRebar ;
    rdfs:label "纵向钢筋"@zh .

con:transverseRebar a owl:ObjectProperty ;
    rdfs:subPropertyOf con:hasRebar ;
    rdfs:label "横向钢筋"@zh ;
    rdfs:comment "箍筋或分布筋"@zh .

# === 安装关系 ===
con:installedIn a owl:ObjectProperty ;
    rdfs:domain [ owl:unionOf ( con:Door con:Window con:Equipment ) ] ;
    rdfs:range con:Wall ;
    rdfs:label "安装在"@zh ;
    rdfs:comment "门窗设备安装在墙体上的关系"@zh .

con:mountedOn a owl:ObjectProperty ;
    rdfs:domain con:Equipment ;
    rdfs:range con:BuildingElement ;
    rdfs:label "安装在...上"@zh .

# === 特征关系 ===
con:hasFeature a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:Feature ;
    rdfs:label "具有特征"@zh ;
    rdfs:comment "构件的特征，如开口、凹槽等"@zh .

con:hasOpening a owl:ObjectProperty ;
    rdfs:subPropertyOf con:hasFeature ;
    rdfs:domain con:Wall ;
    rdfs:range con:Opening ;
    rdfs:label "具有开口"@zh ;
    rdfs:comment "墙体的门窗洞口"@zh .
```

### 4.3 文档关系属性（Document Relationships）

```turtle
# === 表示关系 ===
con:representedBy a owl:ObjectProperty ;
    rdfs:domain con:Entity ;
    rdfs:range con:Drawing ;
    rdfs:label "由...表示"@zh ;
    rdfs:comment "实体在图纸中的表示"@zh .

con:represents a owl:ObjectProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range con:Entity ;
    owl:inverseOf con:representedBy ;
    rdfs:label "表示"@zh .

# === 引用关系 ===
con:referencedBy a owl:ObjectProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range con:BIMModel ;
    rdfs:label "被...引用"@zh ;
    owl:inverseOf con:references ;
    rdfs:comment "图纸被BIM模型引用"@zh .

con:references a owl:ObjectProperty ;
    rdfs:domain con:BIMModel ;
    rdfs:range con:Drawing ;
    rdfs:label "引用"@zh .

con:crossReferences a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range con:Drawing ;
    rdfs:label "交叉引用"@zh ;
    rdfs:comment "图纸之间的相互引用"@zh .

# === 规范关系 ===
con:compliesWith a owl:ObjectProperty ;
    rdfs:domain con:Entity ;
    rdfs:range con:StandardDocument ;
    rdfs:label "符合...规范"@zh ;
    rdfs:comment "构件或设计符合特定规范要求"@zh .

con:enforcedBy a owl:ObjectProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range con:Entity ;
    owl:inverseOf con:compliesWith ;
    rdfs:label "约束"@zh .

con:violates a owl:ObjectProperty ;
    rdfs:domain con:Entity ;
    rdfs:range con:StandardDocument ;
    rdfs:label "违反...规范"@zh .

# === 计算关系 ===
con:calculatedBy a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:CalculationSheet ;
    rdfs:label "由...计算"@zh ;
    rdfs:comment "构件的计算书关系"@zh .

con:calculates a owl:ObjectProperty ;
    rdfs:domain con:CalculationSheet ;
    rdfs:range con:BuildingElement ;
    owl:inverseOf con:calculatedBy ;
    rdfs:label "计算"@zh .

# === 属性定义关系 ===
con:hasPropertySet a owl:ObjectProperty ;
    rdfs:domain con:Entity ;
    rdfs:range con:PropertySet ;
    rdfs:label "具有属性集"@zh ;
    rdfs:comment "对应IFC的IfcRelDefinesByProperties"@zh .

con:definesPropertyOf a owl:ObjectProperty ;
    rdfs:domain con:PropertySet ;
    rdfs:range con:Entity ;
    owl:inverseOf con:hasPropertySet ;
    rdfs:label "定义...的属性"@zh .

# === 文档记录关系 ===
con:documentedIn a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:ConstructionDocument ;
    rdfs:label "记录在...中"@zh .

con:documents a owl:ObjectProperty ;
    rdfs:domain con:ConstructionDocument ;
    rdfs:range con:Activity ;
    owl:inverseOf con:documentedIn ;
    rdfs:label "记录"@zh .

# === 版本控制关系 ===
con:hasVersion a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Document ;
    rdfs:label "有版本"@zh ;
    rdfs:comment "文档版本关系"@zh .

con:versionOf a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Document ;
    rdfs:label "是...的版本"@zh ;
    owl:inverseOf con:hasVersion .

con:previousVersion a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Document ;
    rdfs:label "前一版本"@zh .

con:nextVersion a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Document ;
    rdfs:label "后一版本"@zh .

# === 审批流程关系 ===
con:approvedBy a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Role ;
    rdfs:label "由...审批"@zh .

con:reviewedBy a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Role ;
    rdfs:label "由...审核"@zh .

con:requiresApproval a owl:ObjectProperty ;
    rdfs:domain con:Document ;
    rdfs:range con:Document ;
    rdfs:label "需要审批"@zh .
```

### 4.4 活动关系属性（Activity Relationships）

```turtle
# === 执行关系 ===
con:performedBy a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Role ;
    rdfs:label "由...执行"@zh ;
    rdfs:comment "活动的执行主体"@zh .

con:performs a owl:ObjectProperty ;
    rdfs:domain con:Role ;
    rdfs:range con:Activity ;
    owl:inverseOf con:performedBy ;
    rdfs:label "执行"@zh .

con:supervisedBy a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Role ;
    rdfs:label "由...监督"@zh ;
    rdfs:comment "活动的监督主体"@zh .

# === 作用关系 ===
con:actsOn a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Entity ;
    rdfs:label "作用于"@zh ;
    rdfs:comment "活动作用的对象，如浇筑梁"@zh .

con:produces a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:BuildingElement ;
    rdfs:label "产生"@zh ;
    rdfs:comment "活动产生的成果"@zh .

con:consumes a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Material ;
    rdfs:label "消耗"@zh ;
    rdfs:comment "活动消耗的材料"@zh .

# === 时序关系 ===
con:precedes a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "先于"@zh ;
    rdfs:comment "活动时序关系，A先于B"@zh ;
    owl:transitive true .

con:follows a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "跟随"@zh ;
    owl:inverseOf con:precedes ;
    rdfs:comment "活动时序关系，B跟随A"@zh .

con:concurrentWith a owl:ObjectProperty , owl:SymmetricProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "并发于"@zh ;
    rdfs:comment "可以同时进行的活动"@zh .

# === 依赖关系 ===
con:requires a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range [ owl:unionOf ( con:Material con:Equipment ) ] ;
    rdfs:label "需要"@zh ;
    rdfs:comment "活动需要的资源"@zh .

con:requiresActivity a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "依赖活动"@zh ;
    rdfs:comment "活动依赖的前置活动"@zh .

con:enables a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "使能"@zh ;
    rdfs:comment "A使能B，B必须在A之后"@zh .

# === 工序关系 ===
con:hasSubActivity a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    rdfs:label "包含子活动"@zh ;
    rdfs:comment "活动的分解关系"@zh .

con:subActivityOf a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Activity ;
    owl:inverseOf con:hasSubActivity ;
    rdfs:label "是...的子活动"@zh .

con:hasWorkProcedure a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:WorkProcedure ;
    rdfs:label "有工序"@zh ;
    rdfs:comment "活动遵循的施工工序"@zh .

# === 质量检查关系 ===
con:inspectedBy a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Role ;
    rdfs:label "由...检验"@zh .

con:hasInspection a owl:ObjectProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range con:InspectionRecord ;
    rdfs:label "有检验记录"@zh .

con:hasQualityCheck a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:QualityCheck ;
    rdfs:label "有质量检查"@zh .

# === 安全关系 ===
con:hasSafetyRisk a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:SafetyRisk ;
    rdfs:label "有安全风险"@zh .

con:hasSafetyMeasure a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:SafetyMeasure ;
    rdfs:label "有安全措施"@zh .

# === 资源分配关系 ===
con:allocates a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Resource ;
    rdfs:label "分配资源"@zh .

con:allocatedFor a owl:ObjectProperty ;
    rdfs:domain con:Resource ;
    rdfs:range con:Activity ;
    owl:inverseOf con:allocates ;
    rdfs:label "分配给"@zh .
```

### 4.5 问题关系属性（Issue Relationships）

```turtle
# === 检测关系 ===
con:detectedBy a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range [ owl:unionOf ( con:Role con:System ) ] ;
    rdfs:label "由...检测"@zh ;
    rdfs:comment "问题的检测主体，可以是人工或AI系统"@zh .

con:detected a owl:ObjectProperty ;
    rdfs:domain [ owl:unionOf ( con:Role con:System ) ] ;
    rdfs:range con:Issue ;
    owl:inverseOf con:detectedBy ;
    rdfs:label "检测"@zh .

con:detectedAt a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Activity ;
    rdfs:label "在...检测"@zh ;
    rdfs:comment "在哪个活动中检测到问题"@zh .

# === 关联关系 ===
con:relatesTo a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Entity ;
    rdfs:label "关联到"@zh ;
    rdfs:comment "问题关联的实体，如某根梁有问题"@zh .

con:involves a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:BuildingElement ;
    rdfs:subPropertyOf con:relatesTo ;
    rdfs:label "涉及"@zh .

# === 规范关系 ===
con:basedOn a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:StandardDocument ;
    rdfs:label "基于"@zh ;
    rdfs:comment "问题基于的规范或标准"@zh .

con:violatedBy a owl:ObjectProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range con:Issue ;
    owl:inverseOf con:basedOn ;
    rdfs:label "被...违反"@zh .

con:hasViolationType a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:ViolationType ;
    rdfs:label "违规类型"@zh ;
    rdfs:comment "如尺寸偏差、材料不符等"@zh .

# === 解决关系 ===
con:resolvedBy a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Activity ;
    rdfs:label "由...解决"@zh ;
    rdfs:comment "解决问题所需的活动"@zh .

con:resolves a owl:ObjectProperty ;
    rdfs:domain con:Activity ;
    rdfs:range con:Issue ;
    owl:inverseOf con:resolvedBy ;
    rdfs:label "解决"@zh .

con:hasSolution a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Solution ;
    rdfs:label "有解决方案"@zh .

con:hasResolution a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Resolution ;
    rdfs:label "有处理记录"@zh .

# === 严重程度关系 ===
con:hasSeverity a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Severity ;
    rdfs:label "严重程度"@zh ;
    rdfs:comment "问题的严重性等级"@zh .

con:hasPriority a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Priority ;
    rdfs:label "优先级"@zh .

# === 状态关系 ===
con:hasStatus a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:IssueStatus ;
    rdfs:label "状态"@zh ;
    rdfs:comment "问题的当前状态：待处理、处理中、已解决、已关闭"@zh .

con:assignedTo a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Role ;
    rdfs:label "分配给"@zh ;
    rdfs:comment "问题分配给谁处理"@zh .

# === 级联影响关系 ===
con:causes a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Issue ;
    rdfs:label "导致"@zh ;
    rdfs:comment "问题导致其他问题"@zh .

con:causedBy a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Issue ;
    owl:inverseOf con:causes ;
    rdfs:label "由...导致"@zh .

con:impacts a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range [ owl:unionOf ( con:BuildingElement con:Activity con:Cost ) ] ;
    rdfs:label "影响"@zh ;
    rdfs:comment "问题影响的实体、活动或成本"@zh .

# === 验证关系 ===
con:requiresVerification a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Activity ;
    rdfs:label "需要验证"@zh ;
    rdfs:comment "问题修复后需要验证"@zh .

con:verifiedBy a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Role ;
    rdfs:label "由...验证"@zh .

con:hasVerificationResult a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:VerificationResult ;
    rdfs:label "验证结果"@zh .

# === 文档关系 ===
con:documentedInIssue a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Document ;
    rdfs:label "记录在...中"@zh ;
    rdfs:comment "问题记录在哪个文档中"@zh .

con:hasIssuePhoto a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Photo ;
    rdfs:label "有问题照片"@zh .

con:hasIssueSketch a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Sketch ;
    rdfs:label "有问题示意图"@zh .

# === 成本关系 ===
con:hasCostImpact a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:Cost ;
    rdfs:label "有成本影响"@zh .

con:hasScheduleImpact a owl:ObjectProperty ;
    rdfs:domain con:Issue ;
    rdfs:range con:ScheduleDelay ;
    rdfs:label "有工期影响"@zh .
```

---

## 五、数据属性（Data Properties）

### 5.1 构件几何属性（Geometric Properties）

```turtle
# === 基本尺寸 ===
con:hasLength a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "长度"@zh ;
    rdfs:comment "构件长度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasWidth a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "宽度"@zh ;
    rdfs:comment "构件宽度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasHeight a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "高度"@zh ;
    rdfs:comment "构件高度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasDepth a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "深度"@zh ;
    rdfs:comment "构件深度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasThickness a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "厚度"@zh ;
    rdfs:comment "构件厚度（毫米），用于墙、板等薄壁构件"@zh ;
    qudt:unit qudt:millimeter .

con:hasDiameter a owl:DatatypeProperty ;
    rdfs:domain con:Column ;
    rdfs:range xsd:decimal ;
    rdfs:label "直径"@zh ;
    rdfs:comment "圆形柱直径（毫米）"@zh ;
    qudt:unit qudt:millimeter .

# === 梁专用属性 ===
con:hasSpan a owl:DatatypeProperty ;
    rdfs:domain con:Beam ;
    rdfs:range xsd:decimal ;
    rdfs:label "跨度"@zh ;
    rdfs:comment "梁的跨度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasBeamWidth a owl:DatatypeProperty ;
    rdfs:domain con:Beam ;
    rdfs:range xsd:decimal ;
    rdfs:label "梁宽"@zh ;
    rdfs:comment "梁截面宽度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

con:hasBeamHeight a owl:DatatypeProperty ;
    rdfs:domain con:Beam ;
    rdfs:range xsd:decimal ;
    rdfs:label "梁高"@zh ;
    rdfs:comment "梁截面高度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

con:hasBeamSlope a owl:DatatypeProperty ;
    rdfs:domain con:Beam ;
    rdfs:range xsd:decimal ;
    rdfs:label "梁坡度"@zh ;
    rdfs:comment "梁坡度（度）"@zh ;
    qudt:unit qudt:degreeAngle .

# === 柱专用属性 ===
con:hasColumnHeight a owl:DatatypeProperty ;
    rdfs:domain con:Column ;
    rdfs:range xsd:decimal ;
    rdfs:label "柱高"@zh ;
    rdfs:comment "柱净高（米）"@zh ;
    qudt:unit qudt:meter .

con:hasColumnSectionWidth a owl:DatatypeProperty ;
    rdfs:domain con:Column ;
    rdfs:range xsd:decimal ;
    rdfs:label "柱截面宽"@zh ;
    rdfs:comment "柱截面宽度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

con:hasColumnSectionDepth a owl:DatatypeProperty ;
    rdfs:domain con:Column ;
    rdfs:range xsd:decimal ;
    rdfs:label "柱截面深"@zh ;
    rdfs:comment "柱截面高度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

# === 板专用属性 ===
con:hasSlabThickness a owl:DatatypeProperty ;
    rdfs:domain con:Slab ;
    rdfs:range xsd:decimal ;
    rdfs:label "板厚"@zh ;
    rdfs:comment "板厚度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

con:hasSlabArea a owl:DatatypeProperty ;
    rdfs:domain con:Slab ;
    rdfs:range xsd:decimal ;
    rdfs:label "板面积"@zh ;
    rdfs:comment "板面积（平方米）"@zh ;
    qudt:unit qudt:squareMeter .

# === 墙专用属性 ===
con:hasWallThickness a owl:DatatypeProperty ;
    rdfs:domain con:ShearWall ;
    rdfs:range xsd:decimal ;
    rdfs:label "墙厚"@zh ;
    rdfs:comment "剪力墙厚度（毫米）"@zh ;
    qudt:unit qudt:millimeter .

con:hasWallHeight a owl:DatatypeProperty ;
    rdfs:domain con:ShearWall ;
    rdfs:range xsd:decimal ;
    rdfs:label "墙高"@zh ;
    rdfs:comment "剪力墙高度（米）"@zh ;
    qudt:unit qudt:meter .

con:hasWallLength a owl:DatatypeProperty ;
    rdfs:domain con:ShearWall ;
    rdfs:range xsd:decimal ;
    rdfs:label "墙长"@zh ;
    rdfs:comment "剪力墙长度（米）"@zh ;
    qudt:unit qudt:meter .

# === 几何属性：体积与面积 ===
con:hasVolume a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "体积"@zh ;
    rdfs:comment "构件体积（立方米）"@zh ;
    qudt:unit qudt:cubicMeter .

con:hasSurfaceArea a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "表面积"@zh ;
    rdfs:comment "构件表面积（平方米）"@zh ;
    qudt:unit qudt:squareMeter .

con:hasWeight a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "重量"@zh ;
    rdfs:comment "构件重量（吨）"@zh ;
    qudt:unit qudt:tonMetric .

# === 位置属性 ===
con:hasX a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "X坐标"@zh ;
    rdfs:comment "X轴坐标（米）"@zh ;
    qudt:unit qudt:meter .

con:hasY a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "Y坐标"@zh ;
    rdfs:comment "Y轴坐标（米）"@zh ;
    qudt:unit qudt:meter .

con:hasZ a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "Z坐标"@zh ;
    rdfs:comment "Z轴坐标（米），标高"@zh ;
    qudt:unit qudt:meter .

con:hasElevation a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "标高"@zh ;
    rdfs:comment "构件底部标高（米）"@zh ;
    qudt:unit qudt:meter .

con:hasTopElevation a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "顶部标高"@zh ;
    rdfs:comment "构件顶部标高（米）"@zh ;
    qudt:unit qudt:meter .

# === 倾斜属性 ===
con:hasAzimuth a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "方位角"@zh ;
    rdfs:comment "构件方位角（度），从正北顺时针"@zh ;
    qudt:unit qudt:degreeAngle .

con:hasPitch a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "俯仰角"@zh ;
    rdfs:comment "构件俯仰角（度）"@zh ;
    qudt:unit qudt:degreeAngle .

con:hasRoll a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "滚动角"@zh ;
    rdfs:comment "构件滚动角（度）"@zh ;
    qudt:unit qudt:degreeAngle .

# === 数量属性 ===
con:hasQuantity a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:integer ;
    rdfs:label "数量"@zh ;
    rdfs:comment "构件数量（个）"@zh .

con:hasIndex a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:string ;
    rdfs:label "构件编号"@zh ;
    rdfs:comment "构件编号，如KL-1-1"@zh .

# === 承载力属性 ===
con:hasDesignLoad a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "设计荷载"@zh ;
    rdfs:comment "设计荷载（kN或kN/m²）"@zh ;
    qudt:unit qudt:kiloNewton .

con:hasUltimateLoad a owl:DatatypeProperty ;
    rdfs:domain con:BuildingElement ;
    rdfs:range xsd:decimal ;
    rdfs:label "极限承载力"@zh ;
    rdfs:comment "极限承载力（kN）"@zh ;
    qudt:unit qudt:kiloNewton .
```

### 5.2 材料属性（Material Properties）

```turtle
# === 混凝土强度属性 ===
con:hasCompressiveStrength a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "抗压强度"@zh ;
    rdfs:comment "混凝土立方体抗压强度（MPa），如C30为30MPa"@zh ;
    qudt:unit qudt:megaPa .

con:hasTensileStrength a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "抗拉强度"@zh ;
    rdfs:comment "混凝土抗拉强度（MPa）"@zh ;
    qudt:unit qudt:megaPa .

con:hasFlexuralStrength a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "抗折强度"@zh ;
    rdfs:comment "混凝土抗折强度（MPa）"@zh ;
    qudt:unit qudt:megaPa .

# === 混凝土弹性属性 ===
con:hasModulusOfElasticity a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "弹性模量"@zh ;
    rdfs:comment "混凝土弹性模量Ec（GPa）"@zh ;
    qudt:unit qudt:gigaPa .

con:hasPoissonRatio a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "泊松比"@zh ;
    rdfs:comment "混凝土泊松比，通常为0.2"@zh .

# === 混凝土密度属性 ===
con:hasDensity a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "密度"@zh ;
    rdfs:comment "混凝土密度（kg/m³）"@zh ;
    qudt:unit qudt:kilogramPerCubicMeter .

con:hasUnitWeight a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "容重"@zh ;
    rdfs:comment "混凝土容重（kN/m³）"@zh ;
    qudt:unit qudt:kiloNewtonPerCubicMeter .

# === 混凝土耐久性属性 ===
con:hasWaterCementRatio a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "水灰比"@zh ;
    rdfs:comment "水灰比（无量纲）"@zh .

con:hasSlump a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:decimal ;
    rdfs:label "坍落度"@zh ;
    rdfs:comment "混凝土坍落度（mm）"@zh ;
    qudt:unit qudt:millimeter .

con:hasCuringAge a owl:DatatypeProperty ;
    rdfs:domain con:Concrete ;
    rdfs:range xsd:integer ;
    rdfs:label "养护龄期"@zh ;
    rdfs:comment "养护龄期（天）"@zh ;
    qudt:unit qudt:day .

# === 钢筋强度属性 ===
con:hasYieldStrength a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "屈服强度"@zh ;
    rdfs:comment "钢筋屈服强度fy（MPa），如HRB400为400MPa"@zh ;
    qudt:unit qudt:megaPa .

con:hasUltimateStrength a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "抗拉强度"@zh ;
    rdfs:comment "钢筋抗拉强度fuk（MPa）"@zh ;
    qudt:unit qudt:megaPa .

con:hasElongation a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "伸长率"@zh ;
    rdfs:comment "钢筋断后伸长率（%）"@zh ;
    qudt:unit qudt:percent .

# === 钢筋几何属性 ===
con:hasDiameter a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "直径"@zh ;
    rdfs:comment "钢筋直径（mm）"@zh ;
    qudt:unit qudt:millimeter .

con:hasRebarSpacing a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "间距"@zh ;
    rdfs:comment "钢筋间距（mm）"@zh ;
    qudt:unit qudt:millimeter .

con:hasRebarCount a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:integer ;
    rdfs:label "根数"@zh ;
    rdfs:comment "钢筋根数（根）"@zh .

con:hasRebarArea a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "面积"@zh ;
    rdfs:comment "钢筋截面积（mm²）"@zh ;
    qudt:unit qudt:squareMilliMeter .

# === 钢筋弹性属性 ===
con:hasModulusOfElasticitySteel a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:decimal ;
    rdfs:label "弹性模量"@zh ;
    rdfs:comment "钢筋弹性模量Es（GPa），通常为200GPa"@zh ;
    qudt:unit qudt:gigaPa .

# === 钢筋等级属性 ===
con:hasGrade a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:string ;
    rdfs:label "钢筋等级"@zh ;
    rdfs:comment "钢筋等级，如HRB400E、HPB300"@zh .

con:hasStandard a owl:DatatypeProperty ;
    rdfs:domain con:Rebar ;
    rdfs:range xsd:string ;
    rdfs:label "执行标准"@zh ;
    rdfs:comment "执行标准，如GB1499.2-2018"@zh .

# === 材料通用属性 ===
con:hasBrand a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:string ;
    rdfs:label "品牌"@zh ;
    rdfs:comment "材料品牌"@zh .

con:hasManufacturer a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:string ;
    rdfs:label "生产厂家"@zh ;
    rdfs:comment "材料生产厂家"@zh .

con:hasProductionDate a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:date ;
    rdfs:label "生产日期"@zh ;
    rdfs:comment "材料生产日期"@zh .

con:hasBatchNumber a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:string ;
    rdfs:label "批号"@zh ;
    rdfs:comment "材料批号"@zh .

con:hasInspectionNumber a owl:DatatypeProperty ;
    rdfs:domain con:Material ;
    rdfs:range xsd:string ;
    rdfs:label "检验报告号"@zh ;
    rdfs:comment "材料检验报告编号"@zh .
```

### 5.3 文档属性（Document Properties）

```turtle
# === 文档标识属性 ===
con:hasDocumentID a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "文档编号"@zh ;
    rdfs:comment "文档唯一编号"@zh .

con:hasDrawingNumber a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:string ;
    rdfs:label "图纸编号"@zh ;
    rdfs:comment "图纸编号，如建施-01"@zh .

con:hasSheetNumber a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:string ;
    rdfs:label "图号"@zh ;
    rdfs:comment "图号"@zh .

con:hasTitle a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "标题"@zh ;
    rdfs:comment "文档标题"@zh .

con:hasTitleEn a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "英文标题"@zh ;
    rdfs:comment "文档英文标题"@zh .

# === 版本控制属性 ===
con:hasVersion a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "版本"@zh ;
    rdfs:comment "文档版本号，如V1.0"@zh .

con:hasRevisionNumber a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "修订号"@zh ;
    rdfs:comment "修订号，如Rev.01"@zh .

con:hasEffectiveDate a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:date ;
    rdfs:label "生效日期"@zh ;
    rdfs:comment "规范生效日期"@zh .

con:hasExpiryDate a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:date ;
    rdfs:label "废止日期"@zh ;
    rdfs:comment "规范废止日期"@zh .

# === 文档创建属性 ===
con:hasCreationDate a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:dateTime ;
    rdfs:label "创建时间"@zh ;
    rdfs:comment "文档创建时间"@zh .

con:hasLastModified a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:dateTime ;
    rdfs:label "修改时间"@zh ;
    rdfs:comment "文档最后修改时间"@zh .

con:hasAuthor a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "作者"@zh ;
    rdfs:comment "文档作者"@zh .

con:hasCreator a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "创建者"@zh ;
    rdfs:comment "文档创建者"@zh .

# === 文档格式属性 ===
con:hasFormat a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "格式"@zh ;
    rdfs:comment "文档格式，如DWG、PDF、IFC、DOCX"@zh .

con:hasFileSize a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:decimal ;
    rdfs:label "文件大小"@zh ;
    rdfs:comment "文件大小（MB）"@zh ;
    qudt:unit qudt:megaByte .

con:hasPageCount a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:integer ;
    rdfs:label "页数"@zh ;
    rdfs:comment "图纸页数"@zh .

# === 规范文档属性 ===
con:hasStandardCode a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:string ;
    rdfs:label "标准编号"@zh ;
    rdfs:comment "国家标准编号，如GB50010-2010"@zh .

con:hasStandardName a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:string ;
    rdfs:label "标准名称"@zh ;
    rdfs:comment "标准名称"@zh .

con:hasStandardType a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:string ;
    rdfs:label "标准类型"@zh ;
    rdfs:comment "标准类型：GB、JGJ、CJJ等"@zh .

con:hasMandatoryProvisions a owl:DatatypeProperty ;
    rdfs:domain con:StandardDocument ;
    rdfs:range xsd:string ;
    rdfs:label "强制性条文"@zh ;
    rdfs:comment "规范中的强制性条文编号"@zh .

# === 图纸属性 ===
con:hasScale a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:string ;
    rdfs:label "比例尺"@zh ;
    rdfs:comment "图纸比例尺，如1:100、1:500"@zh .

con:hasDrawingType a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:string ;
    rdfs:label "图纸类型"@zh ;
    rdfs:comment "图纸类型：建筑、结构、机电、给排水等"@zh .

con:hasDrawingStage a owl:DatatypeProperty ;
    rdfs:domain con:Drawing ;
    rdfs:range xsd:string ;
    rdfs:label "图纸阶段"@zh ;
    rdfs:comment "图纸阶段：方案、初设、施工图"@zh .

# === BIM模型属性 ===
con:hasModelLevel a owl:DatatypeProperty ;
    rdfs:domain con:BIMModel ;
    rdfs:range xsd:string ;
    rdfs:label "模型深度"@zh ;
    rdfs:comment "BIM模型深度：LOD100-500"@zh .

con:hasModelVersion a owl:DatatypeProperty ;
    rdfs:domain con:BIMModel ;
    rdfs:range xsd:string ;
    rdfs:label "模型版本"@zh ;
    rdfs:comment "BIM模型版本号"@zh .

con:hasSoftware a owl:DatatypeProperty ;
    rdfs:domain con:BIMModel ;
    rdfs:range xsd:string ;
    rdfs:label "软件"@zh ;
    rdfs:comment "创建BIM模型的软件，如Revit、Archicad"@zh .

# === 文档访问属性 ===
con:hasAccessLevel a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "访问级别"@zh ;
    rdfs:comment "访问级别：公开、内部、机密"@zh .

con:hasDownloadCount a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:integer ;
    rdfs:label "下载次数"@zh ;
    rdfs:comment "文档下载次数"@zh .

con:hasViewCount a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:integer ;
    rdfs:label "浏览次数"@zh ;
    rdfs:comment "文档浏览次数"@zh .

# === 文档状态属性 ===
con:hasStatus a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "状态"@zh ;
    rdfs:comment "文档状态：草稿、待审、已审、发布、废止"@zh .

con:hasApprovalDate a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:date ;
    rdfs:label "审批日期"@zh ;
    rdfs:comment "文档审批通过日期"@zh .

con:hasApprovalStatus a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "审批状态"@zh ;
    rdfs:comment "文档审批状态：待审、通过、驳回"@zh .

# === 文档标签属性 ===
con:hasKeyword a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "关键词"@zh ;
    rdfs:comment "文档关键词"@zh .

con:hasTag a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "标签"@zh ;
    rdfs:comment "文档标签"@zh .

# === 文档描述属性 ===
con:hasDescription a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "描述"@zh ;
    rdfs:comment "文档描述"@zh .

con:hasAbstract a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "摘要"@zh ;
    rdfs:comment "文档摘要"@zh .

con:hasNotes a owl:DatatypeProperty ;
    rdfs:domain con:Document ;
    rdfs:range xsd:string ;
    rdfs:label "备注"@zh ;
    rdfs:comment "文档备注"@zh .
```

### 5.4 活动属性（Activity Properties）

```turtle
# === 活动时间属性 ===
con:hasStartTime a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:dateTime ;
    rdfs:label "开始时间"@zh ;
    rdfs:comment "活动计划开始时间"@zh .

con:hasActualStartTime a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:dateTime ;
    rdfs:label "实际开始时间"@zh ;
    rdfs:comment "活动实际开始时间"@zh .

con:hasEndTime a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:dateTime ;
    rdfs:label "结束时间"@zh ;
    rdfs:comment "活动计划结束时间"@zh .

con:hasActualEndTime a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:dateTime ;
    rdfs:label "实际结束时间"@zh ;
    rdfs:comment "活动实际结束时间"@zh .

con:hasDuration a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "计划工期"@zh ;
    rdfs:comment "活动计划工期（小时）"@zh ;
    qudt:unit qudt:hour .

con:hasActualDuration a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "实际工期"@zh ;
    rdfs:comment "活动实际工期（小时）"@zh ;
    qudt:unit qudt:hour .

con:hasRemainingDuration a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "剩余工期"@zh ;
    rdfs:comment "活动剩余工期（小时）"@zh ;
    qudt:unit qudt:hour .

# === 进度属性 ===
con:hasProgress a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "进度"@zh ;
    rdfs:comment "活动完成进度（%）"@zh ;
    qudt:unit qudt:percent .

con:hasPlannedProgress a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "计划进度"@zh ;
    rdfs:comment "活动计划进度（%）"@zh ;
    qudt:unit qudt:percent .

con:hasDelayDays a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "延误天数"@zh ;
    rdfs:comment "活动延误天数（天）"@zh ;
    qudt:unit qudt:day .

# === 成本属性 ===
con:hasPlannedCost a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "计划成本"@zh ;
    rdfs:comment "活动计划成本（元）"@zh ;
    qudt:unit qudt:yuan .

con:hasActualCost a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "实际成本"@zh ;
    rdfs:comment "活动实际成本（元）"@zh ;
    qudt:unit qudt:yuan .

con:hasBudget a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "预算"@zh ;
    rdfs:comment "活动预算（元）"@zh ;
    qudt:unit qudt:yuan .

con:hasCostVariance a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "成本偏差"@zh ;
    rdfs:comment "成本偏差（元），实际-计划"@zh ;
    qudt:unit qudt:yuan .

# === 工作量属性 ===
con:hasPlannedWorkAmount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "计划工作量"@zh ;
    rdfs:comment "活动计划工作量（工日）"@zh .

con:hasActualWorkAmount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "实际工作量"@zh ;
    rdfs:comment "活动实际工作量（工日）"@zh .

con:hasWorkRemaining a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "剩余工作量"@zh ;
    rdfs:comment "活动剩余工作量（工日）"@zh .

# === 资源属性 ===
con:hasWorkerCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "用工人数"@zh ;
    rdfs:comment "活动用工人数（人）"@zh .

con:hasMachineryCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "机械台数"@zh ;
    rdfs:comment "活动机械台数（台）"@zh .

con:hasMaterialQuantity a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "材料用量"@zh ;
    rdfs:comment "活动材料用量"@zh .

# === 活动标识属性 ===
con:hasActivityID a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "活动编号"@zh ;
    rdfs:comment "活动唯一编号"@zh .

con:hasActivityName a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "活动名称"@zh ;
    rdfs:comment "活动名称"@zh .

con:hasActivityType a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "活动类型"@zh ;
    rdfs:comment "活动类型：土方、结构、装饰、机电等"@zh .

# === 活动状态属性 ===
con:hasActivityStatus a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "状态"@zh ;
    rdfs:comment "活动状态：未开始、进行中、已完成、已暂停、已取消"@zh .

con:hasPriority a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "优先级"@zh ;
    rdfs:comment "活动优先级：高、中、低"@zh .

con:hasMilestoneFlag a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:boolean ;
    rdfs:label "里程碑"@zh ;
    rdfs:comment "是否为里程碑节点"@zh .

# === 质量属性 ===
con:hasQualityScore a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:decimal ;
    rdfs:label "质量评分"@zh ;
    rdfs:comment "活动质量评分（0-100）"@zh .

con:hasInspectionCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "检查次数"@zh ;
    rdfs:comment "活动质量检查次数"@zh .

con:hasDefectCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "缺陷数量"@zh ;
    rdfs:comment "活动发现的缺陷数量"@zh .

# === 安全属性 ===
con:hasRiskLevel a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "风险等级"@zh ;
    rdfs:comment "活动安全风险等级：高、中、低"@zh .

con:hasIncidentCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "事故次数"@zh ;
    rdfs:comment "活动安全事故次数"@zh .

con:hasSafetyCheckCount a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:integer ;
    rdfs:label "安全检查次数"@zh ;
    rdfs:comment "活动安全检查次数"@zh .

# === 描述属性 ===
con:hasDescription a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "描述"@zh ;
    rdfs:comment "活动描述"@zh .

con:hasNotes a owl:DatatypeProperty ;
    rdfs:domain con:Activity ;
    rdfs:range xsd:string ;
    rdfs:label "备注"@zh ;
    rdfs:comment "活动备注"@zh .
```

### 5.5 问题属性（Issue Properties）

```turtle
# === 问题标识属性 ===
con:hasIssueID a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "问题编号"@zh ;
    rdfs:comment "问题唯一编号"@zh .

con:hasTitle a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "标题"@zh ;
    rdfs:comment "问题标题"@zh .

# === 描述属性 ===
con:hasDescription a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "描述"@zh ;
    rdfs:comment "问题详细描述"@zh .

con:hasSuggestion a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "建议"@zh ;
    rdfs:comment "问题处理建议"@zh .

con:hasRootCause a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "根因分析"@zh ;
    rdfs:comment "问题根本原因分析"@zh .

# === 时间属性 ===
con:hasCreationTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "创建时间"@zh ;
    rdfs:comment "问题创建时间"@zh .

con:hasDetectionTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "发现时间"@zh ;
    rdfs:comment "问题发现时间"@zh .

con:hasReportedTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "上报时间"@zh ;
    rdfs:comment "问题上报时间"@zh .

con:hasAssignedTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "分配时间"@zh ;
    rdfs:comment "问题分配时间"@zh .

con:hasResolvedTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "解决时间"@zh ;
    rdfs:comment "问题解决时间"@zh .

con:hasClosedTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "关闭时间"@zh ;
    rdfs:comment "问题关闭时间"@zh .

con:hasTargetResolveTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:dateTime ;
    rdfs:label "目标解决时间"@zh ;
    rdfs:comment "问题目标解决时间"@zh .

# === 时效属性 ===
con:hasAge a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "问题龄期"@zh ;
    rdfs:comment "问题存在时间（小时）"@zh ;
    qudt:unit qudt:hour .

con:hasResponseTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "响应时间"@zh ;
    rdfs:comment "首次响应时间（小时）"@zh ;
    qudt:unit qudt:hour .

con:hasResolutionTime a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "解决耗时"@zh ;
    rdfs:comment "问题解决耗时（小时）"@zh ;
    qudt:unit qudt:hour .

con:hasOverdueFlag a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:boolean ;
    rdfs:label "是否超期"@zh ;
    rdfs:comment "问题是否超期未解决"@zh .

# === 优先级属性 ===
con:hasPriority a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "优先级"@zh ;
    rdfs:comment "问题优先级：紧急、高、中、低"@zh .

con:hasPriorityScore a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "优先级评分"@zh ;
    rdfs:comment "问题优先级评分（1-5）"@zh .

# === 严重程度属性 ===
con:hasSeverity a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "严重程度"@zh ;
    rdfs:comment "问题严重程度：严重、重大、一般、轻微"@zh .

con:hasSeverityScore a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "严重程度评分"@zh ;
    rdfs:comment "问题严重程度评分（1-5）"@zh .

# === 问题状态属性 ===
con:hasStatus a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "状态"@zh ;
    rdfs:comment "问题状态：待处理、处理中、待审核、已解决、已关闭"@zh .

con:hasResolutionStatus a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "解决状态"@zh ;
    rdfs:comment "问题解决状态：待解决、已解决、无法解决、不适用"@zh .

# === 问题类型属性 ===
con:hasCategory a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "分类"@zh ;
    rdfs:comment "问题分类：质量、安全、进度、成本、设计、其他"@zh .

con:hasSubCategory a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "子分类"@zh ;
    rdfs:comment "问题子分类"@zh .

con:hasIssueType a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "问题类型"@zh ;
    rdfs:comment "问题类型：尺寸偏差、材料不符、施工缺陷等"@zh .

# === 来源属性 ===
con:hasSource a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "来源"@zh ;
    rdfs:comment "问题来源：人工检查、AI检测、现场反馈、监理通知等"@zh .

con:hasDetector a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "发现人"@zh ;
    rdfs:comment "问题发现人"@zh .

con:hasReporter a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "上报人"@zh ;
    rdfs:comment "问题上报人"@zh .

# === 位置属性 ===
con:hasLocation a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "位置"@zh ;
    rdfs:comment "问题发生位置描述"@zh .

con:hasFloor a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "楼层"@zh ;
    rdfs:comment "问题所在楼层"@zh .

con:hasCoordinateX a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "X坐标"@zh ;
    rdfs:comment "问题X坐标（米）"@zh ;
    qudt:unit qudt:meter .

con:hasCoordinateY a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "Y坐标"@zh ;
    rdfs:comment "问题Y坐标（米）"@zh ;
    qudt:unit qudt:meter .

con:hasCoordinateZ a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "Z坐标"@zh ;
    rdfs:comment "问题Z坐标（米）"@zh ;
    qudt:unit qudt:meter .

# === 影响属性 ===
con:hasCostImpact a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "成本影响"@zh ;
    rdfs:comment "问题成本影响（元）"@zh ;
    qudt:unit qudt:yuan .

con:hasScheduleImpact a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:decimal ;
    rdfs:label "工期影响"@zh ;
    rdfs:comment "问题工期影响（天）"@zh ;
    qudt:unit qudt:day .

con:hasAffectedElement a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "影响构件"@zh ;
    rdfs:comment "问题影响的构件"@zh .

con:hasAffectedCount a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "影响数量"@zh ;
    rdfs:comment "问题影响的构件数量"@zh .

# === 违规属性 ===
con:hasViolatedStandard a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "违反规范"@zh ;
    rdfs:comment "违反的规范条文"@zh .

con:hasStandardClause a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "规范条款"@zh ;
    rdfs:comment "违反的具体规范条款"@zh .

con:hasViolationValue a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "偏差值"@zh ;
    rdfs:comment "实际偏差值"@zh .

con:hasAllowedValue a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "允许值"@zh ;
    rdfs:comment "规范允许值范围"@zh .

# === 处理属性 ===
con:hasAssignee a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "负责人"@zh ;
    rdfs:comment "问题负责人"@zh .

con:hasSolution a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "解决方案"@zh ;
    rdfs:comment "问题解决方案"@zh .

con:hasResolution a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "处理记录"@zh ;
    rdfs:comment "问题处理记录"@zh .

con:hasVerificationResult a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "验证结果"@zh ;
    rdfs:comment "问题修复验证结果：合格、不合格、待验证"@zh .

# === 统计属性 ===
con:hasCommentCount a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "评论数"@zh ;
    rdfs:comment "问题评论数量"@zh .

con:hasAttachmentCount a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "附件数"@zh ;
    rdfs:comment "问题附件数量"@zh .

con:hasRelatedIssueCount a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:integer ;
    rdfs:label "关联问题数"@zh ;
    rdfs:comment "关联的问题数量"@zh .

# === 备注属性 ===
con:hasNotes a owl:DatatypeProperty ;
    rdfs:domain con:Issue ;
    rdfs:range xsd:string ;
    rdfs:label "备注"@zh ;
    rdfs:comment "问题备注"@zh .
```

---

## 六、约束与规则（Constraints & Rules）

### 6.1 完整性约束（Integrity Constraints）

```turtle
# === 构件位置约束 ===
# 每个构件必须有X坐标
[ a owl:Restriction ;
  owl:onProperty con:hasX ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:BuildingElement ;
  rdfs:comment "构件必须定义X坐标"@zh ] .

# 每个构件必须有Y坐标
[ a owl:Restriction ;
  owl:onProperty con:hasY ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:BuildingElement ;
  rdfs:comment "构件必须定义Y坐标"@zh ] .

# 每个构件必须有Z坐标（标高）
[ a owl:Restriction ;
  owl:onProperty con:hasZ ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:BuildingElement ;
  rdfs:comment "构件必须定义Z坐标（标高）"@zh ] .

# === 梁尺寸约束 ===
# 梁必须有跨度
[ a owl:Restriction ;
  owl:onProperty con:hasSpan ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Beam ;
  rdfs:comment "梁必须定义跨度"@zh ] .

# 梁必须有梁宽
[ a owl:Restriction ;
  owl:onProperty con:hasBeamWidth ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Beam ;
  rdfs:comment "梁必须定义梁宽"@zh ] .

# 梁必须有梁高
[ a owl:Restriction ;
  owl:onProperty con:hasBeamHeight ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Beam ;
  rdfs:comment "梁必须定义梁高"@zh ] .

# === 柱尺寸约束 ===
# 柱必须有柱高
[ a owl:Restriction ;
  owl:onProperty con:hasColumnHeight ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Column ;
  rdfs:comment "柱必须定义柱高"@zh ] .

# 柱必须有截面宽
[ a owl:Restriction ;
  owl:onProperty con:hasColumnSectionWidth ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Column ;
  rdfs:comment "柱必须定义截面宽"@zh ] .

# 柱必须有截面高
[ a owl:Restriction ;
  owl:onProperty con:hasColumnSectionDepth ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Column ;
  rdfs:comment "柱必须定义截面高"@zh ] .

# === 板尺寸约束 ===
# 板必须有板厚
[ a owl:Restriction ;
  owl:onProperty con:hasSlabThickness ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Slab ;
  rdfs:comment "板必须定义板厚"@zh ] .

# === 剪力墙尺寸约束 ===
# 剪力墙必须有墙厚
[ a owl:Restriction ;
  owl:onProperty con:hasWallThickness ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:ShearWall ;
  rdfs:comment "剪力墙必须定义墙厚"@zh ] .

# 剪力墙必须有墙长
[ a owl:Restriction ;
  owl:onProperty con:hasWallLength ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:ShearWall ;
  rdfs:comment "剪力墙必须定义墙长"@zh ] .

# 剪力墙必须有墙高
[ a owl:Restriction ;
  owl:onProperty con:hasWallHeight ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:ShearWall ;
  rdfs:comment "剪力墙必须定义墙高"@zh ] .

# === 材料约束 ===
# 混凝土必须有抗压强度
[ a owl:Restriction ;
  owl:onProperty con:hasCompressiveStrength ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Concrete ;
  rdfs:comment "混凝土必须定义抗压强度"@zh ] .

# 钢筋必须有屈服强度
[ a owl:Restriction ;
  owl:onProperty con:hasYieldStrength ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Rebar ;
  rdfs:comment "钢筋必须定义屈服强度"@zh ] .

# 钢筋必须有直径
[ a owl:Restriction ;
  owl:onProperty con:hasDiameter ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Rebar ;
  rdfs:comment "钢筋必须定义直径"@zh ] .

# === 文档约束 ===
# 文档必须有文档编号
[ a owl:Restriction ;
  owl:onProperty con:hasDocumentID ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Document ;
  rdfs:comment "文档必须定义文档编号"@zh ] .

# 文档必须有标题
[ a owl:Restriction ;
  owl:onProperty con:hasTitle ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Document ;
  rdfs:comment "文档必须定义标题"@zh ] .

# 规范文档必须有标准编号
[ a owl:Restriction ;
  owl:onProperty con:hasStandardCode ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:StandardDocument ;
  rdfs:comment "规范文档必须定义标准编号"@zh ] .

# === 活动约束 ===
# 活动必须有活动编号
[ a owl:Restriction ;
  owl:onProperty con:hasActivityID ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Activity ;
  rdfs:comment "活动必须定义活动编号"@zh ] .

# 活动必须有活动名称
[ a owl:Restriction ;
  owl:onProperty con:hasActivityName ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Activity ;
  rdfs:comment "活动必须定义活动名称"@zh ] .

# 活动必须有开始时间
[ a owl:Restriction ;
  owl:onProperty con:hasStartTime ;
  owl:someValuesFrom xsd:dateTime ;
  rdfs:subClassOf con:Activity ;
  rdfs:comment "活动必须定义开始时间"@zh ] .

# 活动必须有工期
[ a owl:Restriction ;
  owl:onProperty con:hasDuration ;
  owl:someValuesFrom xsd:decimal ;
  rdfs:subClassOf con:Activity ;
  rdfs:comment "活动必须定义工期"@zh ] .

# === 问题约束 ===
# 问题必须有问题编号
[ a owl:Restriction ;
  owl:onProperty con:hasIssueID ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Issue ;
  rdfs:comment "问题必须定义问题编号"@zh ] .

# 问题必须有标题
[ a owl:Restriction ;
  owl:onProperty con:hasTitle ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Issue ;
  rdfs:comment "问题必须定义标题"@zh ] .

# 问题必须有创建时间
[ a owl:Restriction ;
  owl:onProperty con:hasCreationTime ;
  owl:someValuesFrom xsd:dateTime ;
  rdfs:subClassOf con:Issue ;
  rdfs:comment "问题必须定义创建时间"@zh ] .

# 问题必须有状态
[ a owl:Restriction ;
  owl:onProperty con:hasStatus ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Issue ;
  rdfs:comment "问题必须定义状态"@zh ] .

# 问题必须有严重程度
[ a owl:Restriction ;
  owl:onProperty con:hasSeverity ;
  owl:someValuesFrom xsd:string ;
  rdfs:subClassOf con:Issue ;
  rdfs:comment "问题必须定义严重程度"@zh ] .
```

### 6.2 规范规则示例（Code Rules）

```sparql
# ===========================================
# 混凝土结构设计规范 GB50010-2010
# ===========================================

# 规则1: 梁高不小于跨度的1/10 (GB50010-2010)
# 目的: 检查梁截面高度是否满足规范要求
PREFIX con: <http://construction.org/ontology#>
PREFIX qudt: <http://qudt.org/schema/qudt>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 检查是否存在违规
ASK {
  ?beam a con:Beam ;
         con:hasSpan ?span ;
         con:hasBeamHeight ?height .
  FILTER (xsd:decimal(?height) < xsd:decimal(?span) / 10)
}

# 查询所有违规的梁
SELECT ?beam ?beamId ?span ?height ?required
WHERE {
  ?beam a con:Beam ;
         con:hasIndex ?beamId ;
         con:hasSpan ?span ;
         con:hasBeamHeight ?height .
  BIND (xsd:decimal(?span) / 10 AS ?required)
  FILTER (xsd:decimal(?height) < ?required)
}
ORDER BY ?beamId

# ===========================================
# 规则2: 柱截面最小尺寸 (GB50010-2010)
# 目的: 矩形柱截面宽度不小于300mm
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 检查柱截面宽度
SELECT ?column ?columnId ?width
WHERE {
  ?column a con:Column ;
          con:hasIndex ?columnId ;
          con:hasColumnSectionWidth ?width .
  FILTER (xsd:decimal(?width) < 300)
}
ORDER BY ?columnId

# 检查柱截面高度
SELECT ?column ?columnId ?depth
WHERE {
  ?column a con:Column ;
          con:hasIndex ?columnId ;
          con:hasColumnSectionDepth ?depth .
  FILTER (xsd:decimal(?depth) < 300)
}
ORDER BY ?columnId

# ===========================================
# 规则3: 板最小厚度 (GB50010-2010)
# 目的: 现浇楼板最小厚度
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 检查楼板厚度不小于100mm
SELECT ?slab ?slabId ?thickness
WHERE {
  ?slab a con:FloorSlab ;
        con:hasIndex ?slabId ;
        con:hasSlabThickness ?thickness .
  FILTER (xsd:decimal(?thickness) < 100)
}
ORDER BY ?slabId

# ===========================================
# 规则4: 剪力墙厚度 (GB50010-2010)
# 目的: 剪力墙厚度不小于160mm
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?wall ?wallId ?thickness
WHERE {
  ?wall a con:ShearWall ;
        con:hasIndex ?wallId ;
        con:hasWallThickness ?thickness .
  FILTER (xsd:decimal(?thickness) < 160)
}
ORDER BY ?wallId

# ===========================================
# 规则5: 混凝土强度等级 (GB50010-2010)
# 目的: 结构构件混凝土强度等级不低于C30
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 检查结构构件混凝土强度
SELECT ?element ?elementId ?strength
WHERE {
  ?element a con:StructuralElement ;
           con:hasIndex ?elementId ;
           con:madeOf ?concrete ;
           ?concrete con:hasCompressiveStrength ?strength .
  FILTER (xsd:decimal(?strength) < 30)
}
ORDER BY ?elementId

# ===========================================
# 规则6: 钢筋保护层厚度 (GB50010-2010)
# 目的: 梁柱保护层厚度不小于20mm
# 注意: 本规则需要添加钢筋保护层厚度属性
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 查询示例（待完善）
SELECT ?beam ?beamId
WHERE {
  ?beam a con:Beam ;
         con:hasIndex ?beamId .
  # 需要添加保护层厚度检查
}

# ===========================================
# 钢筋混凝土结构设计规范
# ===========================================

# 规则7: 配筋率 (GB50010-2010)
# 目的: 梁的最小配筋率不小于0.2%
# 注意: 本规则需要计算配筋率
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 查询示例（待完善）
SELECT ?beam ?beamId ?rebarRatio
WHERE {
  ?beam a con:Beam ;
         con:hasIndex ?beamId ;
         con:hasRebar ?rebar .
  # 需要计算配筋率: As/(b*h0)
}

# ===========================================
# 建筑设计防火规范 GB50016-2014
# ===========================================

# 规则8: 防火分区面积
# 目的: 高层建筑防火分区面积不大于1500㎡
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 检查防火分区面积
SELECT ?space ?spaceId ?area
WHERE {
  ?space a con:BuildingSpace ;
          con:hasIndex ?spaceId ;
          con:hasSurfaceArea ?area .
  FILTER (xsd:decimal(?area) > 1500)
}
ORDER BY ?spaceId

# ===========================================
# 施工质量验收规范
# ===========================================

# 规则9: 轴线偏差
# 目的: 构件轴线允许偏差±10mm
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 查询轴线偏差超标的构件
SELECT ?element ?elementId ?deviation
WHERE {
  ?element a con:BuildingElement ;
           con:hasIndex ?elementId ;
           con:hasAxisDeviation ?deviation .
  FILTER (xsd:decimal(?deviation) > 10)
}
ORDER BY ?elementId

# 规则10: 垂直度偏差
# 目的: 构件垂直度允许偏差1/1000且不大于15mm
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 查询垂直度偏差超标的构件
SELECT ?element ?elementId ?verticality ?allowed
WHERE {
  ?element a con:BuildingElement ;
           con:hasIndex ?elementId ;
           con:hasVerticality ?verticality ;
           ?element con:hasHeight ?height .
  BIND (xsd:decimal(?height) / 1000 AS ?allowed)
  BIND (IF(?allowed > 15, 15, ?allowed) AS ?limit)
  FILTER (xsd:decimal(?verticality) > ?limit)
}
ORDER BY ?elementId

# ===========================================
# 安全规范
# ===========================================

# 规则11: 高空作业防护
# 目的: 高度≥2m的作业必须有安全防护
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?activity ?activityId ?height ?hasProtection
WHERE {
  ?activity a con:Activity ;
            con:hasActivityID ?activityId ;
            con:hasWorkHeight ?height .
  FILTER (xsd:decimal(?height) >= 2)
  # 检查是否有安全措施
  OPTIONAL {
    ?activity con:hasSafetyMeasure ?measure .
  }
}
ORDER BY ?activityId

# ===========================================
# 通用验证规则
# ===========================================

# 规则12: 活动时序逻辑
# 目的: 前置活动必须先于后置活动开始
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?activity ?activityId ?predecessor ?predId
WHERE {
  ?activity a con:Activity ;
             con:hasActivityID ?activityId ;
             con:precedes ?predecessor ;
             ?predecessor con:hasActivityID ?predId ;
             ?activity con:hasStartTime ?start ;
             ?predecessor con:hasStartTime ?predStart .
  FILTER (xsd:dateTime(?start) <= xsd:dateTime(?predStart))
}
ORDER BY ?activityId

# 规则13: 活动工期合理性
# 目的: 工期不能为负数或0
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?activity ?activityId ?duration
WHERE {
  ?activity a con:Activity ;
             con:hasActivityID ?activityId ;
             con:hasDuration ?duration .
  FILTER (xsd:decimal(?duration) <= 0)
}
ORDER BY ?activityId

# ===========================================
# 规则模板
# ===========================================

# 新增规则模板
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

# 规则模板：值范围检查
SELECT ?entity ?value ?min ?max
WHERE {
  ?entity a con:Entity ;
           con:hasPropertyName ?value .
  FILTER (xsd:decimal(?value) < ?min || xsd:decimal(?value) > ?max)
}

# 规则模板：值固定值检查
SELECT ?entity ?value ?expected
WHERE {
  ?entity a con:Entity ;
           con:hasPropertyName ?value .
  FILTER (xsd:decimal(?value) != ?expected)
}
```

### 6.3 本体验证测试（Validation Tests）

```sparql
# ===========================================
# 本体一致性验证
# ===========================================

# 测试1: 验证所有构件都有位置信息
PREFIX con: <http://construction.org/ontology#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>

SELECT ?element
WHERE {
  ?element a con:BuildingElement .
  FILTER NOT EXISTS {
    ?element con:hasX ?x .
  }
}

# 测试2: 验证所有梁的完整性
PREFIX con: <http://construction.org/ontology#>

SELECT ?beam
WHERE {
  ?beam a con:Beam .
  FILTER NOT EXISTS {
    ?beam con:hasSpan ?span ;
          con:hasBeamWidth ?width ;
          con:hasBeamHeight ?height .
  }
}

# 测试3: 验证所有混凝土都有强度等级
PREFIX con: <http://construction.org/ontology#>

SELECT ?concrete
WHERE {
  ?concrete a con:Concrete .
  FILTER NOT EXISTS {
    ?concrete con:hasCompressiveStrength ?strength .
  }
}

# 测试4: 验证所有文档都有编号和标题
PREFIX con: <http://construction.org/ontology#>

SELECT ?doc
WHERE {
  ?doc a con:Document .
  FILTER NOT EXISTS {
    ?doc con:hasDocumentID ?id ;
         con:hasTitle ?title .
  }
}

# 测试5: 验证所有活动都有ID、名称、时间和工期
PREFIX con: <http://construction.org/ontology#>

SELECT ?activity
WHERE {
  ?activity a con:Activity .
  FILTER NOT EXISTS {
    ?activity con:hasActivityID ?id ;
              con:hasActivityName ?name ;
              con:hasStartTime ?start ;
              con:hasDuration ?duration .
  }
}

# 测试6: 验证所有问题都有ID、标题、时间、状态和严重程度
PREFIX con: <http://construction.org/ontology#>

SELECT ?issue
WHERE {
  ?issue a con:Issue .
  FILTER NOT EXISTS {
    ?issue con:hasIssueID ?id ;
           con:hasTitle ?title ;
           con:hasCreationTime ?time ;
           con:hasStatus ?status ;
           con:hasSeverity ?severity .
  }
}

# ===========================================
# 关系一致性验证
# ===========================================

# 测试7: 验证所有 contains 关系的逆关系 locatedIn
PREFIX con: <http://construction.org/ontology#>

SELECT ?space ?element
WHERE {
  ?space con:contains ?element .
  FILTER NOT EXISTS {
    ?element con:locatedIn ?space .
  }
}

# 测试8: 验证所有 madeOf 关系的逆关系 usedIn
PREFIX con: <http://construction.org/ontology#>

SELECT ?element ?material
WHERE {
  ?element con:madeOf ?material .
  FILTER NOT EXISTS {
    ?material con:usedIn ?element .
  }
}

# 测试9: 验证所有 precedes 关系的逆关系 follows
PREFIX con: <http://construction.org/ontology#>

SELECT ?activity1 ?activity2
WHERE {
  ?activity1 con:precedes ?activity2 .
  FILTER NOT EXISTS {
    ?activity2 con:follows ?activity1 .
  }
}

# 测试10: 验证所有 hasComponent 关系的逆关系 partOf
PREFIX con: <http://construction.org/ontology#>

SELECT ?parent ?child
WHERE {
  ?parent con:hasComponent ?child .
  FILTER NOT EXISTS {
    ?child con:partOf ?parent .
  }
}

# ===========================================
# 数据类型验证
# ===========================================

# 测试11: 验证几何属性值为数值
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?element ?property ?value
WHERE {
  VALUES ?property {
    con:hasLength con:hasWidth con:hasHeight
    con:hasBeamWidth con:hasBeamHeight con:hasSpan
    con:hasColumnSectionWidth con:hasColumnSectionDepth
    con:hasSlabThickness con:hasWallThickness
  }
  ?element con:?property ?value .
  FILTER (!isLiteral(?value) || datatype(?value) != xsd:decimal)
}

# 测试12: 验证时间属性值为日期时间
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?entity ?property ?value
WHERE {
  VALUES ?property {
    con:hasStartTime con:hasEndTime con:hasCreationTime
    con:hasCreationDate con:hasApprovalDate
  }
  ?entity con:?property ?value .
  FILTER (!isLiteral(?value) || datatype(?value) != xsd:dateTime && datatype(?value) != xsd:date)
}

# 测试13: 验证强度属性值为数值
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?material ?property ?value
WHERE {
  VALUES ?property {
    con:hasCompressiveStrength con:hasTensileStrength
    con:hasYieldStrength con:hasUltimateStrength
  }
  ?material con:?property ?value .
  FILTER (!isLiteral(?value) || datatype(?value) != xsd:decimal)
}

# ===========================================
# 数值范围验证
# ===========================================

# 测试14: 验证尺寸为正值
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?element ?property ?value
WHERE {
  VALUES ?property {
    con:hasLength con:hasWidth con:hasHeight
    con:hasBeamWidth con:hasBeamHeight con:hasSpan
    con:hasColumnSectionWidth con:hasColumnSectionDepth
    con:hasSlabThickness con:hasWallThickness con:hasDiameter
  }
  ?element con:?property ?value .
  FILTER (xsd:decimal(?value) <= 0)
}

# 测试15: 验证进度百分比在0-100之间
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?activity ?progress
WHERE {
  ?activity con:hasProgress ?progress .
  FILTER (xsd:decimal(?progress) < 0 || xsd:decimal(?progress) > 100)
}

# 测试16: 验证配比百分比在0-100之间
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?material ?ratio
WHERE {
  ?material con:hasMixRatio ?ratio .
  FILTER (xsd:decimal(?ratio) < 0 || xsd:decimal(?ratio) > 100)
}

# ===========================================
# 业务规则验证
# ===========================================

# 测试17: 验证梁的跨高比合理（一般3-10）
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?beam ?span ?height ?ratio
WHERE {
  ?beam a con:Beam ;
        con:hasSpan ?span ;
        con:hasBeamHeight ?height .
  BIND (xsd:decimal(?span) / xsd:decimal(?height) AS ?ratio)
  FILTER (xsd:decimal(?ratio) < 3 || xsd:decimal(?ratio) > 10)
}
ORDER BY ?beam

# 测试18: 验证柱的长细比（一般不超过15）
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?column ?depth ?height ?slenderness
WHERE {
  ?column a con:Column ;
          con:hasColumnSectionDepth ?depth ;
          con:hasColumnHeight ?height .
  BIND (xsd:decimal(?height) / xsd:decimal(?depth) AS ?slenderness)
  FILTER (xsd:decimal(?slenderness) > 15)
}
ORDER BY ?column

# 测试19: 验证活动开始时间早于结束时间
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?activity ?start ?end
WHERE {
  ?activity con:hasStartTime ?start ;
            con:hasEndTime ?end .
  FILTER (xsd:dateTime(?start) >= xsd:dateTime(?end))
}
ORDER BY ?activity

# 测试20: 验证前置活动结束时间早于后置活动开始时间
PREFIX con: <http://construction.org/ontology#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>

SELECT ?pred ?predId ?predEnd ?succ ?succId ?succStart
WHERE {
  ?pred con:hasActivityID ?predId ;
        con:hasEndTime ?predEnd ;
        con:precedes ?succ ;
        ?succ con:hasActivityID ?succId ;
              con:hasStartTime ?succStart .
  FILTER (xsd:dateTime(?predEnd) >= xsd:dateTime(?succStart))
}
ORDER BY ?predId

# ===========================================
# 统计查询
# ===========================================

# 统计1: 各类构件数量
PREFIX con: <http://construction.org/ontology#>

SELECT ?type COUNT(?element) AS ?count
WHERE {
  ?element a ?type .
  FILTER (?type IN (con:Beam, con:Column, con:Slab, con:ShearWall, con:Door, con:Window))
}
GROUP BY ?type
ORDER BY DESC(?count)

# 统计2: 各状态活动数量
PREFIX con: <http://construction.org/ontology#>

SELECT ?status COUNT(?activity) AS ?count
WHERE {
  ?activity con:hasActivityStatus ?status .
}
GROUP BY ?status
ORDER BY DESC(?count)

# 统计3: 各严重程度问题数量
PREFIX con: <http://construction.org/ontology#>

SELECT ?severity COUNT(?issue) AS ?count
WHERE {
  ?issue con:hasSeverity ?severity .
}
GROUP BY ?severity
ORDER BY DESC(?count)

# 统计4: 材料强度等级分布
PREFIX con: <http://construction.org/ontology#>

SELECT ?strength COUNT(?concrete) AS ?count
WHERE {
  ?concrete a con:Concrete ;
           con:hasCompressiveStrength ?strength .
}
GROUP BY ?strength
ORDER BY DESC(?count)

# 统计5: 文档类型分布
PREFIX con: <http://construction.org/ontology#>

SELECT ?type COUNT(?doc) AS ?count
WHERE {
  ?doc a ?type .
  FILTER (?type IN (con:Drawing, con:BIMModel, con:StandardDocument, con:CalculationSheet))
}
GROUP BY ?type
ORDER BY DESC(?count)
```



---

## 七、与IFC本体的映射

```turtle
# IFC IfcWall -> ExteriorWall
con:ExteriorWall owl:equivalentClass ifc:IfcWallStandardCase .

# IFC IfcBeam -> Beam
con:Beam owl:equivalentClass ifc:IfcBeam .

# IFC IfcColumn -> Column
con:Column owl:equivalentClass ifc:IfcColumn .
```

## 八、补充类定义（新增）

### 8.1 特征类

```turtle
con:Feature a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "特征"@zh .

con:Opening a owl:Class ;
    rdfs:subClassOf con:Feature ;
    rdfs:label "开口"@zh .
```

### 8.2 文档类

```turtle
con:PropertySet a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "属性集"@zh .

con:CalculationSheet a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "计算书"@zh .

con:ConstructionDocument a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "施工文档"@zh .

con:InspectionRecord a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "检验记录"@zh .

con:Photo a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "照片"@zh .

con:Sketch a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "示意图"@zh .
```

### 8.3 活动相关类

```turtle
con:WorkProcedure a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "工序"@zh .

con:QualityCheck a owl:Class ;
    rdfs:subClassOf con:Activity ;
    rdfs:label "质量检查"@zh .

con:SafetyRisk a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "安全风险"@zh .

con:SafetyMeasure a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "安全措施"@zh .

con:Resource a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "资源"@zh .
```

### 8.4 问题相关类

```turtle
con:Severity a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "严重程度"@zh .

con:Priority a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "优先级"@zh .

con:IssueStatus a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "问题状态"@zh .

con:Solution a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "解决方案"@zh .

con:Resolution a owl:Class ;
    rdfs:subClassOf con:Document ;
    rdfs:label "处理记录"@zh .

con:ViolationType a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "违规类型"@zh .

con:VerificationResult a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "验证结果"@zh .

con:Cost a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "成本"@zh .

con:ScheduleDelay a owl:Class ;
    rdfs:subClassOf con:Entity ;
    rdfs:label "工期延误"@zh .
```

---

**版本历史**:
- v1.2 (2026-03-12): 深化数据属性定义，新增构件几何、材料、文档、活动、问题属性，完善完整性约束和规范规则示例，增加本体验证测试
- v1.1 (2026-03-12): 扩展对象属性定义，补充空间、组成、文档、活动、问题关系，新增辅助类定义
- v1.0 (2026-03-12): 初始本体设计
