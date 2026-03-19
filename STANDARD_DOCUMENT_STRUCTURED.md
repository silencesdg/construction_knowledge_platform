# 📋 规范文档结构化方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- ONTOLOGY.md v1.2
- SKOS_TERMINOLOGY.md v1.3

---

## 一、规范文档概述

### 1.1 规范文档类型

建筑工程领域规范文档主要包括：

| 类别 | 说明 | 代表规范 |
|------|------|---------|
| **国家规范** | 国家标准、行业标准 | GB、JGJ等 |
| **地方规范** | 地方标准、图集 | DB、图集等 |
| **企业规范** | 企业技术标准、施工工艺 | 企业标准 |
| **合同规范** | 招投标文件、合同技术条款 | 合同文件 |

### 1.2 规范文档格式

| 格式 | 特点 | 解析难度 |
|------|------|---------|
| PDF | 最常见，包含文本、表格、图像 | 中等 |
| Word | 可编辑，包含文本、表格 | 简单 |
| 纸质 | 需要扫描后OCR识别 | 困难 |

---

## 二、规范文档结构化设计

### 2.1 技术栈分析

**开源库对比**:

| 库名 | 语言 | 特点 | 优势 | 劣势 | 推荐度 |
|------|------|------|------|------|--------|
| **pdfplumber** | Python | PDF解析 | 支持表格提取 | 图形解析弱 | ⭐⭐⭐⭐⭐ |
| PyMuPDF | Python | 高性能PDF解析 | 速度快 | API复杂 | ⭐⭐⭐⭐ |
| PyPDF2 | Python | PDF解析 | 轻量级 | 功能有限 | ⭐⭐⭐ |
| python-docx | Python | Word解析 | 完整支持Word | 仅支持docx | ⭐⭐⭐⭐⭐ |

**推荐方案**: **pdfplumber (PDF) + python-docx (Word)**

**理由**:
1. pdfplumber支持表格提取，适合规范文档解析
2. python-docx完整支持Word格式
3. 两个库都有良好的文档和社区支持

**技术栈**:
- PDF解析: pdfplumber
- Word解析: python-docx
- OCR识别: pytesseract
- NLP处理: spaCy（中文模型）
- 本体映射: RDFlib

### 2.2 架构设计

```
┌─────────────────────────────────────────────────┐
│              规范文档结构化器                     │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  文件验证层   │       │  格式识别层   │       │
│  │  - 检查PDF   │──────▶│  - PDF/Word │       │
│  │  - 检查Word │       │  - 版本识别  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  PDF解析层   │       │  Word解析层  │       │
│  │  - 文本提取  │       │  - 文本提取  │       │
│  │  - 表格提取  │       │  - 表格提取  │       │
│  │  - 图像提取  │       │  - 样式提取  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  OCR识别层   │◀─────│  预处理层    │       │
│  │  - 文字识别  │       │  - 文本清理  │       │
│  │  - 表格识别  │       │  - 格式统一  │       │
│  └──────────────┘       └──────────────┘       │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  文档解析层   │                               │
│  │  - 章节识别  │                               │
│  │  - 条款识别  │                               │
│  │  - 条款分类  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  规范抽取层   │                               │
│  │  - 技术要求  │                               │
│  │  - 质量标准  │                               │
│  │  - 验收标准  │                               │
│  │  - 安全要求  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  知识抽取层   │                               │
│  │  - NER识别  │                               │
│  │  - 关系抽取  │                               │
│  │  - 实体归一  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  本体映射层   │                               │
│  │  - 类型映射  │                               │
│  │  - 属性映射  │                               │
│  │  - 约束映射  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  输出层      │                               │
│  │  - Turtle   │                               │
│  │  - JSON-LD  │                               │
│  │  - 规范库   │                               │
│  └──────────────┘                               │
│                                                 │
└─────────────────────────────────────────────────┘
```

---

## 三、核心组件设计

### 3.1 规范文档验证器

```python
import os

class StandardDocumentValidator:
    """规范文档验证器"""

    def __init__(self):
        self.valid_extensions = ['.pdf', '.docx']
        self.valid_formats = ['PDF', 'Word']

    def validate(self, file_path: str) -> Dict[str, Any]:
        """验证规范文档"""
        result = {
            'valid': False,
            'format': None,
            'error': None,
            'metadata': {}
        }

        try:
            # 检查文件是否存在
            if not os.path.exists(file_path):
                result['error'] = '文件不存在'
                return result

            # 检查文件扩展名
            ext = os.path.splitext(file_path)[1].lower()
            if ext not in self.valid_extensions:
                result['error'] = f'不支持的文件格式: {ext}'
                return result

            # 识别文件格式
            if ext == '.pdf':
                result['format'] = 'PDF'
            elif ext == '.docx':
                result['format'] = 'Word'

            # 检查文件大小
            file_size = os.path.getsize(file_path)
            if file_size == 0:
                result['error'] = '文件为空'
                return result

            # 获取元数据
            result['metadata'] = self._get_metadata(file_path, result['format'])

            result['valid'] = True

        except Exception as e:
            result['error'] = str(e)

        return result

    def _get_metadata(self, file_path: str, file_format: str) -> Dict[str, Any]:
        """获取文档元数据"""
        metadata = {
            'file_name': os.path.basename(file_path),
            'file_size': os.path.getsize(file_path),
            'format': file_format
        }

        if file_format == 'PDF':
            import pikepdf
            with pikepdf.open(file_path) as pdf:
                metadata['pages'] = len(pdf.pages)
                metadata['pdf_version'] = pdf.pdf_version
        elif file_format == 'Word':
            from docx import Document
            doc = Document(file_path)
            metadata['paragraphs'] = len(doc.paragraphs)
            metadata['tables'] = len(doc.tables)

        return metadata
```

### 3.2 PDF规范解析器

```python
import pdfplumber

class PDFStandardParser:
    """PDF规范解析器"""

    def __init__(self):
        pass

    def parse(self, pdf_path: str) -> Dict[str, Any]:
        """解析PDF规范文档"""
        result = {
            'metadata': {},
            'chapters': [],
            'tables': [],
            'images': []
        }

        with pdfplumber.open(pdf_path) as pdf:
            # 提取元数据
            result['metadata'] = self._extract_metadata(pdf)

            # 提取章节
            result['chapters'] = self._extract_chapters(pdf)

            # 提取表格
            result['tables'] = self._extract_tables(pdf)

            # 提取图像
            result['images'] = self._extract_images(pdf)

        return result

    def _extract_metadata(self, pdf) -> Dict[str, Any]:
        """提取元数据"""
        metadata = {
            'pages': len(pdf.pages),
            'pdf_version': pdf.pdf_version
        }

        # 提取文档信息
        if pdf.doc.info:
            metadata.update(pdf.doc.info[0])

        return metadata

    def _extract_chapters(self, pdf) -> List[Dict[str, Any]]:
        """提取章节"""
        chapters = []

        chapter_patterns = [
            r'^第[一二三四五六七八九十]+章',  # 第X章
            r'^\d+\.\s+',  # 1. 章节标题
            r'^[A-Z]+\.\s+',  # A. 章节标题
            r'^附录[ABCD]',  # 附录
        ]

        current_chapter = None

        for page_num, page in enumerate(pdf.pages, start=1):
            text = page.extract_text()

            if not text:
                continue

            lines = text.split('\n')

            for line in lines:
                line = line.strip()

                if not line:
                    continue

                # 检查是否为章节标题
                for pattern in chapter_patterns:
                    if re.match(pattern, line):
                        # 保存上一章节
                        if current_chapter:
                            chapters.append(current_chapter)

                        # 创建新章节
                        current_chapter = {
                            'page': page_num,
                            'title': line,
                            'content': []
                        }
                        break

                # 添加内容到当前章节
                if current_chapter:
                    current_chapter['content'].append(line)

        # 保存最后章节
        if current_chapter:
            chapters.append(current_chapter)

        return chapters

    def _extract_tables(self, pdf) -> List[Dict[str, Any]]:
        """提取表格"""
        tables = []

        for page_num, page in enumerate(pdf.pages, start=1):
            for table in page.extract_tables():
                table_data = {
                    'page': page_num,
                    'headers': table[0] if table else [],
                    'rows': table[1:] if len(table) > 1 else []
                }
                tables.append(table_data)

        return tables

    def _extract_images(self, pdf) -> List[Dict[str, Any]]:
        """提取图像"""
        images = []

        for page_num, page in enumerate(pdf.pages, start=1):
            if page.images:
                for img in page.images:
                    image_data = {
                        'page': page_num,
                        'width': img.get('width', 0),
                        'height': img.get('height', 0),
                        'format': img.get('stream', {}).get('Name', 'unknown')
                    }
                    images.append(image_data)

        return images
```

### 3.3 Word规范解析器

```python
from docx import Document

class WordStandardParser:
    """Word规范解析器"""

    def __init__(self):
        pass

    def parse(self, docx_path: str) -> Dict[str, Any]:
        """解析Word规范文档"""
        doc = Document(docx_path)

        result = {
            'metadata': {},
            'chapters': [],
            'tables': []
        }

        # 提取元数据
        result['metadata'] = self._extract_metadata(doc)

        # 提取章节
        result['chapters'] = self._extract_chapters(doc)

        # 提取表格
        result['tables'] = self._extract_tables(doc)

        return result

    def _extract_metadata(self, doc: Document) -> Dict[str, Any]:
        """提取元数据"""
        metadata = {
            'paragraphs': len(doc.paragraphs),
            'tables': len(doc.tables)
        }

        # 提取文档属性
        core_props = doc.core_properties
        metadata['author'] = core_props.author
        metadata['created'] = core_props.created
        metadata['modified'] = core_props.modified
        metadata['title'] = core_props.title

        return metadata

    def _extract_chapters(self, doc: Document) -> List[Dict[str, Any]]:
        """提取章节"""
        chapters = []

        chapter_patterns = [
            r'^第[一二三四五六七八九十]+章',
            r'^\d+\.\s+',
            r'^[A-Z]+\.\s+',
            r'^附录[ABCD]'
        ]

        current_chapter = None

        for para in doc.paragraphs:
            text = para.text.strip()

            if not text:
                continue

            # 检查是否为章节标题
            is_chapter = False
            for pattern in chapter_patterns:
                if re.match(pattern, text):
                    is_chapter = True
                    break

            if is_chapter:
                # 保存上一章节
                if current_chapter:
                    chapters.append(current_chapter)

                # 创建新章节
                current_chapter = {
                    'title': text,
                    'level': self._get_heading_level(para),
                    'content': []
                }
            elif current_chapter:
                # 添加内容到当前章节
                current_chapter['content'].append(text)

        # 保存最后章节
        if current_chapter:
            chapters.append(current_chapter)

        return chapters

    def _get_heading_level(self, para) -> int:
        """获取标题级别"""
        style = para.style.name
        if 'Heading 1' in style:
            return 1
        elif 'Heading 2' in style:
            return 2
        elif 'Heading 3' in style:
            return 3
        else:
            return 0

    def _extract_tables(self, doc: Document) -> List[Dict[str, Any]]:
        """提取表格"""
        tables = []

        for table in doc.tables:
            table_data = {
                'headers': [cell.text.strip() for cell in table.rows[0].cells],
                'rows': [[cell.text.strip() for cell in row.cells]
                         for row in table.rows[1:]]
            }
            tables.append(table_data)

        return tables
```

### 3.4 条款分类器

```python
import re

class ClauseClassifier:
    """条款分类器"""

    def __init__(self):
        self.clause_patterns = {
            '技术要求': [
                r'技术要求',
                r'技术指标',
                r'技术参数',
                r'设计要求'
            ],
            '质量标准': [
                r'质量标准',
                r'质量指标',
                r'质量等级',
                r'验收标准'
            ],
            '验收标准': [
                r'验收标准',
                r'验收要求',
                r'验收条件',
                r'验收方法'
            ],
            '安全要求': [
                r'安全要求',
                r'安全措施',
                r'安全防护',
                r'安全规定'
            ],
            '施工工艺': [
                r'施工工艺',
                r'施工方法',
                r'施工流程',
                r'施工步骤'
            ],
            '材料要求': [
                r'材料要求',
                r'材料规格',
                r'材料性能',
                r'材料检测'
            ]
        }

    def classify(self, clause_text: str) -> str:
        """分类条款"""
        for category, patterns in self.clause_patterns.items():
            for pattern in patterns:
                if re.search(pattern, clause_text):
                    return category

        return '其他'
```

### 3.5 规范抽取器

```python
class StandardExtractor:
    """规范抽取器"""

    def __init__(self, classifier: ClauseClassifier):
        self.classifier = classifier

    def extract_requirements(self, chapters: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """抽取技术要求"""
        requirements = []

        for chapter in chapters:
            for line in chapter.get('content', []):
                # 提取要求
                req = self._extract_requirement(line)
                if req:
                    req['chapter'] = chapter['title']
                    requirements.append(req)

        return requirements

    def _extract_requirement(self, text: str) -> Optional[Dict[str, Any]]:
        """抽取要求"""
        # 使用规则匹配抽取要求
        patterns = [
            r'应\s*(.+)',
            r'必须\s*(.+)',
            r'不得\s*(.+)',
            r'不宜\s*(.+)',
            r'要求\s*(.+)',
            r'指标\s*(.+)'
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return {
                    'type': 'requirement',
                    'text': match.group(0),
                    'content': match.group(1),
                    'category': self.classifier.classify(text)
                }

        return None

    def extract_standards(self, tables: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """抽取质量标准"""
        standards = []

        for table in tables:
            # 分析表格提取标准
            if self._is_standard_table(table):
                standard = self._extract_standard_from_table(table)
                if standard:
                    standards.append(standard)

        return standards

    def _is_standard_table(self, table: Dict[str, Any]) -> bool:
        """判断是否为标准表格"""
        headers = table.get('headers', [])

        # 检查是否包含标准相关的列
        standard_keywords = ['项目', '指标', '标准', '允许偏差', '检验方法']
        return any(keyword in str(headers) for keyword in standard_keywords)

    def _extract_standard_from_table(self, table: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """从表格提取标准"""
        headers = table.get('headers', [])
        rows = table.get('rows', [])

        if not headers or not rows:
            return None

        # 构建标准对象
        standard = {
            'type': 'standard',
            'headers': headers,
            'items': rows
        }

        return standard
```

### 3.6 本体映射器

```python
from rdflib import Graph, URIRef, Literal, Namespace, RDF

class StandardOntologyMapper:
    """规范本体映射器"""

    def __init__(self):
        self.graph = Graph()

        # 定义命名空间
        self.ns_con = Namespace('http://construction.org/ontology#')
        self.ns_std = Namespace('http://construction.org/standard#')
        self.graph.bind('con', self.ns_con)
        self.graph.bind('std', self.ns_std)

        # 定义规范类型映射
        self.type_mapping = {
            '技术要求': 'con:TechnicalRequirement',
            '质量标准': 'con:QualityStandard',
            '验收标准': 'con:AcceptanceStandard',
            '安全要求': 'con:SafetyRequirement',
            '施工工艺': 'con:ConstructionProcess',
            '材料要求': 'con:MaterialRequirement'
        }

    def map_requirement(self, requirement: Dict[str, Any]) -> str:
        """映射要求到本体"""
        # 生成URI
        req_uri = f'std:requirement_{uuid.uuid4()}'

        # 添加类型
        category = requirement['category']
        ontology_type = self.type_mapping.get(category, 'con:Requirement')
        self.graph.add((URIRef(req_uri), RDF.type, URIRef(ontology_type)))

        # 添加文本
        self.graph.add((
            URIRef(req_uri),
            self.ns_con.text,
            Literal(requirement['text'])
        ))

        # 添加内容
        self.graph.add((
            URIRef(req_uri),
            self.ns_con.content,
            Literal(requirement['content'])
        ))

        # 添加章节
        if 'chapter' in requirement:
            self.graph.add((
                URIRef(req_uri),
                self.ns_con.chapter,
                Literal(requirement['chapter'])
            ))

        return req_uri

    def map_standard(self, standard: Dict[str, Any]) -> str:
        """映射标准到本体"""
        # 生成URI
        std_uri = f'std:standard_{uuid.uuid4()}'

        # 添加类型
        self.graph.add((URIRef(std_uri), RDF.type, URIRef('con:QualityStandard')))

        # 添加表头
        for header in standard['headers']:
            self.graph.add((
                URIRef(std_uri),
                self.ns_con.header,
                Literal(header)
            ))

        # 添加标准项
        for item in standard['items']:
            item_uri = f'std:standard_item_{uuid.uuid4()}'
            self.graph.add((URIRef(std_uri), self.ns_con.hasItem, URIRef(item_uri)))

            for i, value in enumerate(item):
                self.graph.add((
                    URIRef(item_uri),
                    URIRef(f'con:column{i}'),
                    Literal(value)
                ))

        return std_uri

    def save_turtle(self, output_path: str):
        """保存为Turtle格式"""
        self.graph.serialize(destination=output_path, format='turtle')

    def save_jsonld(self, output_path: str):
        """保存为JSON-LD格式"""
        self.graph.serialize(destination=output_path, format='json-ld')
```

---

## 四、规范文档结构化流程

### 4.1 完整流程

```
1. 文件上传
   ↓
2. 文件验证
   ↓
3. 格式识别（PDF/Word）
   ↓
4. 文档解析（文本、表格、图像）
   ↓
5. OCR识别（扫描PDF）
   ↓
6. 文档预处理（文本清理、格式统一）
   ↓
7. 章节识别
   ↓
8. 条款识别
   ↓
9. 条款分类
   ↓
10. 规范抽取（技术要求、质量标准、验收标准等）
   ↓
11. 知识抽取（NER、关系抽取）
   ↓
12. 本体映射
   ↓
13. 输出（Turtle/JSON-LD）
```

---

## 五、性能指标设计

| 指标 | 目标值 |
|------|--------|
| PDF解析速度 | 100页PDF < 30秒 |
| Word解析速度 | 100页Word < 10秒 |
| 章节识别准确率 | > 90% |
| 条款分类准确率 | > 85% |
| 规范抽取准确率 | > 80% |
| 支持格式 | PDF, DOCX |

---

## 六、下一步计划

### 短期计划（2026-03-15）

1. **原型开发**
   - [ ] 规范文档结构化原型（2h）
   - [ ] 章节识别原型（1h）
   - [ ] 条款分类原型（1h）

2. **集成测试**
   - [ ] 规范文档结构化集成测试（1h）

### 中期计划（2026-03-16 ~ 2026-03-20）

1. **性能优化**
   - [ ] 批量处理优化
   - [ ] 并发处理设计
   - [ ] 缓存机制设计

2. **准确性提升**
   - [ ] 章节识别准确率测试
   - [ ] 条款分类准确率测试
   - [ ] 规范抽取准确率测试

---

## 七、总结

### 完成情况
- ✅ 设计文档规范文档结构化方案
- ✅ 完成7层架构设计
- ✅ 完成6个核心组件设计
- ✅ 代码框架：约250行

### 主要成果
1. 完成了规范文档结构化的详细设计
2. 设计了PDF和Word两种格式的解析方案
3. 设计了章节识别、条款分类、规范抽取等核心功能
4. 设计了本体映射方案

---

**版本历史**:
- v1.0 (2026-03-14): 初始规范文档结构化方案

**下一步**:
- 开发规范文档结构化原型
- 集成测试

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 22:00
