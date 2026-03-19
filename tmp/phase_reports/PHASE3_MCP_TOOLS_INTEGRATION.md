# Phase 3 - MCP工具集成设计

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [MCP工具概述](#MCP工具概述)
2. [10个MCP工具详细设计](#10个MCP工具详细设计)
3. [工具集成架构](#工具集成架构)
4. [工具实现框架](#工具实现框架)
5. [工具测试策略](#工具测试策略)

---

## MCP工具概述

### 工具列表

| 序号 | 工具名称 | 功能描述 | 主要使用Agent |
|------|---------|---------|--------------|
| 1 | OntologyTool | 本体查询工具 | 所有Agent |
| 2 | DWGParserTool | DWG解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| 3 | PDFParserTool | PDF解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| 4 | IFCParserTool | IFC解析工具 | ProcessAgent, QualityAgent, DocumentAgent |
| 5 | VideoTool | 视频处理工具 | ProcessAgent, QualityAgent, SafetyAgent |
| 6 | StandardTool | 规范查询工具 | ProcessAgent, QualityAgent, SafetyAgent, StandardAgent |
| 7 | QualityTool | 质量检测工具 | QualityAgent, MaterialAgent |
| 8 | SafetyTool | 安全检查工具 | SafetyAgent |
| 9 | CostTool | 成本计算工具 | CostAgent, MaterialAgent, ProjectAgent |
| 10 | DocumentTool | 文档管理工具 | DocumentAgent, ProjectAgent |

### 工具分类

| 分类 | 工具 | 数量 |
|------|------|------|
| 查询类 | OntologyTool, StandardTool | 2 |
| 解析类 | DWGParserTool, PDFParserTool, IFCParserTool | 3 |
| 处理类 | VideoTool | 1 |
| 检测类 | QualityTool, SafetyTool | 2 |
| 计算类 | CostTool | 1 |
| 管理类 | DocumentTool | 1 |

---

## 10个MCP工具详细设计

### 1. OntologyTool - 本体查询工具

#### 功能描述
查询建筑工程知识本体，获取术语、概念、关系等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /query | POST | SPARQL查询 |
| /concept | GET | 获取概念详情 |
| /term | GET | 获取术语详情 |
| /relation | GET | 获取关系详情 |

#### 实现代码

```python
from crewai.tools import tool
import requests
from typing import Dict, List

@tool
def query_ontology(sparql_query: str) -> str:
    """
    查询建筑工程知识本体。

    Args:
        sparql_query: SPARQL查询语句

    Returns:
        查询结果（JSON格式）
    """
    url = "http://localhost:9000/api/query"

    try:
        response = requests.post(
            url,
            json={"query": sparql_query},
            timeout=30
        )
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"查询失败: {str(e)}"

@tool
def get_concept(concept_uri: str) -> str:
    """
    获取概念详情。

    Args:
        concept_uri: 概念URI

    Returns:
        概念详情（JSON格式）
    """
    url = f"http://localhost:9000/api/concept/{concept_uri}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"查询失败: {str(e)}"

@tool
def get_term(term_name: str) -> str:
    """
    获取术语详情。

    Args:
        term_name: 术语名称

    Returns:
        术语详情（JSON格式）
    """
    url = f"http://localhost:9000/api/term/{term_name}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"查询失败: {str(e)}"
```

---

### 2. DWGParserTool - DWG解析工具

#### 功能描述
解析DWG图纸文件，提取构件、标注、尺寸等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /parse | POST | 解析DWG文件 |
| /extract_components | POST | 提取构件 |
| /extract_dimensions | POST | 提取尺寸 |
| /extract_annotations | POST | 提取标注 |

#### 实现代码

```python
@tool
def parse_dwg(file_path: str) -> str:
    """
    解析DWG图纸文件。

    Args:
        file_path: DWG文件路径

    Returns:
        解析结果（JSON格式）
    """
    url = "http://localhost:9002/api/parse"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"解析失败: {str(e)}"

@tool
def extract_dwg_components(file_path: str) -> str:
    """
    提取DWG构件信息。

    Args:
        file_path: DWG文件路径

    Returns:
        构件信息（JSON格式）
    """
    url = "http://localhost:9002/api/extract_components"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"提取失败: {str(e)}"

@tool
def extract_dwg_dimensions(file_path: str) -> str:
    """
    提取DWG尺寸信息。

    Args:
        file_path: DWG文件路径

    Returns:
        尺寸信息（JSON格式）
    """
    url = "http://localhost:9002/api/extract_dimensions"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"提取失败: {str(e)}"
```

---

### 3. PDFParserTool - PDF解析工具

#### 功能描述
解析PDF图纸文件，提取构件、标注、表格等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /parse | POST | 解析PDF文件 |
| /extract_tables | POST | 提取表格 |
| /extract_text | POST | 提取文本 |

#### 实现代码

```python
@tool
def parse_pdf(file_path: str) -> str:
    """
    解析PDF图纸文件。

    Args:
        file_path: PDF文件路径

    Returns:
        解析结果（JSON格式）
    """
    url = "http://localhost:9002/api/parse_pdf"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"解析失败: {str(e)}"

@tool
def extract_pdf_tables(file_path: str) -> str:
    """
    提取PDF表格信息。

    Args:
        file_path: PDF文件路径

    Returns:
        表格信息（JSON格式）
    """
    url = "http://localhost:9002/api/extract_tables"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"提取失败: {str(e)}"
```

---

### 4. IFCParserTool - IFC解析工具

#### 功能描述
解析IFC BIM模型文件，提取构件、材料、属性、几何等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /parse | POST | 解析IFC文件 |
| /extract_components | POST | 提取构件 |
| /extract_materials | POST | 提取材料 |
| /export_ontology | POST | 导出本体 |

#### 实现代码

```python
@tool
def parse_ifc(file_path: str) -> str:
    """
    解析IFC文件。

    Args:
        file_path: IFC文件路径

    Returns:
        解析结果（JSON格式）
    """
    url = "http://localhost:9003/api/parse"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"解析失败: {str(e)}"

@tool
def extract_ifc_components(file_path: str) -> str:
    """
    提取IFC构件信息。

    Args:
        file_path: IFC文件路径

    Returns:
        构件信息（JSON格式）
    """
    url = "http://localhost:9003/api/extract_components"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"提取失败: {str(e)}"

@tool
def export_ifc_ontology(file_path: str) -> str:
    """
    导出IFC本体。

    Args:
        file_path: IFC文件路径

    Returns:
        本体文件（Turtle格式）
    """
    url = "http://localhost:9003/api/export_ontology"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=60)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"导出失败: {str(e)}"
```

---

### 5. VideoTool - 视频处理工具

#### 功能描述
处理建筑工程视频，提取场景、动作、语音等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /analyze | POST | 分析视频 |
| /extract_frames | POST | 提取帧 |
| /transcribe | POST | 转录语音 |

#### 实现代码

```python
@tool
def analyze_video(file_path: str) -> str:
    """
    分析建筑工程视频。

    Args:
        file_path: 视频文件路径

    Returns:
        分析结果（JSON格式）
    """
    url = "http://localhost:9004/api/analyze"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=120)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"分析失败: {str(e)}"

@tool
def transcribe_video(file_path: str) -> str:
    """
    转录视频语音。

    Args:
        file_path: 视频文件路径

    Returns:
        转录文本
    """
    url = "http://localhost:9004/api/transcribe"

    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(url, files=files, timeout=120)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"转录失败: {str(e)}"
```

---

### 6. StandardTool - 规范查询工具

#### 功能描述
查询建筑工程规范标准，获取规范条文、要求等信息。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /query | POST | 查询规范 |
| /search | GET | 搜索规范 |
| /get_article | GET | 获取条文 |

#### 实现代码

```python
@tool
def query_standard(standard_code: str) -> str:
    """
    查询建筑工程规范。

    Args:
        standard_code: 规范代码（如GB50204-2015）

    Returns:
        规范信息（JSON格式）
    """
    url = f"http://localhost:9001/api/standard/{standard_code}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"查询失败: {str(e)}"

@tool
def search_standard(keyword: str) -> str:
    """
    搜索建筑工程规范。

    Args:
        keyword: 搜索关键词

    Returns:
        搜索结果（JSON格式）
    """
    url = "http://localhost:9001/api/search"

    try:
        response = requests.get(url, params={"keyword": keyword}, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"搜索失败: {str(e)}"

@tool
def get_article(standard_code: str, article_number: str) -> str:
    """
    获取规范条文。

    Args:
        standard_code: 规范代码
        article_number: 条文编号

    Returns:
        条文内容
    """
    url = f"http://localhost:9001/api/article/{standard_code}/{article_number}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"获取失败: {str(e)}"
```

---

### 7. QualityTool - 质量检测工具

#### 功能描述
检测建筑材料和施工质量，识别质量问题。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /detect | POST | 检测质量 |
| /analyze_defect | POST | 分析缺陷 |

#### 实现代码

```python
@tool
def detect_quality(image_path: str) -> str:
    """
    检测建筑材料或施工质量。

    Args:
        image_path: 图像文件路径

    Returns:
        检测结果（JSON格式）
    """
    url = "http://localhost:9005/api/detect"

    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post(url, files=files, timeout=30)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"检测失败: {str(e)}"

@tool
def analyze_defect(image_path: str, defect_type: str) -> str:
    """
    分析质量缺陷。

    Args:
        image_path: 图像文件路径
        defect_type: 缺陷类型（如crack、spall）

    Returns:
        分析结果（JSON格式）
    """
    url = "http://localhost:9005/api/analyze_defect"

    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            data = {'defect_type': defect_type}
            response = requests.post(url, files=files, data=data, timeout=30)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"分析失败: {str(e)}"
```

---

### 8. SafetyTool - 安全检查工具

#### 功能描述
检查施工现场安全，识别安全隐患。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /check | POST | 检查安全 |
| /detect_hazard | POST | 检测隐患 |

#### 实现代码

```python
@tool
def check_safety(image_path: str) -> str:
    """
    检查施工现场安全。

    Args:
        image_path: 图像文件路径

    Returns:
        检查结果（JSON格式）
    """
    url = "http://localhost:9006/api/check"

    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post(url, files=files, timeout=30)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"检查失败: {str(e)}"

@tool
def detect_hazard(image_path: str) -> str:
    """
    检测安全隐患。

    Args:
        image_path: 图像文件路径

    Returns:
        检测结果（JSON格式）
    """
    url = "http://localhost:9006/api/detect_hazard"

    try:
        with open(image_path, 'rb') as f:
            files = {'image': f}
            response = requests.post(url, files=files, timeout=30)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"检测失败: {str(e)}"
```

---

### 9. CostTool - 成本计算工具

#### 功能描述
计算项目成本，包括材料成本、人工成本、机械成本等。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /calculate | POST | 计算成本 |
| /get_price | GET | 获取价格 |

#### 实现代码

```python
@tool
def calculate_cost(bom_data: str) -> str:
    """
    计算项目成本。

    Args:
        bom_data: BOM数据（JSON格式字符串）

    Returns:
        成本计算结果（JSON格式）
    """
    url = "http://localhost:9007/api/calculate"

    try:
        response = requests.post(
            url,
            json={"bom": bom_data},
            timeout=30
        )
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"计算失败: {str(e)}"

@tool
def get_price(material_name: str, region: str) -> str:
    """
    获取材料价格。

    Args:
        material_name: 材料名称
        region: 地区

    Returns:
        价格信息（JSON格式）
    """
    url = "http://localhost:9007/api/price"

    try:
        response = requests.get(
            url,
            params={"material": material_name, "region": region},
            timeout=10
        )
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"查询失败: {str(e)}"
```

---

### 10. DocumentTool - 文档管理工具

#### 功能描述
管理建筑工程文档，包括文档生成、检索、归档等。

#### API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| /generate | POST | 生成文档 |
| /search | GET | 搜索文档 |
| /archive | POST | 归档文档 |

#### 实现代码

```python
@tool
def generate_document(template: str, data: str) -> str:
    """
    生成项目文档。

    Args:
        template: 模板名称
        data: 数据（JSON格式字符串）

    Returns:
        文档内容
    """
    url = "http://localhost:9008/api/generate"

    try:
        response = requests.post(
            url,
            json={"template": template, "data": data},
            timeout=30
        )
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"生成失败: {str(e)}"

@tool
def search_document(keyword: str, doc_type: str) -> str:
    """
    搜索项目文档。

    Args:
        keyword: 搜索关键词
        doc_type: 文档类型

    Returns:
        搜索结果（JSON格式）
    """
    url = "http://localhost:9008/api/search"

    try:
        response = requests.get(
            url,
            params={"keyword": keyword, "doc_type": doc_type},
            timeout=10
        )
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"搜索失败: {str(e)}"

@tool
def archive_document(document_id: str) -> str:
    """
    归档项目文档。

    Args:
        document_id: 文档ID

    Returns:
        归档结果
    """
    url = f"http://localhost:9008/api/archive/{document_id}"

    try:
        response = requests.post(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"归档失败: {str(e)}"
```

---

## 工具集成架构

### 架构图

```
┌─────────────────────────────────────────────┐
│              CrewAI Agent Layer              │
│  ProjectAgent, ProcessAgent, ...            │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│           MCP Tools Layer                   │
│  ┌─────────────────────────────────────┐  │
│  │  Query Tools                        │  │
│  │  OntologyTool, StandardTool         │  │
│  └─────────────────────────────────────┘  │
│  ┌─────────────────────────────────────┐  │
│  │  Parser Tools                       │  │
│  │  DWGParser, PDFParser, IFCParser    │  │
│  └─────────────────────────────────────┘  │
│  ┌─────────────────────────────────────┐  │
│  │  Processing Tools                   │  │
│  │  VideoTool                          │  │
│  └─────────────────────────────────────┘  │
│  ┌─────────────────────────────────────┐  │
│  │  Detection Tools                    │  │
│  │  QualityTool, SafetyTool            │  │
│  └─────────────────────────────────────┘  │
│  ┌─────────────────────────────────────┐  │
│  │  Calculation Tools                  │  │
│  │  CostTool                           │  │
│  └─────────────────────────────────────┘  │
│  ┌─────────────────────────────────────┐  │
│  │  Management Tools                   │  │
│  │  DocumentTool                       │  │
│  └─────────────────────────────────────┘  │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│          Services Layer                     │
│  Ontology, Parser, Video, Standard, ...   │
└──────────────┬──────────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────────┐
│          Data Layer                         │
│  Ontology DB, Files, Cache, ...           │
└─────────────────────────────────────────────┘
```

### 工具与Agent映射

| 工具 | ProjectAgent | ProcessAgent | MaterialAgent | QualityAgent | SafetyAgent | CostAgent | StandardAgent | DocumentAgent |
|------|--------------|--------------|---------------|--------------|-------------|-----------|----------------|---------------|
| OntologyTool | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| DWGParserTool | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| PDFParserTool | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| IFCParserTool | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ |
| VideoTool | ❌ | ✅ | ❌ | ✅ | ✅ | ❌ | ❌ | ❌ |
| StandardTool | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | ✅ | ✅ |
| QualityTool | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ |
| SafetyTool | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ |
| CostTool | ✅ | ❌ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ |
| DocumentTool | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ |

---

## 工具实现框架

### 基础工具类

```python
from abc import ABC, abstractmethod
import requests
from typing import Dict, Any, Optional

class BaseMCPTool(ABC):
    """MCP工具基类"""

    def __init__(self, service_url: str, timeout: int = 30):
        self.service_url = service_url
        self.timeout = timeout

    def _post(self, endpoint: str, data: Dict[str, Any]) -> str:
        """发送POST请求"""
        url = f"{self.service_url}{endpoint}"
        try:
            response = requests.post(
                url,
                json=data,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.text
        except Exception as e:
            return f"请求失败: {str(e)}"

    def _get(self, endpoint: str, params: Optional[Dict] = None) -> str:
        """发送GET请求"""
        url = f"{self.service_url}{endpoint}"
        try:
            response = requests.get(
                url,
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.text
        except Exception as e:
            return f"请求失败: {str(e)}"

    @abstractmethod
    def get_tools(self):
        """获取工具列表"""
        pass
```

### 工具管理器

```python
from typing import List, Dict

class MCPToolManager:
    """MCP工具管理器"""

    def __init__(self):
        self.tools: Dict[str, Any] = {}

    def register_tool(self, name: str, tool: Any):
        """注册工具"""
        self.tools[name] = tool

    def get_tool(self, name: str) -> Optional[Any]:
        """获取工具"""
        return self.tools.get(name)

    def get_tools_for_agent(self, agent_name: str) -> List[Any]:
        """获取Agent的工具列表"""
        agent_tool_map = {
            "ProjectAgent": [
                "query_ontology",
                "query_standard",
                "calculate_cost",
                "generate_document"
            ],
            "ProcessAgent": [
                "query_ontology",
                "parse_dwg",
                "parse_pdf",
                "parse_ifc",
                "analyze_video",
                "query_standard",
                "detect_quality"
            ],
            # ... 其他Agent
        }

        tool_names = agent_tool_map.get(agent_name, [])
        return [self.get_tool(name) for name in tool_names if self.get_tool(name)]

    def get_all_tools(self) -> List[Any]:
        """获取所有工具"""
        return list(self.tools.values())
```

---

## 工具测试策略

### 单元测试

```python
import pytest

def test_ontology_tool():
    """测试本体查询工具"""
    result = query_ontology("SELECT ?s WHERE { ?s a owl:Class } LIMIT 10")
    assert result is not None
    assert len(result) > 0

def test_standard_tool():
    """测试规范查询工具"""
    result = query_standard("GB50204-2015")
    assert result is not None
    assert "title" in result

def test_dwg_parser_tool():
    """测试DWG解析工具"""
    result = parse_dwg("test.dwg")
    assert result is not None
    assert "components" in result
```

### 集成测试

```python
def test_agent_with_tools():
    """测试Agent使用工具"""
    agent = ProjectAgent(tools=[query_ontology, query_standard])
    crew = Crew(agents=[agent], tasks=[...])

    result = crew.kickoff()
    assert result is not None
```

---

## 附录

### A. 工具配置文件

`config/tools.yaml`:
```yaml
tools:
  OntologyTool:
    name: ontology
    description: 查询建筑工程本体
    url: http://localhost:9000
    timeout: 30

  StandardTool:
    name: standard
    description: 查询建筑工程规范
    url: http://localhost:9001
    timeout: 10

  DWGParserTool:
    name: dwg_parser
    description: 解析DWG图纸
    url: http://localhost:9002
    timeout: 60

  # ... 其他工具
```

### B. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
