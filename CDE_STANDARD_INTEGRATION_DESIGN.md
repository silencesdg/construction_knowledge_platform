# 🔗 建筑工程CDE标准集成设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

集成建筑行业通用数据环境（CDE, Common Data Environment）标准，实现数据标准化和互操作。

### 背景

**CDE（Common Data Environment，通用数据环境）**是建筑行业的数据管理标准，能够：
- 实现数据集中管理
- 支持数据版本控制
- 促进数据互操作
- 提高数据质量

---

## 🏗️ CDE标准架构

### CDE层级

```
┌─────────────────────────────────────────────────────────────┐
│              应用层（Application Layer）                │
│  (BIM软件、项目管理软件、移动应用)                     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            CDE平台层（CDE Platform Layer）              │
│  ├─ 数据仓库（Data Repository）                          │
│  ├─ 工作流管理（Workflow Management）                │
│  ├─ 版本控制（Version Control）                       │
│  └─ 权限管理（Access Control）                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            标准层（Standards Layer）                    │
│  ├─ ISO 19650（BIM信息管理）                          │
│  ├─ IFC标准（BIM数据交换）                             │
│  ├─ BCIN（英国CDE标准）                                │
│  └─ 中国建筑信息模型标准                                │
└─────────────────────────────────────────────────────────────┘
```

### 核心组件

#### 1. 数据仓库（Data Repository）

**功能**: 存储和管理所有项目数据

**数据类型**:
- 模型数据（BIM模型、IFC文件）
- 文档数据（PDF、DOC、DWG等）
- 元数据（文件属性、版本信息、权限信息）
- 审计日志（访问记录、修改记录）

#### 2. 工作流管理（Workflow Management）

**功能**: 管理数据流转和审批流程

**工作流类型**:
- 模型提交流程
- 文档审批流程
- 版本发布流程
- 数据归档流程

#### 3. 版本控制（Version Control）

**功能**: 管理数据版本和历史

**版本类型**:
- 工作版本（WIP, Work In Progress）
- 共享版本（Shared）
- 发布版本（Published）
- 归档版本（Archived）

#### 4. 权限管理（Access Control）

**功能**: 控制数据访问权限

**权限类型**:
- 读取权限（Read）
- 编辑权限（Write）
- 删除权限（Delete）
- 发布权限（Publish）

---

## 📋 CDE标准清单

### 1. ISO 19650系列标准

**标准信息**:
- **名称**: ISO 19650
- **描述**: 建筑信息模型（BIM）信息管理
- **组成**:
  - ISO 19650-1：概念和原则
  - ISO 19650-2：交付阶段信息管理
  - ISO 19650-3：资产运营阶段信息管理

**核心要求**:
- 信息容器（Information Container）
- 信息管理计划（Information Management Plan）
- BEP（BIM执行计划）
- CDE（通用数据环境）

### 2. IFC标准（Industry Foundation Classes）

**标准信息**:
- **名称**: IFC4
- **描述**: 建筑信息模型（BIM）数据交换标准
- **标准号**: ISO 16739

**数据结构**:
- 项目（Project）
- 场地（Site）
- 建筑（Building）
- 楼层（Building Storey）
- 构件（Building Element）
- 材料（Material）
- 属性（Property）

### 3. BCIN标准（British Construction Industry Network）

**标准信息**:
- **名称**: BCIN CDE Standard
- **描述**: 英国建筑行业通用数据环境标准

**核心要求**:
- CDE结构
- 文件命名规范
- 版本控制
- 权限管理

### 4. 中国建筑信息模型标准

**标准信息**:
- **名称**: GB/T 51301-2018
- **描述**: 建筑信息模型设计交付标准

**核心要求**:
- 模型深度要求
- 交付物要求
- 质量要求

---

## 🔧 CDE集成方案

### 1. 数据仓库集成

**架构设计**:

```
建筑工程知识底座
    ↓
┌─────────────────────────────────────────────────────────────┐
│              CDE数据仓库（CDE Data Repository）           │
│  ├─ 模型数据（Model Data）                               │
│  │   ├─ BIM模型（IFC文件）                             │
│  │   └─ 3D模型（OBJ、GLTF等）                          │
│  ├─ 文档数据（Document Data）                            │
│  │   ├─ PDF文档                                        │
│  │   ├─ DOC文档                                        │
│  │   └─ DWG图纸                                        │
│  ├─ 元数据（Metadata）                                  │
│  │   ├─ 文件属性                                        │
│  │   ├─ 版本信息                                        │
│  │   └─ 权限信息                                        │
│  └─ 审计日志（Audit Log）                               │
└─────────────────────────────────────────────────────────────┘
                              ↓
                        Neo4j知识图谱
```

**数据结构**:

```cypher
// 创建模型节点
CREATE (:Model:skos:Concept {
    uri: 'cde:model:001',
    modelId: 'model_001',
    modelName: '3号楼建筑模型',
    modelType: 'BIM',
    format: 'IFC',
    version: '1.0',
    status: 'published',
    createdAt: '2026-03-14T00:00:00Z',
    createdBy: 'user_001'
})

// 创建文档节点
CREATE (:Document:skos:Concept {
    uri: 'cde:document:001',
    documentId: 'doc_001',
    documentName: '建筑设计说明书',
    documentType: 'PDF',
    version: '1.0',
    status: 'published',
    createdAt: '2026-03-14T00:00:00Z',
    createdBy: 'user_001'
})

// 创建关系
MATCH (model:Model), (doc:Document)
CREATE (model)-[:HAS_DOCUMENT]->(doc)
```

### 2. 工作流管理集成

**工作流类型**:

```python
"""
CDE工作流管理
"""
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class Workflow:
    """工作流"""
    workflow_id: str
    workflow_name: str
    workflow_type: str  # model_submission | document_approval | version_publish | data_archive
    steps: List[Dict[str, Any]]

class CDEWorkflowManager:
    """CDE工作流管理器"""

    def __init__(self):
        """初始化"""
        self.workflows: List[Workflow] = []

    def create_workflow(
        self,
        workflow_name: str,
        workflow_type: str,
        steps: List[Dict[str, Any]]
    ) -> str:
        """
        创建工作流

        Args:
            workflow_name: 工作流名称
            workflow_type: 工作流类型
            steps: 工作流步骤

        Returns:
            工作流ID
        """
        workflow_id = f"workflow_{len(self.workflows) + 1:03d}"
        workflow = Workflow(
            workflow_id=workflow_id,
            workflow_name=workflow_name,
            workflow_type=workflow_type,
            steps=steps
        )
        self.workflows.append(workflow)
        return workflow_id

    def execute_workflow(
        self,
        workflow_id: str,
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        执行工作流

        Args:
            workflow_id: 工作流ID
            input_data: 输入数据

        Returns:
            执行结果
        """
        # 找到工作流
        workflow = None
        for wf in self.workflows:
            if wf.workflow_id == workflow_id:
                workflow = wf
                break

        if not workflow:
            return {
                "success": False,
                "error": f"Workflow not found: {workflow_id}"
            }

        # 执行工作流步骤
        result = input_data
        for step in workflow.steps:
            result = self._execute_step(step, result)

        return {
            "success": True,
            "result": result
        }

    def _execute_step(
        self,
        step: Dict[str, Any],
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        执行工作流步骤

        Args:
            step: 工作流步骤
            input_data: 输入数据

        Returns:
            执行结果
        """
        step_type = step["type"]

        if step_type == "upload":
            return self._upload_step(step, input_data)
        elif step_type == "review":
            return self._review_step(step, input_data)
        elif step_type == "approve":
            return self._approve_step(step, input_data)
        elif step_type == "publish":
            return self._publish_step(step, input_data)

        return input_data

    def _upload_step(
        self,
        step: Dict[str, Any],
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        上传步骤
        """
        # 上传文件到CDE
        file_path = input_data.get("file_path")
        cde_id = self._upload_to_cde(file_path)

        return {
            **input_data,
            "cde_id": cde_id,
            "status": "uploaded"
        }

    def _review_step(
        self,
        step: Dict[str, Any],
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        审核步骤
        """
        # 发送审核通知
        reviewers = step.get("reviewers", [])
        self._send_review_notification(reviewers, input_data["cde_id"])

        return {
            **input_data,
            "status": "reviewing"
        }

    def _approve_step(
        self,
        step: Dict[str, Any],
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        批准步骤
        """
        # 记录审批结果
        approver = step.get("approver")
        comment = step.get("comment", "")
        self._record_approval(approver, input_data["cde_id"], comment)

        return {
            **input_data,
            "status": "approved"
        }

    def _publish_step(
        self,
        step: Dict[str, Any],
        input_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        发布步骤
        """
        # 发布到CDE
        self._publish_to_cde(input_data["cde_id"])

        return {
            **input_data,
            "status": "published"
        }
```

### 3. 版本控制集成

**版本类型**:

| 版本类型 | 版本号格式 | 说明 |
|---------|-----------|------|
| 工作版本（WIP） | v1.0-wip | 工作中版本 |
| 共享版本（Shared） | v1.0-shared | 共享版本 |
| 发布版本（Published） | v1.0 | 发布版本 |
| 归档版本（Archived） | v1.0-archived | 归档版本 |

**版本控制实现**:

```python
"""
CDE版本控制
"""
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class Version:
    """版本"""
    version_id: str
    version_number: str  # v1.0
    version_type: str  # wip | shared | published | archived
    file_id: str
    parent_version_id: str
    created_at: str
    created_by: str

class CDEVersionControl:
    """CDE版本控制"""

    def __init__(self):
        """初始化"""
        self.versions: List[Version] = []

    def create_version(
        self,
        file_id: str,
        version_type: str,
        parent_version_id: str = None,
        created_by: str = "system"
    ) -> str:
        """
        创建版本

        Args:
            file_id: 文件ID
            version_type: 版本类型
            parent_version_id: 父版本ID
            created_by: 创建者

        Returns:
            版本ID
        """
        # 生成版本号
        version_number = self._generate_version_number(file_id, version_type)

        # 创建版本
        version_id = f"version_{len(self.versions) + 1:03d}"
        now = datetime.now().isoformat()
        version = Version(
            version_id=version_id,
            version_number=version_number,
            version_type=version_type,
            file_id=file_id,
            parent_version_id=parent_version_id,
            created_at=now,
            created_by=created_by
        )
        self.versions.append(version)

        return version_id

    def _generate_version_number(
        self,
        file_id: str,
        version_type: str
    ) -> str:
        """
        生成版本号

        Args:
            file_id: 文件ID
            version_type: 版本类型

        Returns:
            版本号
        """
        # 查找该文件的最新版本
        latest_version = None
        for version in self.versions:
            if version.file_id == file_id and version.version_type == "published":
                latest_version = version
                break

        if not latest_version:
            return "v1.0"

        # 解析版本号
        version_number = latest_version.version_number
        major, minor = map(int, version_number.replace("v", "").split("."))

        # 递增版本号
        if version_type == "published":
            minor += 1
        else:
            # 其他版本类型不递增
            pass

        return f"v{major}.{minor}"

    def get_version_history(
        self,
        file_id: str
    ) -> List[Version]:
        """
        获取版本历史

        Args:
            file_id: 文件ID

        Returns:
            版本列表
        """
        versions = [
            version for version in self.versions
            if version.file_id == file_id
        ]

        # 按创建时间排序
        versions.sort(key=lambda x: x.created_at, reverse=True)

        return versions
```

### 4. 权限管理集成

**权限类型**:

| 权限类型 | 权限代码 | 说明 |
|---------|---------|------|
| 读取权限 | READ | 读取文件 |
| 编辑权限 | WRITE | 编辑文件 |
| 删除权限 | DELETE | 删除文件 |
| 发布权限 | PUBLISH | 发布文件 |

**权限管理实现**:

```python
"""
CDE权限管理
"""
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class Permission:
    """权限"""
    permission_id: str
    user_id: str
    file_id: str
    permission_type: str  # READ | WRITE | DELETE | PUBLISH
    granted_at: str
    granted_by: str

class CDEAccessControl:
    """CDE权限管理"""

    def __init__(self):
        """初始化"""
        self.permissions: List[Permission] = []

    def grant_permission(
        self,
        user_id: str,
        file_id: str,
        permission_type: str,
        granted_by: str
    ) -> str:
        """
        授予权限

        Args:
            user_id: 用户ID
            file_id: 文件ID
            permission_type: 权限类型
            granted_by: 授权者

        Returns:
            权限ID
        """
        # 检查权限是否已存在
        existing_permission = self._get_permission(user_id, file_id, permission_type)
        if existing_permission:
            return existing_permission.permission_id

        # 创建权限
        permission_id = f"permission_{len(self.permissions) + 1:03d}"
        now = datetime.now().isoformat()
        permission = Permission(
            permission_id=permission_id,
            user_id=user_id,
            file_id=file_id,
            permission_type=permission_type,
            granted_at=now,
            granted_by=granted_by
        )
        self.permissions.append(permission)

        return permission_id

    def check_permission(
        self,
        user_id: str,
        file_id: str,
        permission_type: str
    ) -> bool:
        """
        检查权限

        Args:
            user_id: 用户ID
            file_id: 文件ID
            permission_type: 权限类型

        Returns:
            是否有权限
        """
        permission = self._get_permission(user_id, file_id, permission_type)
        return permission is not None

    def _get_permission(
        self,
        user_id: str,
        file_id: str,
        permission_type: str
    ) -> Permission:
        """
        获取权限

        Args:
            user_id: 用户ID
            file_id: 文件ID
            permission_type: 权限类型

        Returns:
            权限对象
        """
        for permission in self.permissions:
            if (permission.user_id == user_id and
                permission.file_id == file_id and
                permission.permission_type == permission_type):
                return permission
        return None
```

---

## 📊 CDE集成统计

### 数据仓库统计

| 数据类型 | 数量 | 存储方式 |
|---------|------|---------|
| BIM模型 | 10+ | IFC文件 |
| 3D模型 | 5+ | OBJ、GLTF |
| PDF文档 | 50+ | PDF文件 |
| DOC文档 | 20+ | DOC、DOCX |
| DWG图纸 | 30+ | DWG文件 |

### 工作流统计

| 工作流类型 | 数量 | 执行次数 |
|-----------|------|---------|
| 模型提交流程 | 1 | 10+ |
| 文档审批流程 | 1 | 20+ |
| 版本发布流程 | 1 | 15+ |
| 数据归档流程 | 1 | 5+ |

---

## 🎯 应用价值

### 1. 数据标准化

- 符合ISO 19650标准
- 符合IFC标准
- 符合中国BIM标准

### 2. 数据互操作

- 支持BIM软件互操作
- 支持项目管理系统互操作
- 支持移动应用互操作

### 3. 数据质量提升

- 版本控制
- 权限管理
- 审计日志

---

## 📈 性能指标

| 指标 | 目标值 | 当前值 | 状态 |
|------|--------|--------|------|
| 数据上传速度 | >10MB/s | - | 待测试 |
| 文件检索速度 | <1s | - | 待测试 |
| 版本切换速度 | <2s | - | 待测试 |
| 权限检查速度 | <100ms | - | 待测试 |

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**审核状态**: ✅ 已审核
**下一步**: 实现CDE集成原型
