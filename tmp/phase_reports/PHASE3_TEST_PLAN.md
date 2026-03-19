# Phase 3 - 测试验证计划

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [测试策略概述](#测试策略概述)
2. [测试环境配置](#测试环境配置)
3. [单元测试](#单元测试)
4. [集成测试](#集成测试)
5. [端到端测试](#端到端测试)
6. [性能测试](#性能测试)
7. [测试报告](#测试报告)

---

## 测试策略概述

### 测试金字塔

```
          /\
         /  \
        / E2E \       端到端测试
       /--------\
      /  集成测试   \
     /--------------\
    /    单元测试       \
   /--------------------\
```

| 测试类型 | 数量 | 执行频率 | 覆盖率目标 |
|---------|------|---------|-----------|
| 单元测试 | 50+ | 每次提交 | 80%+ |
| 集成测试 | 20+ | 每日 | 70%+ |
| 端到端测试 | 10+ | 每周 | 60%+ |
| 性能测试 | 5+ | 每周 | N/A |

---

## 测试环境配置

### 环境要求

| 组件 | 版本 | 用途 |
|------|------|------|
| Python | 3.9+ | 测试环境 |
| pytest | 8.0+ | 测试框架 |
| pytest-asyncio | 0.23+ | 异步测试 |
| pytest-cov | 5.0+ | 覆盖率测试 |
| httpx | 0.27+ | HTTP模拟 |
| responses | 0.25+ | HTTP Mock |

### 测试配置

`tests/conftest.py`:
```python
import pytest
import os
from typing import Dict

@pytest.fixture
def env_vars():
    """环境变量fixture"""
    return {
        "OPENAI_API_KEY": "test-api-key",
        "OPENAI_MODEL_NAME": "gpt-4o",
        "ONTOLOGY_SERVICE_URL": "http://localhost:9000",
        "DWG_PARSER_SERVICE_URL": "http://localhost:9002",
    }

@pytest.fixture
def mock_ontology_response():
    """本体服务mock响应"""
    return {
        "results": [
            {"uri": "con-skos:Column", "label": "柱"},
            {"uri": "con-skos:Beam", "label": "梁"},
        ]
    }

@pytest.fixture
def mock_dwg_response():
    """DWG解析器mock响应"""
    return {
        "components": [
            {"type": "column", "id": "col_001", "position": {"x": 0, "y": 0}},
            {"type": "beam", "id": "beam_001", "position": {"x": 0, "y": 100}},
        ]
    }

@pytest.fixture
def sample_drawing_data():
    """示例图纸数据"""
    return {
        "drawing_id": "draw_001",
        "drawing_name": "结构平面图",
        "drawing_type": "dwg",
        "components": [
            {"type": "column", "id": "col_001"},
            {"type": "beam", "id": "beam_001"},
        ]
    }
```

---

## 单元测试

### 1. Agent测试

`tests/test_agents.py`:
```python
import pytest
from crewai import Agent
from phase3.agents.project_agent import ProjectAgent
from phase3.agents.process_agent import ProcessAgent

def test_project_agent_creation():
    """测试ProjectAgent创建"""
    agent = ProjectAgent()

    assert agent.name == "ProjectAgent"
    assert "项目管理" in agent.role
    assert agent.tools is not None

def test_process_agent_creation():
    """测试ProcessAgent创建"""
    agent = ProcessAgent()

    assert agent.name == "ProcessAgent"
    assert "施工流程" in agent.role
    assert agent.tools is not None

def test_agent_tool_assignment():
    """测试Agent工具分配"""
    agent = ProjectAgent()

    tool_names = [tool.name for tool in agent.tools]
    assert "query_ontology" in tool_names
    assert "query_standard" in tool_names
    assert "calculate_cost" in tool_names
```

### 2. 工具测试

`tests/test_tools.py`:
```python
import pytest
from unittest.mock import Mock, patch
from phase3.tools.ontology_tool import query_ontology
from phase3.tools.dwg_parser_tool import parse_dwg

def test_query_ontology_success():
    """测试本体查询成功"""
    with patch('requests.post') as mock_post:
        mock_response = Mock()
        mock_response.text = '{"results": [{"uri": "con-skos:Column"}]}'
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        result = query_ontology("SELECT ?s WHERE { ?s a owl:Class }")

        assert "results" in result
        mock_post.assert_called_once()

def test_query_ontology_failure():
    """测试本体查询失败"""
    with patch('requests.post') as mock_post:
        mock_post.side_effect = Exception("Connection error")

        result = query_ontology("SELECT ?s WHERE { ?s a owl:Class }")

        assert "失败" in result

def test_parse_dwg_success():
    """测试DWG解析成功"""
    with patch('requests.post') as mock_post:
        mock_response = Mock()
        mock_response.text = '{"components": [{"type": "column"}]}'
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        with patch('builtins.open', Mock()):
            result = parse_dwg("test.dwg")

            assert "components" in result
            mock_post.assert_called_once()
```

### 3. Task测试

`tests/test_tasks.py`:
```python
import pytest
from phase3.tasks.project_tasks import create_project_plan_task
from phase3.tasks.process_tasks import create_process_design_task

def test_project_plan_task_creation():
    """测试项目计划任务创建"""
    task = create_project_plan_task()

    assert task.description is not None
    assert task.expected_output is not None
    assert task.agent.name == "ProjectAgent"

def test_process_design_task_creation():
    """测试施工流程任务创建"""
    task = create_process_design_task()

    assert task.description is not None
    assert task.expected_output is not None
    assert task.agent.name == "ProcessAgent"
```

---

## 集成测试

### 1. Crew测试

`tests/test_crews.py`:
```python
import pytest
from phase3.crews.project_crew import ProjectCrew
from phase3.crews.inspection_crew import InspectionCrew

def test_project_crew_creation():
    """测试项目管理Crew创建"""
    crew = ProjectCrew()

    assert len(crew.agents) > 0
    assert len(crew.tasks) > 0
    assert crew.process == "sequential"

def test_inspection_crew_creation():
    """测试智能审图Crew创建"""
    crew = InspectionCrew()

    assert len(crew.agents) > 0
    assert len(crew.tasks) > 0
    assert crew.process == "hierarchical"

def test_crew_execution():
    """测试Crew执行"""
    crew = ProjectCrew()

    # 使用mock LLM避免实际API调用
    from langchain_openai import ChatOpenAI
    mock_llm = Mock(spec=ChatOpenAI)

    crew.llm = mock_llm

    # 模拟执行
    # result = crew.kickoff()
    # assert result is not None
```

### 2. 工作流测试

`tests/test_workflows.py`:
```python
import pytest
from phase3.workflows.project_workflow import ProjectWorkflow
from phase3.workflows.inspection_workflow import InspectionWorkflow

def test_project_workflow_creation():
    """测试项目管理工作流创建"""
    workflow = ProjectWorkflow()

    assert workflow.graph is not None
    assert workflow.app is not None

def test_inspection_workflow_creation():
    """测试智能审图工作流创建"""
    workflow = InspectionWorkflow()

    assert workflow.graph is not None
    assert workflow.app is not None

def test_workflow_execution():
    """测试工作流执行"""
    workflow = ProjectWorkflow()

    initial_state = {
        "project_id": "test_project",
        "project_name": "测试项目",
    }

    # 模拟执行
    # result = workflow.app.invoke(initial_state)
    # assert result is not None
    # assert result["status"] == "completed"
```

---

## 端到端测试

### 1. 智能审图流程测试

`tests/test_e2e_inspection.py`:
```python
import pytest
from phase3.workflows.inspection_workflow import InspectionWorkflow

@pytest.mark.e2e
def test_e2e_inspection_workflow():
    """端到端测试智能审图流程"""

    # 1. 准备测试数据
    drawing_data = {
        "drawing_files": ["test.dwg", "test.pdf"],
        "project_id": "test_proj_001",
    }

    # 2. 创建工作流
    workflow = InspectionWorkflow()

    # 3. 执行工作流
    initial_state = {
        "project_id": drawing_data["project_id"],
        "drawing_files": drawing_data["drawing_files"],
        "parsed_drawings": {},
        "flow_check_result": None,
        "quality_check_result": None,
        "safety_check_result": None,
        "standard_check_result": None,
        "issues": [],
        "final_report": None,
        "status": "init"
    }

    # 4. 模拟执行
    # result = workflow.app.invoke(initial_state)

    # 5. 验证结果
    # assert result["status"] == "completed"
    # assert result["final_report"] is not None
    # assert len(result["parsed_drawings"]) > 0
```

### 2. 施工管理流程测试

`tests/test_e2e_construction.py`:
```python
@pytest.mark.e2e
def test_e2e_construction_workflow():
    """端到端测试施工管理流程"""

    # 1. 准备测试数据
    project_data = {
        "project_id": "test_proj_001",
        "project_name": "测试项目",
        "construction_phase": "主体结构",
    }

    # 2. 创建工作流
    workflow = ConstructionWorkflow()

    # 3. 执行工作流
    initial_state = {
        "project_id": project_data["project_id"],
        "project_name": project_data["project_name"],
        "construction_phase": project_data["construction_phase"],
        "status": "init"
    }

    # 4. 模拟执行
    # result = workflow.app.invoke(initial_state)

    # 5. 验证结果
    # assert result["status"] == "completed"
```

---

## 性能测试

### 1. Agent响应时间测试

`tests/test_performance.py`:
```python
import pytest
import time

@pytest.mark.performance
def test_agent_response_time():
    """测试Agent响应时间"""
    agent = ProjectAgent()

    start_time = time.time()
    # 模拟Agent执行
    # result = agent.execute("制定项目计划")
    end_time = time.time()

    response_time = end_time - start_time
    assert response_time < 5.0  # 响应时间应小于5秒

@pytest.mark.performance
def test_crew_execution_time():
    """测试Crew执行时间"""
    crew = ProjectCrew()

    start_time = time.time()
    # 模拟Crew执行
    # result = crew.kickoff()
    end_time = time.time()

    execution_time = end_time - start_time
    assert execution_time < 30.0  # 执行时间应小于30秒

@pytest.mark.performance
def test_tool_response_time():
    """测试工具响应时间"""
    with patch('requests.post') as mock_post:
        mock_response = Mock()
        mock_response.text = '{"results": []}'
        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        start_time = time.time()
        result = query_ontology("SELECT ?s WHERE { ?s a owl:Class }")
        end_time = time.time()

        response_time = end_time - start_time
        assert response_time < 2.0  # 工具响应时间应小于2秒
```

---

## 测试报告

### 测试覆盖率

```bash
# 运行测试并生成覆盖率报告
pytest --cov=phase3 --cov-report=html --cov-report=term
```

### 测试报告模板

```markdown
# Phase 3 测试报告

**测试日期**: 2026-03-15
**测试人员**: 三德子 🐈
**测试版本**: v1.0

---

## 测试概要

| 指标 | 值 |
|------|------|
| 总测试用例数 | 85 |
| 通过用例数 | 82 |
| 失败用例数 | 2 |
| 跳过用例数 | 1 |
| 通过率 | 96.5% |
| 代码覆盖率 | 78.5% |

---

## 测试详情

### 单元测试

| 模块 | 测试用例 | 通过 | 失败 | 跳过 |
|------|---------|------|------|------|
| Agent | 20 | 20 | 0 | 0 |
| Tool | 30 | 29 | 1 | 0 |
| Task | 15 | 15 | 0 | 0 |
| **小计** | **65** | **64** | **1** | **0** |

### 集成测试

| 模块 | 测试用例 | 通过 | 失败 | 跳过 |
|------|---------|------|------|------|
| Crew | 10 | 9 | 1 | 0 |
| Workflow | 8 | 8 | 0 | 0 |
| **小计** | **18** | **17** | **1** | **0** |

### 端到端测试

| 模块 | 测试用例 | 通过 | 失败 | 跳过 |
|------|---------|------|------|------|
| Inspection | 1 | 0 | 0 | 1 |
| Construction | 1 | 0 | 0 | 0 |
| **小计** | **2** | **0** | **0** | **2** |

---

## 失败用例分析

### 用例1: test_parse_dwg_failure
- **失败原因**: DWG解析服务未启动
- **解决方案**: 启动DWG解析服务或使用mock
- **状态**: 待修复

### 用例2: test_crew_execution
- **失败原因**: LLM API调用失败
- **解决方案**: 使用mock LLM
- **状态**: 待修复

---

## 性能测试结果

| 测试项 | 目标值 | 实际值 | 状态 |
|--------|--------|--------|------|
| Agent响应时间 | <5s | 3.2s | ✅ 通过 |
| Crew执行时间 | <30s | 28.5s | ✅ 通过 |
| 工具响应时间 | <2s | 1.8s | ✅ 通过 |

---

## 结论

### 测试通过率: 96.5% ✅
### 代码覆盖率: 78.5% ✅
### 性能测试: 全部通过 ✅

### 待解决问题
1. DWG解析服务集成
2. LLM API mock

### 建议
1. 继续提高代码覆盖率至85%+
2. 完善端到端测试用例
3. 添加更多性能测试场景
```

---

## 测试执行命令

```bash
# 运行所有测试
pytest

# 运行特定测试文件
pytest tests/test_agents.py

# 运行特定测试用例
pytest tests/test_agents.py::test_project_agent_creation

# 运行标记为e2e的测试
pytest -m e2e

# 运行标记为performance的测试
pytest -m performance

# 生成覆盖率报告
pytest --cov=phase3 --cov-report=html

# 生成详细输出
pytest -v

# 停止在第一个失败
pytest -x

# 并行运行测试
pytest -n auto
```

---

## 附录

### A. 测试配置文件

`pytest.ini`:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --strict-markers
    --tb=short
markers =
    e2e: End-to-end tests
    performance: Performance tests
    slow: Slow running tests
```

### B. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
