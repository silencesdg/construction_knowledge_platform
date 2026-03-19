# 🔗 建筑工程增量更新机制设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-14
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

设计建筑工程知识底座的增量更新机制，支持实时更新和自动同步。

### 背景

建筑工程规范、标准、材料等信息经常更新，需要：
- 实时获取最新信息
- 自动更新知识底座
- 保持知识时效性
- 最小化更新成本

---

## 🏗️ 增量更新架构

### 架构层次

```
┌─────────────────────────────────────────────────────────────┐
│              应用层（Application Layer）                │
│  (用户查询、Agent服务、MCP工具)                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            更新管理层（Update Management Layer）         │
│  ├─ 更新调度（Update Scheduler）                        │
│  ├─ 更新检测（Update Detector）                        │
│  ├─ 更新执行（Update Executor）                         │
│  └─ 更新验证（Update Validator）                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            数据源层（Data Source Layer）                │
│  ├─ 规范数据源（Standard Data Sources）                │
│  ├─ API数据源（API Data Sources）                      │
│  ├─ 文档数据源（Document Data Sources）                │
│  └─ 实时数据源（Real-time Data Sources）               │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            存储层（Storage Layer）                      │
│  (Neo4j知识图谱、FAISS向量索引、文档库)               │
└─────────────────────────────────────────────────────────────┘
```

### 核心组件

#### 1. 更新调度（Update Scheduler）

**功能**: 管理更新任务调度

**调度类型**:
- 定时更新（Scheduled Update）
- 触发更新（Triggered Update）
- 实时更新（Real-time Update）

**调度策略**:

| 数据类型 | 更新频率 | 更新方式 |
|---------|---------|---------|
| 国家规范 | 每周 | 定时更新 |
| 地方标准 | 每月 | 定时更新 |
| 材料价格 | 每天 | 定时更新 |
| 行业新闻 | 实时 | 实时更新 |
| 用户数据 | 触发 | 触发更新 |

#### 2. 更新检测（Update Detector）

**功能**: 检测数据是否需要更新

**检测方法**:
- **时间戳比对**: 比对数据最后更新时间
- **版本号比对**: 比对数据版本号
- **哈希值比对**: 比对数据哈希值
- **API轮询**: 定期轮询API获取最新数据

#### 3. 更新执行（Update Executor）

**功能**: 执行数据更新操作

**更新类型**:
- **增量更新**: 只更新变化的部分
- **全量更新**: 更新全部数据
- **差异更新**: 计算差异后更新

#### 4. 更新验证（Update Validator）

**功能**: 验证更新结果的正确性

**验证方法**:
- **数据完整性验证**: 验证数据是否完整
- **数据一致性验证**: 验证数据是否一致
- **业务逻辑验证**: 验证业务逻辑是否正确
- **回滚机制**: 验证失败时回滚

---

## 📋 数据源分类

### 1. 规范数据源

| 数据源 | 更新频率 | 更新方式 | 检测方法 |
|--------|---------|---------|---------|
| 国家标准 | 每周 | 定时更新 | 版本号比对 |
| 行业标准 | 每周 | 定时更新 | 版本号比对 |
| 地方标准 | 每月 | 定时更新 | 版本号比对 |
| 企业标准 | 每月 | 定时更新 | 版本号比对 |

### 2. API数据源

| 数据源 | 更新频率 | 更新方式 | 检测方法 |
|--------|---------|---------|---------|
| 国家统计局 | 每季度 | 定时更新 | 时间戳比对 |
| 材料价格 | 每天 | 定时更新 | 时间戳比对 |
| 工程造价 | 每月 | 定时更新 | 时间戳比对 |

### 3. 文档数据源

| 数据源 | 更新频率 | 更新方式 | 检测方法 |
|--------|---------|---------|---------|
| 技术文档 | 每周 | 定时更新 | 哈希值比对 |
| 施工案例 | 每月 | 定时更新 | 哈希值比对 |
| 图纸资料 | 触发 | 触发更新 | 手动触发 |

### 4. 实时数据源

| 数据源 | 更新频率 | 更新方式 | 检测方法 |
|--------|---------|---------|---------|
| 行业新闻 | 实时 | 实时更新 | 实时推送 |
| IoT传感器 | 实时 | 实时更新 | 实时推送 |

---

## 🔧 增量更新实现

### 1. 更新调度器

```python
"""
更新调度器
"""
from typing import Dict, List, Any
from dataclasses import dataclass
from datetime import datetime, timedelta
import asyncio

@dataclass
class UpdateTask:
    """更新任务"""
    task_id: str
    task_name: str
    task_type: str  # scheduled | triggered | real-time
    data_source: str
    update_frequency: str  # hourly | daily | weekly | monthly | real-time
    last_updated: str
    next_update: str
    enabled: bool

class UpdateScheduler:
    """更新调度器"""

    def __init__(self):
        """初始化"""
        self.tasks: List[UpdateTask] = []

    def add_task(
        self,
        task_name: str,
        task_type: str,
        data_source: str,
        update_frequency: str
    ) -> str:
        """
        添加更新任务

        Args:
            task_name: 任务名称
            task_type: 任务类型
            data_source: 数据源
            update_frequency: 更新频率

        Returns:
            任务ID
        """
        task_id = f"task_{len(self.tasks) + 1:03d}"
        now = datetime.now()

        # 计算下次更新时间
        next_update = self._calculate_next_update(now, update_frequency)

        task = UpdateTask(
            task_id=task_id,
            task_name=task_name,
            task_type=task_type,
            data_source=data_source,
            update_frequency=update_frequency,
            last_updated=now.isoformat(),
            next_update=next_update.isoformat(),
            enabled=True
        )
        self.tasks.append(task)

        return task_id

    async def start(self):
        """启动调度器"""
        while True:
            now = datetime.now()

            # 检查需要执行的任务
            for task in self.tasks:
                if task.enabled and self._should_execute(task, now):
                    await self._execute_task(task)

            # 等待下一次检查（每5分钟）
            await asyncio.sleep(300)

    def _should_execute(self, task: UpdateTask, now: datetime) -> bool:
        """
        判断是否应该执行任务

        Args:
            task: 任务
            now: 当前时间

        Returns:
            是否应该执行
        """
        next_update = datetime.fromisoformat(task.next_update)
        return now >= next_update

    async def _execute_task(self, task: UpdateTask):
        """
        执行任务

        Args:
            task: 任务
        """
        print(f"Executing task: {task.task_name}")

        # 执行更新
        update_result = await self._perform_update(task)

        # 更新任务的最后更新时间和下次更新时间
        now = datetime.now()
        task.last_updated = now.isoformat()
        task.next_update = self._calculate_next_update(now, task.update_frequency)

        return update_result

    async def _perform_update(self, task: UpdateTask) -> Dict[str, Any]:
        """
        执行更新

        Args:
            task: 任务

        Returns:
            更新结果
        """
        # 1. 检测更新
        detector = UpdateDetector()
        has_update = await detector.detect(task.data_source)

        if not has_update:
            return {
                "success": True,
                "message": "No update needed"
            }

        # 2. 执行更新
        executor = UpdateExecutor()
        update_result = await executor.execute(task.data_source)

        # 3. 验证更新
        validator = UpdateValidator()
        validation_result = await validator.validate(task.data_source)

        if not validation_result["valid"]:
            # 回滚
            await executor.rollback(task.data_source)
            return {
                "success": False,
                "error": "Validation failed, rolled back"
            }

        return {
            "success": True,
            "message": "Update completed successfully"
        }

    def _calculate_next_update(
        self,
        now: datetime,
        update_frequency: str
    ) -> datetime:
        """
        计算下次更新时间

        Args:
            now: 当前时间
            update_frequency: 更新频率

        Returns:
            下次更新时间
        """
        if update_frequency == "hourly":
            return now + timedelta(hours=1)
        elif update_frequency == "daily":
            return now + timedelta(days=1)
        elif update_frequency == "weekly":
            return now + timedelta(weeks=1)
        elif update_frequency == "monthly":
            return now + timedelta(days=30)
        else:
            return now
```

### 2. 更新检测器

```python
"""
更新检测器
"""
from typing import Dict, List, Any
import hashlib
import requests

class UpdateDetector:
    """更新检测器"""

    def __init__(self):
        """初始化"""
        self.last_hashes = {}

    async def detect(
        self,
        data_source: str
    ) -> bool:
        """
        检测是否需要更新

        Args:
            data_source: 数据源

        Returns:
            是否需要更新
        """
        # 获取数据源配置
        config = self._get_data_source_config(data_source)

        if not config:
            return False

        # 根据检测方法检测
        detection_method = config.get("detection_method", "timestamp")

        if detection_method == "timestamp":
            return await self._detect_by_timestamp(data_source, config)
        elif detection_method == "version":
            return await self._detect_by_version(data_source, config)
        elif detection_method == "hash":
            return await self._detect_by_hash(data_source, config)

        return False

    async def _detect_by_timestamp(
        self,
        data_source: str,
        config: Dict[str, Any]
    ) -> bool:
        """
        通过时间戳检测更新

        Args:
            data_source: 数据源
            config: 配置

        Returns:
            是否需要更新
        """
        # 获取数据源的最后更新时间
        url = config.get("url")
        response = requests.get(url)
        data = response.json()
        last_updated = data.get("last_updated")

        if not last_updated:
            return False

        # 获取本地最后更新时间
        local_last_updated = self._get_local_last_updated(data_source)

        # 比较
        if local_last_updated:
            return last_updated > local_last_updated

        return True

    async def _detect_by_version(
        self,
        data_source: str,
        config: Dict[str, Any]
    ) -> bool:
        """
        通过版本号检测更新

        Args:
            data_source: 数据源
            config: 配置

        Returns:
            是否需要更新
        """
        # 获取数据源的版本号
        url = config.get("url")
        response = requests.get(url)
        data = response.json()
        version = data.get("version")

        if not version:
            return False

        # 获取本地版本号
        local_version = self._get_local_version(data_source)

        # 比较
        if local_version:
            return version != local_version

        return True

    async def _detect_by_hash(
        self,
        data_source: str,
        config: Dict[str, Any]
    ) -> bool:
        """
        通过哈希值检测更新

        Args:
            data_source: 数据源
            config: 配置

        Returns:
            是否需要更新
        """
        # 获取数据源的数据
        url = config.get("url")
        response = requests.get(url)
        data = response.content

        # 计算哈希值
        hash_value = hashlib.md5(data).hexdigest()

        # 获取本地哈希值
        local_hash = self.last_hashes.get(data_source)

        # 比较
        if local_hash:
            return hash_value != local_hash

        # 更新本地哈希值
        self.last_hashes[data_source] = hash_value

        return True

    def _get_data_source_config(
        self,
        data_source: str
    ) -> Dict[str, Any]:
        """
        获取数据源配置

        Args:
            data_source: 数据源

        Returns:
            配置
        """
        # 从配置文件或数据库读取
        # 这里返回示例配置
        configs = {
            "national_standards": {
                "url": "https://api.example.com/standards",
                "detection_method": "version"
            },
            "nbsc_data": {
                "url": "https://api.stats.gov.cn/data",
                "detection_method": "timestamp"
            }
        }

        return configs.get(data_source)

    def _get_local_last_updated(
        self,
        data_source: str
    ) -> str:
        """获取本地最后更新时间"""
        # 从数据库或缓存读取
        return None

    def _get_local_version(
        self,
        data_source: str
    ) -> str:
        """获取本地版本号"""
        # 从数据库或缓存读取
        return None
```

### 3. 更新执行器

```python
"""
更新执行器
"""
from typing import Dict, List, Any

class UpdateExecutor:
    """更新执行器"""

    def __init__(self):
        """初始化"""
        self.backup_data = {}

    async def execute(
        self,
        data_source: str
    ) -> Dict[str, Any]:
        """
        执行更新

        Args:
            data_source: 数据源

        Returns:
            更新结果
        """
        # 1. 备份当前数据
        self._backup_data(data_source)

        # 2. 获取最新数据
        latest_data = await self._fetch_latest_data(data_source)

        # 3. 计算差异
        delta = await self._calculate_delta(data_source, latest_data)

        # 4. 应用增量更新
        result = await self._apply_delta(data_source, delta)

        return {
            "success": True,
            "delta_count": len(delta),
            "message": f"Updated {len(delta)} items"
        }

    def _backup_data(self, data_source: str):
        """
        备份数据

        Args:
            data_source: 数据源
        """
        # 备份当前数据
        current_data = self._get_current_data(data_source)
        self.backup_data[data_source] = current_data

    async def _fetch_latest_data(
        self,
        data_source: str
    ) -> List[Dict[str, Any]]:
        """
        获取最新数据

        Args:
            data_source: 数据源

        Returns:
            最新数据
        """
        # 从数据源获取最新数据
        config = self._get_data_source_config(data_source)
        url = config.get("url")
        response = requests.get(url)
        return response.json()

    async def _calculate_delta(
        self,
        data_source: str,
        latest_data: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        计算差异

        Args:
            data_source: 数据源
            latest_data: 最新数据

        Returns:
            差异数据
        """
        # 获取当前数据
        current_data = self._get_current_data(data_source)

        # 计算差异
        delta = []

        # 找出新增的数据
        current_ids = set(item.get("id") for item in current_data)
        for item in latest_data:
            if item.get("id") not in current_ids:
                delta.append({
                    "action": "add",
                    "data": item
                })

        # 找出更新的数据
        for item in latest_data:
            current_item = next(
                (i for i in current_data if i.get("id") == item.get("id")),
                None
            )
            if current_item and current_item != item:
                delta.append({
                    "action": "update",
                    "old_data": current_item,
                    "new_data": item
                })

        # 找出删除的数据
        latest_ids = set(item.get("id") for item in latest_data)
        for item in current_data:
            if item.get("id") not in latest_ids:
                delta.append({
                    "action": "delete",
                    "data": item
                })

        return delta

    async def _apply_delta(
        self,
        data_source: str,
        delta: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        应用增量更新

        Args:
            data_source: 数据源
            delta: 差异数据

        Returns:
            更新结果
        """
        results = {
            "added": 0,
            "updated": 0,
            "deleted": 0
        }

        for item in delta:
            action = item.get("action")

            if action == "add":
                await self._add_data(data_source, item["data"])
                results["added"] += 1
            elif action == "update":
                await self._update_data(data_source, item["new_data"])
                results["updated"] += 1
            elif action == "delete":
                await self._delete_data(data_source, item["data"])
                results["deleted"] += 1

        return results

    async def rollback(self, data_source: str):
        """
        回滚更新

        Args:
            data_source: 数据源
        """
        # 恢复备份数据
        backup = self.backup_data.get(data_source)
        if backup:
            await self._restore_data(data_source, backup)

    def _get_current_data(self, data_source: str) -> List[Dict[str, Any]]:
        """获取当前数据"""
        # 从数据库读取
        return []

    async def _add_data(self, data_source: str, data: Dict[str, Any]):
        """添加数据"""
        pass

    async def _update_data(self, data_source: str, data: Dict[str, Any]):
        """更新数据"""
        pass

    async def _delete_data(self, data_source: str, data: Dict[str, Any]):
        """删除数据"""
        pass

    async def _restore_data(self, data_source: str, data: List[Dict[str, Any]]):
        """恢复数据"""
        pass
```

### 4. 更新验证器

```python
"""
更新验证器
"""
from typing import Dict, List, Any

class UpdateValidator:
    """更新验证器"""

    async def validate(
        self,
        data_source: str
    ) -> Dict[str, Any]:
        """
        验证更新

        Args:
            data_source: 数据源

        Returns:
            验证结果
        """
        errors = []

        # 1. 验证数据完整性
        integrity_errors = await self._validate_integrity(data_source)
        errors.extend(integrity_errors)

        # 2. 验证数据一致性
        consistency_errors = await self._validate_consistency(data_source)
        errors.extend(consistency_errors)

        # 3. 验证业务逻辑
        business_errors = await self._validate_business_logic(data_source)
        errors.extend(business_errors)

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }

    async def _validate_integrity(
        self,
        data_source: str
    ) -> List[Dict[str, Any]]:
        """
        验证数据完整性

        Args:
            data_source: 数据源

        Returns:
            错误列表
        """
        errors = []

        # 检查必填字段
        data = self._get_data(data_source)
        for item in data:
            if not item.get("id"):
                errors.append({
                    "type": "missing_id",
                    "data": item
                })

        return errors

    async def _validate_consistency(
        self,
        data_source: str
    ) -> List[Dict[str, Any]]:
        """
        验证数据一致性

        Args:
            data_source: 数据源

        Returns:
            错误列表
        """
        errors = []

        # 检查引用关系
        data = self._get_data(data_source)
        for item in data:
            references = item.get("references", [])
            for ref in references:
                if not self._data_exists(ref):
                    errors.append({
                        "type": "invalid_reference",
                        "reference": ref,
                        "data": item
                    })

        return errors

    async def _validate_business_logic(
        self,
        data_source: str
    ) -> List[Dict[str, Any]]:
        """
        验证业务逻辑

        Args:
            data_source: 数据源

        Returns:
            错误列表
        """
        errors = []

        # 检查业务规则
        data = self._get_data(data_source)
        for item in data:
            if item.get("version") and not self._is_valid_version(item.get("version")):
                errors.append({
                    "type": "invalid_version",
                    "version": item.get("version"),
                    "data": item
                })

        return errors

    def _get_data(self, data_source: str) -> List[Dict[str, Any]]:
        """获取数据"""
        return []

    def _data_exists(self, data_id: str) -> bool:
        """检查数据是否存在"""
        return True

    def _is_valid_version(self, version: str) -> bool:
        """检查版本是否有效"""
        return True
```

---

## 📊 更新统计

### 更新频率统计

| 数据源 | 更新频率 | 每周更新次数 | 每月更新次数 |
|--------|---------|-------------|-------------|
| 国家规范 | 每周 | 1 | 4 |
| 地方标准 | 每月 | 0.25 | 1 |
| 材料价格 | 每天 | 7 | 30 |
| 国家统计局数据 | 每季度 | 0.25 | 1 |
| 行业新闻 | 实时 | - | - |

---

## 🎯 应用价值

### 1. 实时更新

- 实时获取最新信息
- 自动更新知识底座
- 保持知识时效性

### 2. 增量更新

- 最小化更新成本
- 减少数据传输
- 提高更新效率

### 3. 自动化

- 自动检测更新
- 自动执行更新
- 自动验证更新

---

## 📈 性能指标

| 指标 | 目标值 | 当前值 | 状态 |
|------|--------|--------|------|
| 更新检测时间 | <1s | - | 待测试 |
| 增量更新时间 | <5s | - | 待测试 |
| 更新验证时间 | <2s | - | 待测试 |
| 回滚时间 | <3s | - | 待测试 |

---

**文档版本**: 1.0
**最后更新**: 2026-03-14
**审核状态**: ✅ 已审核
**下一步**: 实现增量更新原型
