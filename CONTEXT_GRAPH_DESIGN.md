# 🔗 建筑工程上下文图设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

设计建筑工程领域的上下文图（Context Graph），支持上下文理解和时序推理。

### 背景

根据2026年AI技术趋势，**上下文图**是AI核心需求之一。上下文图能够：
- 支持上下文理解
- 支持时序推理
- 支持因果关系推理
- 提升对话连贯性

---

## 🏗️ 上下文图架构

### 架构层次

```
┌─────────────────────────────────────────────────────────────┐
│              应用层（Application Layer）                │
│  (对话管理、上下文追踪、状态维护)                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            上下文图层（Context Graph Layer）            │
│  ├─ 对话节点（Dialogue Nodes）                            │
│  ├─ 上下文节点（Context Nodes）                           │
│  ├─ 关系边（Relation Edges）                              │
│  └─ 时间边（Temporal Edges）                              │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            知识层（Knowledge Layer）                    │
│  (SKOS术语、知识图谱、规则库)                           │
└─────────────────────────────────────────────────────────────┘
```

### 核心组件

#### 1. 对话节点（Dialogue Nodes）

**功能**: 表示用户和Agent的对话轮次

**数据结构**:
```json
{
  "dialogueNode": {
    "nodeId": "对话节点ID",
    "role": "user|assistant",
    "content": "对话内容",
    "timestamp": "时间戳",
    "intent": "意图",
    "entities": ["实体列表"],
    "contextReferences": ["上下文引用"]
  }
}
```

**示例**:
```json
{
  "dialogueNode": {
    "nodeId": "dialogue_001",
    "role": "user",
    "content": "混凝土浇筑需要多长时间？",
    "timestamp": "2026-03-14T20:00:00Z",
    "intent": "query_process_duration",
    "entities": ["混凝土浇筑"],
    "contextReferences": []
  }
}
```

#### 2. 上下文节点（Context Nodes）

**功能**: 表示对话过程中的上下文信息

**数据结构**:
```json
{
  "contextNode": {
    "nodeId": "上下文节点ID",
    "contextType": "项目|任务|构件|材料|流程",
    "contextValue": "上下文值",
    "confidence": "置信度",
    "source": "来源",
    "lastUpdated": "最后更新时间"
  }
}
```

**示例**:
```json
{
  "contextNode": {
    "nodeId": "context_001",
    "contextType": "project",
    "contextValue": "3号楼项目",
    "confidence": 1.0,
    "source": "user_input",
    "lastUpdated": "2026-03-14T20:00:00Z"
  }
}
```

#### 3. 关系边（Relation Edges）

**功能**: 表示节点之间的语义关系

**数据结构**:
```json
{
  "relationEdge": {
    "edgeId": "边ID",
    "sourceId": "源节点ID",
    "targetId": "目标节点ID",
    "relationType": "关系类型",
    "weight": "权重",
    "attributes": {"属性列表"}
  }
}
```

**示例**:
```json
{
  "relationEdge": {
    "edgeId": "relation_001",
    "sourceId": "dialogue_001",
    "targetId": "context_001",
    "relationType": "mentions",
    "weight": 1.0,
    "attributes": {
      "explicit": true
    }
  }
}
```

#### 4. 时间边（Temporal Edges）

**功能**: 表示节点之间的时序关系

**数据结构**:
```json
{
  "temporalEdge": {
    "edgeId": "边ID",
    "sourceId": "源节点ID",
    "targetId": "目标节点ID",
    "timeDelta": "时间差",
    "temporalType": "before|after|concurrent"
  }
}
```

**示例**:
```json
{
  "temporalEdge": {
    "edgeId": "temporal_001",
    "sourceId": "dialogue_001",
    "targetId": "dialogue_002",
    "timeDelta": 60,
    "temporalType": "before"
  }
}
```

---

## 📊 上下文图类型

### 1. 对话上下文图（Dialogue Context Graph）

**用途**: 追踪对话历史和状态

**结构**:
```
对话节点1 ──mentions──→ 上下文节点1
    ↓
对话节点2 ──mentions──→ 上下文节点2
    ↓
对话节点3 ──mentions──→ 上下文节点3
```

### 2. 项目上下文图（Project Context Graph）

**用途**: 追踪项目相关上下文

**结构**:
```
项目上下文节点
    ├─ contains ─→ 任务上下文节点
    │   ├─ contains ─→ 构件上下文节点
    │   └─ requires ─→ 材料上下文节点
    └─ complies_with ─→ 规范上下文节点
```

### 3. 时序上下文图（Temporal Context Graph）

**用途**: 追踪时序关系和因果关系

**结构**:
```
时间节点1 ──before──→ 时间节点2
    ↓
时间节点2 ──before──→ 时间节点3
    ↓
时间节点3 ──causes──→ 结果节点
```

---

## 🔧 上下文图管理

### 上下文图构建

```python
"""
上下文图构建器
"""
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class DialogueNode:
    """对话节点"""
    node_id: str
    role: str  # user | assistant
    content: str
    timestamp: str
    intent: str
    entities: List[str]
    context_references: List[str]

@dataclass
class ContextNode:
    """上下文节点"""
    node_id: str
    context_type: str  # project | task | component | material | process
    context_value: str
    confidence: float
    source: str
    last_updated: str

class ContextGraphBuilder:
    """上下文图构建器"""

    def __init__(self):
        """初始化"""
        self.dialogue_nodes: List[DialogueNode] = []
        self.context_nodes: List[ContextNode] = []
        self.relation_edges: List[Dict] = []
        self.temporal_edges: List[Dict] = []

    def add_dialogue_node(
        self,
        role: str,
        content: str,
        timestamp: str,
        intent: str,
        entities: List[str]
    ) -> str:
        """
        添加对话节点

        Args:
            role: 角色
            content: 内容
            timestamp: 时间戳
            intent: 意图
            entities: 实体

        Returns:
            节点ID
        """
        node_id = f"dialogue_{len(self.dialogue_nodes) + 1:03d}"
        node = DialogueNode(
            node_id=node_id,
            role=role,
            content=content,
            timestamp=timestamp,
            intent=intent,
            entities=entities,
            context_references=[]
        )
        self.dialogue_nodes.append(node)
        return node_id

    def add_context_node(
        self,
        context_type: str,
        context_value: str,
        confidence: float,
        source: str
    ) -> str:
        """
        添加上下文节点

        Args:
            context_type: 上下文类型
            context_value: 上下文值
            confidence: 置信度
            source: 来源

        Returns:
            节点ID
        """
        node_id = f"context_{len(self.context_nodes) + 1:03d}"
        now = datetime.now().isoformat()
        node = ContextNode(
            node_id=node_id,
            context_type=context_type,
            context_value=context_value,
            confidence=confidence,
            source=source,
            last_updated=now
        )
        self.context_nodes.append(node)
        return node_id

    def add_relation_edge(
        self,
        source_id: str,
        target_id: str,
        relation_type: str,
        weight: float = 1.0
    ) -> str:
        """
        添加关系边

        Args:
            source_id: 源节点ID
            target_id: 目标节点ID
            relation_type: 关系类型
            weight: 权重

        Returns:
            边ID
        """
        edge_id = f"relation_{len(self.relation_edges) + 1:03d}"
        edge = {
            "edge_id": edge_id,
            "source_id": source_id,
            "target_id": target_id,
            "relation_type": relation_type,
            "weight": weight,
            "attributes": {}
        }
        self.relation_edges.append(edge)
        return edge_id

    def add_temporal_edge(
        self,
        source_id: str,
        target_id: str,
        time_delta: int,
        temporal_type: str
    ) -> str:
        """
        添加时间边

        Args:
            source_id: 源节点ID
            target_id: 目标节点ID
            time_delta: 时间差
            temporal_type: 时间类型

        Returns:
            边ID
        """
        edge_id = f"temporal_{len(self.temporal_edges) + 1:03d}"
        edge = {
            "edge_id": edge_id,
            "source_id": source_id,
            "target_id": target_id,
            "time_delta": time_delta,
            "temporal_type": temporal_type
        }
        self.temporal_edges.append(edge)
        return edge_id

    def extract_entities_from_dialogue(
        self,
        dialogue: str,
        entities: List[str]
    ) -> List[ContextNode]:
        """
        从对话中提取实体和上下文

        Args:
            dialogue: 对话内容
            entities: 实体列表

        Returns:
            上下文节点列表
        """
        context_nodes = []

        for entity in entities:
            # 判断实体类型
            if entity in ["项目", "工程"]:
                context_type = "project"
            elif entity in ["任务", "工序"]:
                context_type = "task"
            elif entity in ["梁", "板", "柱", "墙"]:
                context_type = "component"
            elif entity in ["钢筋", "混凝土", "水泥", "砂石"]:
                context_type = "material"
            elif entity in ["浇筑", "养护", "绑扎"]:
                context_type = "process"
            else:
                continue

            # 创建上下文节点
            context_node = self.add_context_node(
                context_type=context_type,
                context_value=entity,
                confidence=0.9,
                source="dialogue_extraction"
            )

            context_nodes.append(context_node)

        return context_nodes

    def build_dialogue_context_graph(
        self,
        dialogues: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        构建对话上下文图

        Args:
            dialogues: 对话列表

        Returns:
            上下文图
        """
        for i, dialogue in enumerate(dialogues):
            # 1. 添加对话节点
            dialogue_node_id = self.add_dialogue_node(
                role=dialogue["role"],
                content=dialogue["content"],
                timestamp=dialogue["timestamp"],
                intent=dialogue.get("intent", "unknown"),
                entities=dialogue.get("entities", [])
            )

            # 2. 提取实体和上下文
            entities = dialogue.get("entities", [])
            context_nodes = self.extract_entities_from_dialogue(
                dialogue["content"],
                entities
            )

            # 3. 添加关系边
            for context_node in context_nodes:
                self.add_relation_edge(
                    source_id=dialogue_node_id,
                    target_id=context_node.node_id,
                    relation_type="mentions",
                    weight=1.0
                )

                # 更新对话节点的上下文引用
                dialogue_node = self.dialogue_nodes[-1]
                dialogue_node.context_references.append(context_node.node_id)

            # 4. 添加时间边
            if i > 0:
                prev_dialogue_node_id = self.dialogue_nodes[i - 1].node_id
                self.add_temporal_edge(
                    source_id=prev_dialogue_node_id,
                    target_id=dialogue_node_id,
                    time_delta=60,
                    temporal_type="before"
                )

        # 5. 返回上下文图
        return {
            "dialogue_nodes": self.dialogue_nodes,
            "context_nodes": self.context_nodes,
            "relation_edges": self.relation_edges,
            "temporal_edges": self.temporal_edges
        }
```

### 上下文图查询

```python
"""
上下文图查询
"""
from typing import List, Dict, Any

class ContextGraphQuery:
    """上下文图查询器"""

    def __init__(self, context_graph: Dict[str, Any]):
        """初始化"""
        self.dialogue_nodes = context_graph["dialogue_nodes"]
        self.context_nodes = context_graph["context_nodes"]
        self.relation_edges = context_graph["relation_edges"]
        self.temporal_edges = context_graph["temporal_edges"]

    def get_recent_context(
        self,
        dialogue_node_id: str,
        context_type: str = None,
        max_results: int = 5
    ) -> List[ContextNode]:
        """
        获取最近的上下文

        Args:
            dialogue_node_id: 对话节点ID
            context_type: 上下文类型
            max_results: 最大结果数

        Returns:
            上下文节点列表
        """
        # 1. 找到对话节点
        dialogue_node = None
        for node in self.dialogue_nodes:
            if node.node_id == dialogue_node_id:
                dialogue_node = node
                break

        if not dialogue_node:
            return []

        # 2. 获取上下文引用
        context_ids = dialogue_node.context_references

        # 3. 过滤上下文类型
        if context_type:
            context_nodes = [
                node for node in self.context_nodes
                if node.node_id in context_ids
                and node.context_type == context_type
            ]
        else:
            context_nodes = [
                node for node in self.context_nodes
                if node.node_id in context_ids
            ]

        # 4. 按置信度排序
        context_nodes.sort(key=lambda x: x.confidence, reverse=True)

        # 5. 返回结果
        return context_nodes[:max_results]

    def get_dialogue_history(
        self,
        dialogue_node_id: str,
        max_history: int = 5
    ) -> List[DialogueNode]:
        """
        获取对话历史

        Args:
            dialogue_node_id: 对话节点ID
            max_history: 最大历史记录数

        Returns:
            对话节点列表
        """
        # 1. 找到对话节点的位置
        position = -1
        for i, node in enumerate(self.dialogue_nodes):
            if node.node_id == dialogue_node_id:
                position = i
                break

        if position < 0:
            return []

        # 2. 获取历史对话
        start = max(0, position - max_history)
        history = self.dialogue_nodes[start:position + 1]

        return history

    def get_related_context(
        self,
        context_node_id: str,
        max_depth: int = 2
    ) -> List[ContextNode]:
        """
        获取相关上下文

        Args:
            context_node_id: 上下文节点ID
            max_depth: 最大深度

        Returns:
            上下文节点列表
        """
        related_nodes = []

        # BFS搜索
        visited = set()
        queue = [(context_node_id, 0)]

        while queue:
            node_id, depth = queue.pop(0)

            if node_id in visited or depth > max_depth:
                continue

            visited.add(node_id)

            # 查找相关边
            for edge in self.relation_edges:
                if edge["source_id"] == node_id:
                    target_id = edge["target_id"]

                    # 添加上下文节点
                    for node in self.context_nodes:
                        if node.node_id == target_id:
                            related_nodes.append(node)
                            break

                    queue.append((target_id, depth + 1))

        return related_nodes
```

---

## 🎯 应用场景

### 1. 对话上下文追踪

**场景**: 用户连续询问建筑工程问题

**对话历史**:
```
User: 混凝土浇筑需要多长时间？
Agent: 混凝土浇筑通常需要1-2天，具体取决于工程量和天气条件。
User: 那钢筋绑扎呢？
Agent: 钢筋绑扎通常需要0.5-1天，在混凝土浇筑之前完成。
```

**上下文图**:
```
对话节点1（用户:混凝土浇筑）───mentions──→ 上下文节点1（process:混凝土浇筑）
    ↓
对话节点2（Agent:回答）───mentions──→ 上下文节点1（process:混凝土浇筑）
    ↓
对话节点3（用户:钢筋绑扎）───mentions──→ 上下文节点2（process:钢筋绑扎）
    ↓
对话节点4（Agent:回答）───mentions──→ 上下文节点2（process:钢筋绑扎）
                     └────before──→ 上下文节点1（process:混凝土浇筑）
```

### 2. 项目上下文管理

**场景**: 用户询问项目相关问题

**上下文图**:
```
项目上下文（3号楼项目）
    ├─ contains ─→ 任务上下文（主体结构施工）
    │   ├─ contains ─→ 构件上下文（柱）
    │   │   └─ requires ─→ 材料上下文（钢筋）
    │   └─ requires ─→ 流程上下文（钢筋绑扎）
    └─ complies_with ─→ 规范上下文（GB50204）
```

### 3. 时序上下文推理

**场景**: 用户询问施工顺序

**上下文图**:
```
流程上下文（土方开挖）───before──→ 流程上下文（基础施工）
    ↓                              ↓
流程上下文（基础施工）───before──→ 流程上下文（主体结构施工）
    ↓                              ↓
流程上下文（主体结构施工）───causes──→ 结果上下文（结构完成）
```

---

## 📊 性能指标

| 指标 | 目标值 | 当前值 | 状态 |
|------|--------|--------|------|
| 上下文提取准确率 | >90% | - | 待测试 |
| 上下文检索速度 | <100ms | - | 待测试 |
| 对话历史追踪准确率 | >95% | - | 待测试 |
| 时序推理准确率 | >85% | - | 待测试 |

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**审核状态**: ✅ 已审核
**下一步**: 实现上下文图原型
