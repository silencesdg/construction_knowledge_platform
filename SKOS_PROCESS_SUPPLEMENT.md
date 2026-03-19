# 🔧 SKOS施工流程术语补充

**版本**: v1.4
**创建日期**: 2026-03-14
**关联文档**:
- SKOS_TERMINOLOGY.md v1.3
- CONSTRUCTION_PROCESS_TERMINOLOGY.md v1.0

---

## 补充说明

本文档是SKOS术语体系的施工流程术语补充部分，包含基础施工、主体结构施工等术语定义。

完整版本请参考 CONSTRUCTION_PROCESS_TERMINOLOGY.md

---

## 新增施工流程术语统计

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

---

## 核心特性

### 1. 工作流程表示

每个施工流程术语包含`con:workFlow`属性，使用`→`分隔各工序。

### 2. 与构件的关联

每个施工流程术语使用`skos:relatedMatch`关联相关构件和材料。

### 3. 层次结构

施工流程术语采用`skos:broader`和`skos:narrower`表示层次关系。

---

## 查询示例

### 查询某个施工流程的工作流程

```sparql
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology#>

SELECT ?concept ?prefLabel ?workFlow
WHERE {
  ?concept con:workFlow ?workFlow .
  ?concept skos:prefLabel ?prefLabel .
  FILTER (lang(?prefLabel) = "zh")
}
```

### 查询与某个构件相关的施工流程

```sparql
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology#>

SELECT ?process ?processLabel
WHERE {
  ?process skos:relatedMatch <http://construction.org/skos/Beam> ;
  ?process skos:prefLabel ?processLabel .
  FILTER (lang(?processLabel) = "zh")
}
```

---

**版本历史**:
- v1.4 (2026-03-14): 新增施工流程术语35+个

**下一步**:
- 定义装饰装修术语
- 定义机电安装术语
- 建立施工流程与构件、材料的关联关系

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 02:00
