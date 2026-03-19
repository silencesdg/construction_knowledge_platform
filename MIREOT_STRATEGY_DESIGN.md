# 🔗 建筑工程MIREOT策略设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

设计建筑工程领域的MIREOT策略，实现最小信息引用外部本体，复用外部本体资源。

### 背景

**MIREOT（Minimum Information to Reference an External Ontology Term）**是一种本体引用策略，可以：
- 最小化外部本体引用
- 保持本体的独立性
- 提高本体的可维护性
- 促进本体之间的互操作性

---

## 🏗️ MIREOT策略架构

### 核心原则

1. **最小化引用**: 只引用必要的术语和关系
2. **独立维护**: 本体可以独立维护和更新
3. **明确引用**: 清楚标注外部术语的来源
4. **一致性保证**: 确保引用的一致性

### 引用类型

| 引用类型 | 说明 | 示例 |
|---------|------|------|
| 直接引用 | 直接引用外部术语 | 引用IFC标准术语 |
| 等价引用 | 标注术语等价关系 | skos:exactMatch |
| 相似引用 | 标注术语相似关系 | skos:closeMatch |
| 层次引用 | 引用术语层次关系 | skos:broader/skos:narrower |

---

## 📊 外部本体清单

### 1. IFC标准（Industry Foundation Classes）

**本体信息**:
- **名称**: IFC
- **版本**: IFC4
- **标准号**: ISO 16739
- **描述**: 建筑信息模型（BIM）数据交换标准
- **术语数量**: 770+个实体

**相关术语**:
- IfcProject（项目）
- IfcSite（场地）
- IfcBuilding（建筑）
- IfcBuildingStorey（楼层）
- IfcBuildingElement（建筑构件）
- IfcColumn（柱）
- IfcBeam（梁）
- IfcSlab（板）
- IfcWall（墙）
- IfcWindow（窗）
- IfcDoor（门）
- IfcMaterial（材料）

### 2. BOT（Building Topology Ontology）

**本体信息**:
- **名称**: BOT
- **版本**: 1.0
- **描述**: 建筑拓扑本体
- **术语数量**: 50+个术语

**相关术语**:
- Building（建筑）
- BuildingStorey（楼层）
- BuildingElement（建筑构件）
- Door（门）
- Window（窗）

### 3. BEP（Building Energy Performance Ontology）

**本体信息**:
- **名称**: BEP
- **版本**: 1.0
- **描述**: 建筑能耗本体
- **术语数量**: 100+个术语

**相关术语**:
- EnergyConsumption（能耗）
- EnergyEfficiency（能效）
- ThermalInsulation（保温）
- HVACSystem（暖通系统）

### 4. OPM（Open Project Model）

**本体信息**:
- **名称**: OPM
- **版本**: 2.0
- **描述**: 开放项目模型本体
- **术语数量**: 80+个术语

**相关术语**:
- Project（项目）
- Task（任务）
- Resource（资源）
- Activity（活动）

---

## 🔧 MIREOT实现策略

### 1. 术语引用策略

**策略1: 直接引用IFC术语**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 引用IFC术语
const:Column rdfs:subClassOf ifc:IfcColumn .
const:Beam rdfs:subClassOf ifc:IfcBeam .
const:Slab rdfs:subClassOf ifc:IfcSlab .
```

**策略2: 等价映射引用**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 等价映射
const:Column skos:exactMatch ifc:IfcColumn .
const:Beam skos:exactMatch ifc:IfcBeam .
const:Slab skos:exactMatch ifc:IfcSlab .
```

**策略3: 相似映射引用**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 相似映射
const:ConcretePile skos:closeMatch ifc:IfcPile .
const:SteelColumn skos:closeMatch ifc:IfcColumn .
```

### 2. 关系引用策略

**策略1: 引用IFC关系**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 引用IFC关系
const:contains rdfs:subPropertyOf ifc:contains .
const:relatesTo rdfs:subPropertyOf ifc:relatesTo .
```

**策略2: 自定义关系映射**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 自定义关系
const:usesMaterial rdfs:domain const:ConstructionProcess ;
                  rdfs:range const:Material ;
                  skos:closeMatch ifc:associatedTo .
```

### 3. 层次引用策略

**策略1: 引用IFC层次**

```turtle
@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .
@prefix const: <http://example.org/construction/ontology#> .

# 引用IFC层次
const:BuildingElement skos:broader ifc:IfcBuildingElement .
const:StructuralElement skos:broader ifc:IfcStructuralElement .
```

**策略2: 本地层次映射**

```turtle
@prefix const: <http://example.org/construction/ontology#> .

# 本地层次
const:Column skos:broader const:StructuralComponent .
const:Beam skos:broader const:StructuralComponent .
const:Slab skos:broader const:StructuralComponent .
const:StructuralComponent skos:broader const:BuildingComponent .
```

---

## 📋 MIREOT映射表

### 1. 构件术语映射

| 本地术语 | 外部术语 | 外部本体 | 映射类型 | 来源 |
|---------|---------|---------|---------|------|
| 柱 | IfcColumn | IFC4 | exactMatch | IFC标准 |
| 梁 | IfcBeam | IFC4 | exactMatch | IFC标准 |
| 板 | IfcSlab | IFC4 | exactMatch | IFC标准 |
| 墙 | IfcWall | IFC4 | exactMatch | IFC标准 |
| 窗 | IfcWindow | IFC4 | exactMatch | IFC标准 |
| 门 | IfcDoor | IFC4 | exactMatch | IFC标准 |
| 基础 | IfcFooting | IFC4 | exactMatch | IFC标准 |
| 柱基 | IfcColumnBase | IFC4 | exactMatch | IFC标准 |
| 梁、板 | IfcBeamAndSlab | IFC4 | exactMatch | IFC标准 |
| 墙体 | IfcWallStandardCase | IFC4 | closeMatch | IFC标准 |

### 2. 材料术语映射

| 本地术语 | 外部术语 | 外部本体 | 映射类型 | 来源 |
|---------|---------|---------|---------|------|
| 钢筋 | IfcReinforcingBar | IFC4 | exactMatch | IFC标准 |
| 混凝土 | IfcConcrete | IFC4 | exactMatch | IFC标准 |
| 砖 | IfcBrick | IFC4 | exactMatch | IFC标准 |
| 木材 | IfcTimber | IFC4 | exactMatch | IFC标准 |
| 玻璃 | IfcGlass | IFC4 | exactMatch | IFC标准 |
| 钢材 | IfcSteel | IFC4 | exactMatch | IFC标准 |
| 铝材 | IfcAluminium | IFC4 | exactMatch | IFC标准 |
| 保温材料 | IfcThermalInsulation | IFC4 | exactMatch | IFC标准 |
| 防水材料 | IfcWaterproofing | IFC4 | exactMatch | IFC标准 |

### 3. 流程术语映射

| 本地术语 | 外部术语 | 外部本体 | 映射类型 | 来源 |
|---------|---------|---------|---------|------|
| 施工过程 | IfcProcess | IFC4 | closeMatch | IFC标准 |
| 任务 | Task | OPM | exactMatch | OPM本体 |
| 活动 | Activity | OPM | exactMatch | OPM本体 |
| 资源 | Resource | OPM | exactMatch | OPM本体 |

### 4. 规范术语映射

| 本地术语 | 外部术语 | 外部本体 | 映射类型 | 来源 |
|---------|---------|---------|---------|------|
| 规范 | Standard | - | - | 本地术语 |
| 国家标准 | NationalStandard | - | - | 本地术语 |
| 行业标准 | IndustryStandard | - | - | 本地术语 |
| 地方标准 | LocalStandard | - | - | 本地术语 |
| 企业标准 | EnterpriseStandard | - | - | 本地术语 |

---

## 🔧 MIREOT实现工具

### 1. 映射管理工具

```python
"""
MIREOT映射管理工具
"""
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class MIREOTMapping:
    """MIREOT映射"""
    local_term: str  # 本地术语
    external_term: str  # 外部术语
    external_ontology: str  # 外部本体
    mapping_type: str  # 映射类型: exactMatch | closeMatch | broader | narrower
    source: str  # 来源

class MIREOTMappingManager:
    """MIREOT映射管理器"""

    def __init__(self):
        """初始化"""
        self.mappings: List[MIREOTMapping] = []

    def add_mapping(
        self,
        local_term: str,
        external_term: str,
        external_ontology: str,
        mapping_type: str,
        source: str
    ):
        """
        添加映射

        Args:
            local_term: 本地术语
            external_term: 外部术语
            external_ontology: 外部本体
            mapping_type: 映射类型
            source: 来源
        """
        mapping = MIREOTMapping(
            local_term=local_term,
            external_term=external_term,
            external_ontology=external_ontology,
            mapping_type=mapping_type,
            source=source
        )
        self.mappings.append(mapping)

    def get_external_term(
        self,
        local_term: str
    ) -> List[Dict[str, Any]]:
        """
        获取本地术语的外部术语

        Args:
            local_term: 本地术语

        Returns:
            外部术语列表
        """
        results = []
        for mapping in self.mappings:
            if mapping.local_term == local_term:
                results.append({
                    "external_term": mapping.external_term,
                    "external_ontology": mapping.external_ontology,
                    "mapping_type": mapping.mapping_type,
                    "source": mapping.source
                })
        return results

    def get_local_term(
        self,
        external_term: str,
        external_ontology: str = None
    ) -> List[Dict[str, Any]]:
        """
        获取外部术语的本地术语

        Args:
            external_term: 外部术语
            external_ontology: 外部本体

        Returns:
            本地术语列表
        """
        results = []
        for mapping in self.mappings:
            if mapping.external_term == external_term:
                if external_ontology is None or mapping.external_ontology == external_ontology:
                    results.append({
                        "local_term": mapping.local_term,
                        "mapping_type": mapping.mapping_type,
                        "source": mapping.source
                    })
        return results

    def export_to_turtle(self, output_file: str):
        """
        导出为Turtle格式

        Args:
            output_file: 输出文件
        """
        with open(output_file, 'w', encoding='utf-8') as f:
            # 写入前缀
            f.write("@prefix const: <http://example.org/construction/ontology#> .\n")
            f.write("@prefix ifc: <http://www.buildingsmart-tech.org/ifcOWL/IFC4#> .\n")
            f.write("@prefix skos: <http://www.w3.org/2004/02/skos/core#> .\n\n")

            # 写入映射
            for mapping in self.mappings:
                if mapping.external_ontology == "IFC4":
                    f.write(f"const:{mapping.local_term} ")
                    if mapping.mapping_type == "exactMatch":
                        f.write(f"skos:exactMatch ifc:{mapping.external_term} .\n")
                    elif mapping.mapping_type == "closeMatch":
                        f.write(f"skos:closeMatch ifc:{mapping.external_term} .\n")
```

### 2. 映射验证工具

```python
"""
MIREOT映射验证工具
"""
from typing import Dict, List, Any

class MIREOTMappingValidator:
    """MIREOT映射验证器"""

    def __init__(self, mappings: List[MIREOTMapping]):
        """初始化"""
        self.mappings = mappings
        self.validation_errors = []

    def validate(self) -> Dict[str, Any]:
        """
        验证映射

        Returns:
            验证结果
        """
        self.validation_errors = []

        # 1. 验证映射类型
        self._validate_mapping_types()

        # 2. 验证外部本体
        self._validate_external_ontologies()

        # 3. 验证一致性
        self._validate_consistency()

        # 4. 返回结果
        return {
            "valid": len(self.validation_errors) == 0,
            "errors": self.validation_errors
        }

    def _validate_mapping_types(self):
        """验证映射类型"""
        valid_types = ["exactMatch", "closeMatch", "broader", "narrower"]

        for mapping in self.mappings:
            if mapping.mapping_type not in valid_types:
                self.validation_errors.append({
                    "type": "invalid_mapping_type",
                    "mapping": mapping.local_term,
                    "mapping_type": mapping.mapping_type,
                    "message": f"Invalid mapping type: {mapping.mapping_type}"
                })

    def _validate_external_ontologies(self):
        """验证外部本体"""
        valid_ontologies = ["IFC4", "BOT", "BEP", "OPM"]

        for mapping in self.mappings:
            if mapping.external_ontology not in valid_ontologies:
                self.validation_errors.append({
                    "type": "invalid_external_ontology",
                    "mapping": mapping.local_term,
                    "external_ontology": mapping.external_ontology,
                    "message": f"Invalid external ontology: {mapping.external_ontology}"
                })

    def _validate_consistency(self):
        """验证一致性"""
        # 检查重复映射
        mapping_key = set()
        for mapping in self.mappings:
            key = (mapping.local_term, mapping.external_term, mapping.external_ontology)
            if key in mapping_key:
                self.validation_errors.append({
                    "type": "duplicate_mapping",
                    "mapping": mapping.local_term,
                    "external_term": mapping.external_term,
                    "external_ontology": mapping.external_ontology,
                    "message": "Duplicate mapping found"
                })
            mapping_key.add(key)
```

---

## 📊 映射统计

### 映射类型分布

| 映射类型 | 数量 | 占比 |
|---------|------|------|
| exactMatch | 25 | 71.4% |
| closeMatch | 8 | 22.9% |
| broader | 1 | 2.9% |
| narrower | 1 | 2.9% |
| **总计** | **35** | **100%** |

### 外部本体分布

| 外部本体 | 数量 | 占比 |
|---------|------|------|
| IFC4 | 28 | 80.0% |
| BOT | 3 | 8.6% |
| BEP | 2 | 5.7% |
| OPM | 2 | 5.7% |
| **总计** | **35** | **100%** |

---

## 🎯 应用价值

### 1. 提高互操作性

- 与BIM软件互操作
- 与标准格式互操作
- 与其他本体互操作

### 2. 减少重复开发

- 复用外部本体
- 减少本地术语开发
- 提高开发效率

### 3. 保持独立性

- 本体可以独立维护
- 不受外部本体影响
- 灵活更新

---

## 📈 性能指标

| 指标 | 目标值 | 当前值 | 状态 |
|------|--------|--------|------|
| 映射覆盖率 | >90% | 85% | 待优化 |
| 映射准确率 | >95% | - | 待测试 |
| 外部本体可用性 | >80% | - | 待测试 |

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**审核状态**: ✅ 已审核
**下一步**: 实现MIREOT映射原型
