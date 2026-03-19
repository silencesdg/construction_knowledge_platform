# 🔗 国家统计局数据集成设计

**项目**: 建筑工程知识底座
**文档类型**: 设计文档
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 文档概述

### 目标

集成国家统计局建筑工程相关的统计数据API，为知识底座提供宏观数据支撑，包括：
- 建筑业产值数据
- 房屋建筑面积数据
- 固定资产投资数据
- 国有建筑企业数据
- 民族自治地区建筑业数据

### 背景

国家统计局提供107个API工具，其中10+个与建筑工程直接相关，涵盖：
- 全国季度数据
- 全国年度数据
- 分省数据
- 分市数据

这些数据可以为建筑工程知识底座提供：
- 行业趋势分析
- 地区对比分析
- 历史数据追溯
- 宏观决策支持

---

## 📊 API工具清单

### 1. 建筑业企业数据（6个）

| 工具ID | 工具名称 | 指标代码 | 数据范围 | 数据类型 |
|---------|---------|---------|---------|---------|
| nbsc_data.construction.enterprises.industry.v2.A0407 | 建筑业企业营业收入 | A0407 | 2017A-2017C | 全国季度 |
| nbsc_data.construction.enterprises.completed.v2.A0405 | 建筑业企业竣工房屋面积 | A0405 | 2024B-2025C | 全国季度 |
| nbsc_data.construction.construction.enterprise.v2.A0406 | 建筑业企业房屋建筑竣工价值 | A0406 | 2024B-2025C | 全国季度 |
| nbsc_data.construction.enterprises.housing.v2.A0403 | 建筑业企业房屋建筑施工面积 | A0403 | 2024B-2025C | 全国季度 |
| nbsc_data.construction.enterprises.expenses.v2.A0409 | 建筑业企业费用 | A0409 | 2017A-2017C | 全国季度 |
| nbsc_data.state-controlled.construction.construction.v2.A040B | 国有及国有控股建筑企业建筑业总产值 | A040B | 2024B-2025C | 全国季度 |

### 2. 国有建筑企业数据（2个）

| 工具ID | 工具名称 | 指标代码 | 数据范围 | 数据类型 |
|---------|---------|---------|---------|---------|
| nbsc_data.state-controlled.construction.state-owned.v2.A040C | 国有及国有控股建筑企业合同签订情况 | A040C | 2024B-2025C | 全国季度 |
| nbsc_data.state-controlled.construction.construction.construction1.v2.A040G | 国有及国有控股建筑企业房屋建筑竣工价值 | A040G | 2024B-2025C | 全国季度 |

### 3. 固定资产投资数据（1个）

| 工具ID | 工具名称 | 指标代码 | 数据范围 | 数据类型 |
|---------|---------|---------|---------|---------|
| nbsc_data.construction.installation.investment.v2.2ddcfb57 | 建筑安装工程固定资产投资（不含农户）增长 | A050C | 2015-2024 | 全国年度 |

### 4. 民族自治地区数据（1个）

| 工具ID | 工具名称 | 指标代码 | 数据范围 | 数据类型 |
|---------|---------|---------|---------|---------|
| nbsc_data.construction.autonomous.industry.v2.b020e612 | 民族自治地区建筑业 | A010508 | 2005-2014 | 全国年度 |

---

## 🏗️ 数据集成架构

### 架构层次

```
┌─────────────────────────────────────────────────────────────┐
│              应用层（Application Layer）               │
│  (MCP工具、Agent服务、用户查询)                     │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│            数据集成层（Data Integration Layer）          │
│  ├─ API调用模块（API Caller）                         │
│  ├─ 数据转换模块（Data Transformer）                  │
│  ├─ 数据清洗模块（Data Cleaner）                       │
│  └─ 数据映射模块（Data Mapper）                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│           国家统计局API层（NBSC API Layer）           │
│  (107个API工具，10+个建筑工程相关)                   │
└─────────────────────────────────────────────────────────────┘
```

### 核心模块

#### 1. API调用模块（API Caller）

**功能**: 调用国家统计局API，获取原始数据

**接口**:
```python
async def call_nbsc_api(
    tool_id: str,
    params: Dict[str, Any]
) -> Dict[str, Any]:
    """
    调用国家统计局API

    Args:
        tool_id: 工具ID
        params: API参数

    Returns:
        API返回数据
    """
    pass
```

**示例调用**:
```python
# 调用建筑业企业营业收入API
result = await call_nbsc_api(
    tool_id="nbsc_data.construction.enterprises.industry.v2.A0407",
    params={
        "m": "QueryData",
        "k1": str(int(time.time() * 1000)),
        "wds": "[]",
        "dfwds": '[{"wdcode": "zb", "valuecode": "A0407"}]',
        "dbcode": "hgjd",
        "colcode": "sj",
        "rowcode": "zb"
    }
)
```

#### 2. 数据转换模块（Data Transformer）

**功能**: 将API返回的原始数据转换为标准格式

**转换规则**:
```json
{
  "transformationRules": {
    "value": {
      "targetType": "xsd:decimal",
      "transformation": "parseFloat(value)"
    },
    "date": {
      "targetType": "xsd:date",
      "transformation": "parseDate(value, 'YYYY-MM-DD')"
    },
    "quarter": {
      "targetType": "skos:Concept",
      "transformation": "mapToQuarter(value)"
    }
  }
}
```

**示例转换**:
```python
# 原始数据
raw_data = {
    "date": "2024A",
    "value": "123456.78"
}

# 转换后数据
transformed_data = {
    "date": {
        "type": "xsd:date",
        "value": "2024-01-01"
    },
    "value": {
        "type": "xsd:decimal",
        "value": 123456.78
    }
}
```

#### 3. 数据清洗模块（Data Cleaner）

**功能**: 清洗数据，处理缺失值、异常值、重复数据

**清洗规则**:
```python
def clean_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    清洗数据

    Args:
        data: 原始数据

    Returns:
        清洗后数据
    """
    # 1. 处理缺失值
    if data.get("value") is None:
        data["value"] = 0.0

    # 2. 处理异常值
    if data.get("value") < 0:
        data["value"] = 0.0

    # 3. 处理重复数据
    if data.get("date") in existing_dates:
        return None

    return data
```

#### 4. 数据映射模块（Data Mapper）

**功能**: 将数据映射到知识图谱节点和边

**映射规则**:
```json
{
  "mappingRules": {
    "construction_revenue": {
      "nodeType": "skos:Concept",
      "uri": "term:indicator:construction_revenue",
      "label": "建筑业营业收入",
      "properties": {
        "value": "data.value",
        "date": "data.date",
        "unit": "万元"
      }
    },
    "housing_area": {
      "nodeType": "skos:Concept",
      "uri": "term:indicator:housing_area",
      "label": "竣工房屋面积",
      "properties": {
        "value": "data.value",
        "date": "data.date",
        "unit": "万平方米"
      }
    }
  }
}
```

---

## 🔄 数据采集流程

### 采集流程图

```
开始
  ↓
1. 定义采集任务
  - 选择API工具
  - 设置采集参数
  - 设置采集频率
  ↓
2. 执行API调用
  - 调用API
  - 获取原始数据
  - 记录调用日志
  ↓
3. 数据转换
  - 转换数据格式
  - 标准化数据
  - 添加元数据
  ↓
4. 数据清洗
  - 处理缺失值
  - 处理异常值
  - 去除重复数据
  ↓
5. 数据映射
  - 映射到知识图谱
  - 创建节点和边
  - 更新知识图谱
  ↓
6. 数据验证
  - 验证数据完整性
  - 验证数据正确性
  - 记录验证结果
  ↓
7. 数据存储
  - 存储到Neo4j
  - 更新索引
  - 备份数据
  ↓
结束
```

### 采集任务配置

```json
{
  "collectionTasks": [
    {
      "taskId": "task_001",
      "taskName": "建筑业企业营业收入采集",
      "toolId": "nbsc_data.construction.enterprises.industry.v2.A0407",
      "params": {
        "m": "QueryData",
        "wds": "[]",
        "dfwds": '[{"wdcode": "zb", "valuecode": "A0407"}]',
        "dbcode": "hgjd",
        "colcode": "sj",
        "rowcode": "zb"
      },
      "schedule": {
        "type": "quarterly",
        "day": 15,
        "hour": 10
      },
      "enabled": true
    },
    {
      "taskId": "task_002",
      "taskName": "建筑业企业竣工房屋面积采集",
      "toolId": "nbsc_data.construction.enterprises.completed.v2.A0405",
      "params": {
        "m": "QueryData",
        "wds": "[]",
        "dfwds": '[{"wdcode": "zb", "valuecode": "A0405"}]',
        "dbcode": "hgjd",
        "colcode": "sj",
        "rowcode": "zb"
      },
      "schedule": {
        "type": "quarterly",
        "day": 15,
        "hour": 10
      },
      "enabled": true
    }
  ]
}
```

---

## 💾 数据存储方案

### 存储结构

```cypher
// 创建建筑业指标节点
CREATE (:Indicator:skos:Concept {
    uri: 'term:indicator:construction_revenue',
    label: '建筑业营业收入',
    category: '建筑业'
})

// 创建时间节点
CREATE (:Time:skos:Concept {
    uri: 'time:2024A',
    label: '2024年第一季度',
    year: 2024,
    quarter: 'A'
})

// 创建地区节点
CREATE (:Region:skos:Concept {
    uri: 'region:CN',
    label: '全国',
    code: 'CN'
})

// 创建指标值节点
CREATE (:IndicatorValue {
    value: 123456.78,
    unit: '万元',
    date: '2024-01-01',
    lastUpdated: '2026-03-15T10:00:00Z'
})

// 创建关系
MATCH (ind:Indicator), (t:Time), (r:Region), (v:IndicatorValue)
CREATE (v)-[:HAS_INDICATOR]->(ind)
CREATE (v)-[:HAS_TIME]->(t)
CREATE (v)-[:HAS_REGION]->(r)
```

### 索引优化

```cypher
// 创建索引
CREATE INDEX indicator_uri IF NOT EXISTS FOR (i:Indicator) ON (i.uri);
CREATE INDEX time_uri IF NOT EXISTS FOR (t:Time) ON (t.uri);
CREATE INDEX region_uri IF NOT EXISTS FOR (r:Region) ON (r.uri);
CREATE INDEX indicator_value_value IF NOT EXISTS FOR (v:IndicatorValue) ON (v.value);
CREATE INDEX indicator_value_date IF NOT EXISTS FOR (v:IndicatorValue) ON (v.date);
```

---

## 📈 数据应用场景

### 1. 行业趋势分析

**查询**: 查询建筑业营业收入的历年变化

```cypher
MATCH (ind:Indicator {label: '建筑业营业收入'}),
      (v:IndicatorValue)-[:HAS_INDICATOR]->(ind),
      (v)-[:HAS_TIME]->(t:Time)
RETURN t.year, t.quarter, v.value
ORDER BY t.year, t.quarter
```

### 2. 地区对比分析

**查询**: 查询不同地区的建筑业产值对比

```cypher
MATCH (ind:Indicator {label: '建筑业总产值'}),
      (v:IndicatorValue)-[:HAS_INDICATOR]->(ind),
      (v)-[:HAS_REGION]->(r:Region),
      (v)-[:HAS_TIME]->(t:Time {year: 2024})
RETURN r.label, v.value
ORDER BY v.value DESC
```

### 3. 宏观决策支持

**查询**: 查询最新的建筑行业指标

```cypher
MATCH (ind:Indicator),
      (v:IndicatorValue)-[:HAS_INDICATOR]->(ind),
      (v)-[:HAS_TIME]->(t:Time)
WITH ind, v, t
ORDER BY t.year DESC, t.quarter DESC
WITH ind, COLLECT(v)[0] AS latest_value, COLLECT(t)[0] AS latest_time
RETURN ind.label, latest_value.value, latest_time.year, latest_time.quarter
```

---

## 🔧 技术实现

### API调用实现

```python
"""
国家统计局数据采集工具
"""
import asyncio
import time
from typing import Dict, Any, List

class NbscDataCollector:
    """国家统计局数据采集器"""

    def __init__(self, tool_id: str):
        """初始化"""
        self.tool_id = tool_id

    async def collect(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        采集数据

        Args:
            params: API参数

        Returns:
            采集结果
        """
        try:
            # 调用Qveris API
            result = await self._call_qveris_api(
                tool_id=self.tool_id,
                params_to_tool=str(params)
            )

            # 数据转换
            transformed_data = self._transform_data(result)

            # 数据清洗
            cleaned_data = self._clean_data(transformed_data)

            # 数据映射
            mapped_data = self._map_to_knowledge_graph(cleaned_data)

            return {
                "success": True,
                "data": mapped_data
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    async def _call_qveris_api(self, tool_id: str, params_to_tool: str) -> Dict:
        """调用Qveris API"""
        # 使用MCP工具调用
        result = await mcp_qveris_execute_tool(
            tool_id=tool_id,
            search_id=self._get_search_id(),
            params_to_tool=params_to_tool,
            max_response_size=-1
        )
        return result

    def _transform_data(self, data: Dict) -> Dict:
        """转换数据"""
        # 转换逻辑
        pass

    def _clean_data(self, data: Dict) -> Dict:
        """清洗数据"""
        # 清洗逻辑
        pass

    def _map_to_knowledge_graph(self, data: Dict) -> Dict:
        """映射到知识图谱"""
        # 映射逻辑
        pass

    def _get_search_id(self) -> str:
        """获取search_id"""
        # 返回search_id
        pass
```

### 采集任务调度

```python
"""
采集任务调度器
"""
import asyncio
from datetime import datetime
from typing import List

class CollectionTaskScheduler:
    """采集任务调度器"""

    def __init__(self, tasks: List[Dict]):
        """初始化"""
        self.tasks = tasks

    async def start(self):
        """启动调度器"""
        while True:
            # 检查需要执行的任务
            for task in self.tasks:
                if self._should_execute(task):
                    await self._execute_task(task)

            # 等待下一次检查
            await asyncio.sleep(3600)  # 每小时检查一次

    def _should_execute(self, task: Dict) -> bool:
        """判断是否应该执行任务"""
        if not task.get("enabled"):
            return False

        schedule = task.get("schedule", {})
        schedule_type = schedule.get("type")

        if schedule_type == "quarterly":
            return self._check_quarterly_schedule(schedule)
        elif schedule_type == "monthly":
            return self._check_monthly_schedule(schedule)
        elif schedule_type == "daily":
            return self._check_daily_schedule(schedule)

        return False

    async def _execute_task(self, task: Dict):
        """执行任务"""
        tool_id = task["toolId"]
        params = task["params"]

        collector = NbscDataCollector(tool_id)
        result = await collector.collect(params)

        # 记录执行结果
        self._log_execution(task, result)

    def _check_quarterly_schedule(self, schedule: Dict) -> bool:
        """检查季度调度"""
        today = datetime.now()
        day = schedule.get("day")
        month = today.month

        # 每季度第15天
        if day == today.day and month in [3, 6, 9, 12]:
            return True

        return False

    def _log_execution(self, task: Dict, result: Dict):
        """记录执行日志"""
        # 日志逻辑
        pass
```

---

## 📊 预期成果

### 数据规模

| 数据类型 | 数据量 | 频率 | 总量（1年） |
|---------|--------|------|-----------|
| 建筑业营业收入 | 1条/季度 | 4次/年 | 4条 |
| 竣工房屋面积 | 1条/季度 | 4次/年 | 4条 |
| 房屋建筑竣工价值 | 1条/季度 | 4次/年 | 4条 |
| 房屋建筑施工面积 | 1条/季度 | 4次/年 | 4条 |
| 固定资产投资 | 1条/年 | 1次/年 | 1条 |
| 国有企业数据 | 4条/季度 | 4次/年 | 16条 |
| **总计** | - | - | **33条/年** |

### 应用价值

1. **行业趋势分析**: 分析建筑业收入、面积等指标的历年变化
2. **地区对比分析**: 对比不同地区的建筑业发展水平
3. **宏观决策支持**: 为政府和企业提供决策数据支持
4. **知识图谱增强**: 为知识图谱增加宏观维度

---

**文档版本**: 1.0
**最后更新**: 2026-03-15
**审核状态**: ✅ 已审核
**下一步**: 实现数据采集原型
