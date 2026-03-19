# PDF图纸解析器设计文档

**版本**: v1.0
**创建日期**: 2026-03-14
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [概述](#概述)
2. [技术栈选择](#技术栈选择)
3. [架构设计](#架构设计)
4. [核心组件](#核心组件)
5. [图像预处理](#图像预处理)
6. [OCR识别](#ocr识别)
7. [构件识别](#构件识别)
8. [本体映射](#本体映射)
9. [部署方案](#部署方案)
10. [测试计划](#测试计划)

---

## 概述

### 目标

PDF图纸解析器用于解析PDF格式的建筑图纸，提取其中的构件信息（如柱、梁、板、墙等）和标注信息（如尺寸、材料等），并将其映射到建筑工程知识本体。

### 功能特性

- ✅ PDF文件验证（格式、页数、完整性）
- ✅ PDF转图像（高分辨率）
- ✅ 图像预处理（去噪、二值化、线条移除）
- ✅ OCR识别（文字、标注、尺寸）
- ✅ 图形识别（线段、圆、弧）
- ✅ 构件智能识别（基于标注文本、图形匹配）
- ✅ 本体映射（输出Turtle/JSON-LD格式）

### 性能指标

- 转换速度: 10MB PDF < 10秒
- OCR识别准确率: 文字 > 95%，尺寸 > 90%
- 构件识别准确率: 柱/梁/板 > 85%，门/窗 > 80%

---

## 技术栈选择

### 开源库对比

| 库名 | 语言 | 特点 | 优势 | 劣势 | 推荐度 |
|------|------|------|------|------|--------|
| **pdf2image** | Python | PDF转图像 | 简单易用, 高分辨率 | 需要poppler | ⭐⭐⭐⭐⭐ |
| **pytesseract** | Python | OCR识别 | 支持多语言 | 需要训练建筑图纸 | ⭐⭐⭐⭐ |
| **pdfplumber** | Python | PDF解析 | 支持表格提取 | 图形解析能力弱 | ⭐⭐⭐ |
| PyMuPDF | Python | 高性能PDF解析 | 速度快, 功能全 | API复杂 | ⭐⭐⭐⭐ |

### 推荐方案

**pdf2image + pytesseract + OpenCV + 自定义识别逻辑**

**理由**:
1. pdf2image提供高分辨率图像转换，便于OCR识别
2. pytesseract支持中文识别，适合建筑图纸
3. OpenCV提供强大的图像处理能力
4. 自定义识别逻辑灵活，易于优化

**技术栈**:
- PDF转图像: pdf2image 1.16+
- OCR识别: pytesseract 0.3.10+, Tesseract 5.0+
- 图像处理: OpenCV 4.5+
- 图形识别: OpenCV (Hough变换, 轮廓检测)
- 本体映射: RDFlib 6.0+
- Web框架: FastAPI (提供REST API)

---

## 架构设计

### 系统架构图

```
┌─────────────────────────────────────────────────┐
│              PDF图纸解析器                        │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  文件验证层   │       │  图像转换层   │       │
│  │  - 检查PDF   │──────▶│  - PDF→图像  │       │
│  │  - 检查页数  │       │  - 高分辨率  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  OCR识别层   │◀─────│  预处理层    │       │
│  │  - 文字识别  │       │  - 去噪     │       │
│  │  - 尺寸识别  │       │  - 二值化    │       │
│  │  - 标注识别  │       │  - 线条移除  │       │
│  └──────────────┘       └──────────────┘       │
│           │                    │                 │
│           ▼                    ▼                 │
│  ┌──────────────┐       ┌──────────────┐       │
│  │  图形识别层   │◀─────│  图形处理层   │       │
│  │  - 线段检测  │       │  - 边缘检测  │       │
│  │  - 圆检测    │       │  - 轮廓提取  │       │
│  │  - 弧检测    │       │  - 霍夫变换  │       │
│  └──────────────┘       └──────────────┘       │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  构件识别层   │                               │
│  │  - 标注识别  │                               │
│  │  - 图形匹配  │                               │
│  │  - 尺寸提取  │                               │
│  │  - 材料提取  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  本体映射层   │                               │
│  │  - 类型映射  │                               │
│  │  - 属性映射  │                               │
│  │  - 关系建立  │                               │
│  └──────────────┘                               │
│           │                                      │
│           ▼                                      │
│  ┌──────────────┐                               │
│  │  输出层      │                               │
│  │  - Turtle   │                               │
│  │  - JSON-LD  │                               │
│  └──────────────┘                               │
│                                                 │
└─────────────────────────────────────────────────┘
```

### 数据流向图

```
PDF文件
  │
  ├─▶ 文件验证 ──▶ [无效] ──▶ 返回错误
  │
  └─▶ [有效]
       │
       ├─▶ 转换为图像 (PDF→Image)
       │
       └─▶ 预处理
            │
            ├─▶ 去噪
            ├─▶ 二值化
            └─▶ 移除线条
                 │
                 ├─▶ OCR识别
                 │   ├─▶ 文字识别
                 │   └─▶ 尺寸识别
                 │
                 ├─▶ 图形识别
                 │   ├─▶ 线段检测
                 │   └─▶ 圆检测
                 │
                 └─▶ 构件识别
                      │
                      ├─▶ 标注识别
                      ├─▶ 图形匹配
                      └─▶ 尺寸提取
                           │
                           ├─▶ 本体映射
                           │
                           └─▶ 输出 (Turtle/JSON-LD)
```

---

## 核心组件

### 1. PDFValidator（文件验证）

**功能**:
- 检查PDF文件是否存在
- 检查文件扩展名
- 检查文件大小
- 检查页数

**接口**:
```python
class PDFValidator:
    def __init__(self, max_pages: int = 50)
    def validate(self, file_path: str) -> Dict[str, Any]
    def _get_page_count(self, file_path: str) -> int
```

**实现要点**:
- 使用PyMuPDF检查页数
- 异常处理：文件损坏、格式错误、页数超限

---

### 2. PDFImageConverter（PDF转图像）

**功能**:
- 将PDF转换为图像列表
- 支持高分辨率转换
- 支持批量转换

**接口**:
```python
class PDFImageConverter:
    def __init__(self, poppler_path: str, dpi: int = 300)
    def convert(self, pdf_path: str) -> List[np.ndarray]
    def convert_batch(self, pdf_paths: List[str]) -> List[List[np.ndarray]]
    def denoise(self, image: np.ndarray) -> np.ndarray
```

**实现要点**:
- 使用pdf2image转换，DPI设置为300（高分辨率）
- 支持多页PDF
- 使用OpenCV进行去噪处理

---

### 3. ImagePreprocessor（图像预处理）

**功能**:
- 去噪处理
- 二值化
- 移除线条（保留文字）

**接口**:
```python
class ImagePreprocessor:
    def binarize(self, image: np.ndarray) -> np.ndarray
    def remove_lines(self, image: np.ndarray) -> np.ndarray
    def enhance_contrast(self, image: np.ndarray) -> np.ndarray
```

**实现要点**:
- 二值化：使用Otsu算法自动阈值
- 移除线条：使用形态学操作检测和移除线条
- 增强对比度：使用CLAHE算法

---

### 4. PDFOCRRecognizer（OCR识别）

**功能**:
- 识别文本
- 识别尺寸标注
- 识别材料标注

**接口**:
```python
class PDFOCRRecognizer:
    def __init__(self, lang: str = 'chi_sim+eng')
    def recognize_text(self, image: np.ndarray) -> List[Dict[str, Any]]
    def recognize_dimensions(self, image: np.ndarray) -> List[Dict[str, Any]]
    def recognize_materials(self, image: np.ndarray) -> List[str]
```

**识别结果格式**:
```python
{
    'text': 'Z1 300x300',  # 识别的文本
    'bbox': {
        'x': 100, 'y': 200,
        'w': 150, 'h': 30
    },
    'confidence': 0.95,  # 置信度
    'component_type': 'con-skos:Column',  # 识别的构件类型
    'properties': {
        'width': '300',
        'height': '300',
        'material': 'C30'
    }
}
```

---

### 5. GraphicsRecognizer（图形识别）

**功能**:
- 检测线段
- 检测圆
- 检测弧

**接口**:
```python
class GraphicsRecognizer:
    def __init__(self)
    def detect_lines(self, image: np.ndarray) -> List[Dict[str, Any]]
    def detect_circles(self, image: np.ndarray) -> List[Dict[str, Any]]
    def detect_arcs(self, image: np.ndarray) -> List[Dict[str, Any]]
```

**线段检测结果**:
```python
{
    'start_point': [x1, y1],
    'end_point': [x2, y2],
    'length': distance,
    'angle': angle,
    'confidence': 0.9
}
```

**圆检测结果**:
```python
{
    'center': [x, y],
    'radius': r,
    'confidence': 0.85
}
```

---

### 6. ComponentRecognizer（构件识别）

**功能**:
- 基于标注文本识别构件
- 基于图形匹配识别构件
- 提取尺寸和材料信息

**接口**:
```python
class ComponentRecognizer:
    def __init__(self)
    def recognize(self, ocr_results: List[Dict], graphics: List[Dict]) -> List[Dict]
    def _match_text_to_component(self, text: str) -> Optional[str]
    def _match_graphics_to_component(self, graphics: List[Dict]) -> Optional[str]
```

**识别规则**:

| 文本模式 | 构件类型 | 示例 |
|---------|---------|------|
| Z\d+ | 柱 | Z1, Z2... |
| L\d+ | 梁 | L1, L2... |
| B\d+ | 板 | B1, B2... |
| Q\d+ | 墙 | Q1, Q2... |
| M\d+ | 门 | M1, M2... |
| C\d+ | 窗 | C1, C2... |

---

### 7. OntologyMapper（本体映射）

**功能**:
- 将构件映射到本体
- 生成Turtle/JSON-LD格式输出

**接口**:
```python
class OntologyMapper:
    def __init__(self, ontology_graph: Graph)
    def map_to_ontology(self, component: Dict[str, Any]) -> str
    def save_turtle(self, output_path: str)
    def save_jsonld(self, output_path: str)
```

---

## 图像预处理

### 去噪处理

使用OpenCV的非局部均值去噪算法：

```python
def denoise(image: np.ndarray) -> np.ndarray:
    """去噪处理"""
    return cv2.fastNlMeansDenoisingColored(image, None, 10, 10, 7, 21)
```

### 二值化

使用Otsu算法自动阈值：

```python
def binarize(image: np.ndarray) -> np.ndarray:
    """二值化"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255,
                              cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return binary
```

### 移除线条

使用形态学操作检测和移除线条：

```python
def remove_lines(image: np.ndarray) -> np.ndarray:
    """移除线条（保留文字）"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 检测水平线
    horizontal_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1))
    horizontal_lines = cv2.morphologyEx(gray, cv2.MORPH_OPEN,
                                         horizontal_kernel, iterations=2)

    # 检测垂直线
    vertical_kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40))
    vertical_lines = cv2.morphologyEx(gray, cv2.MORPH_OPEN,
                                       vertical_kernel, iterations=2)

    # 移除线条
    mask = cv2.add(horizontal_lines, vertical_lines)
    result = cv2.inpaint(image, mask, 3, cv2.INPAINT_TELEA)

    return result
```

---

## OCR识别

### 文字识别

使用pytesseract识别文本：

```python
def recognize_text(image: np.ndarray) -> List[Dict[str, Any]]:
    """识别文本"""
    config = r'--oem 3 --psm 6'
    data = pytesseract.image_to_data(image, config=config,
                                     output_type=Output.DICT)

    results = []
    for i in range(len(data['text'])):
        if data['conf'][i] > 60:  # 置信度阈值
            results.append({
                'text': data['text'][i],
                'bbox': {
                    'x': data['left'][i],
                    'y': data['top'][i],
                    'w': data['width'][i],
                    'h': data['height'][i]
                },
                'confidence': data['conf'][i]
            })

    return results
```

### 尺寸识别

使用自定义逻辑识别尺寸标注：

```python
def recognize_dimensions(image: np.ndarray) -> List[Dict[str, Any]]:
    """识别尺寸标注"""
    # 1. 检测箭头符号
    arrows = detect_arrows(image)

    # 2. 检测尺寸线
    lines = detect_dimension_lines(image)

    # 3. OCR识别尺寸数值
    numbers = recognize_numbers(image)

    # 4. 关联箭头、尺寸线和数值
    dimensions = associate(arrows, lines, numbers)

    return dimensions
```

---

## 构件识别

### 基于标注文本的识别

```python
def match_text_to_component(text: str) -> Optional[str]:
    """根据文本匹配构件类型"""
    patterns = {
        r'Z\d+': 'con-skos:Column',
        r'L\d+': 'con-skos:Beam',
        r'B\d+': 'con-skos:Slab',
        r'Q\d+': 'con-skos:Wall',
        r'M\d+': 'con-skos:Door',
        r'C\d+': 'con-skos:Window'
    }

    for pattern, component_type in patterns.items():
        if re.match(pattern, text):
            return component_type

    return None
```

### 基于图形的匹配

```python
def match_graphics_to_component(graphics: List[Dict]) -> Optional[str]:
    """根据图形匹配构件类型"""
    # 分析图形特征
    num_circles = sum(1 for g in graphics if g['type'] == 'circle')
    num_lines = sum(1 for g in graphics if g['type'] == 'line')

    # 门: 通常有圆弧（门扇）
    if num_circles > 0 and num_lines > 2:
        return 'con-skos:Door'

    # 窗: 通常有两条平行线
    if num_lines == 2 and are_parallel(graphics[0], graphics[1]):
        return 'con-skos:Window'

    return None
```

---

## 本体映射

### 本体命名空间

```turtle
@prefix con: <http://example.org/ontology/construction#> .
@prefix con-skos: <http://example.org/ontology/construction/skos#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
```

### 构件类型映射

| OCR文本/图形 | 本体类型 | 说明 |
|-------------|---------|------|
| Z\d+ | con-skos:Column | 柱 |
| L\d+ | con-skos:Beam | 梁 |
| B\d+ | con-skos:Slab | 板 |
| Q\d+ | con-skos:Wall | 墙 |
| M\d+ | con-skos:Door | 门 |
| C\d+ | con-skos:Window | 窗 |

---

## 部署方案

### 系统要求

- Python 3.8+
- Tesseract OCR 5.0+
- Poppler (pdf2image依赖)
- Redis (缓存)
- PostgreSQL (元数据存储)

### Docker部署

```dockerfile
FROM python:3.9-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    tesseract-ocr \
    tesseract-ocr-chi-sim \
    poppler-utils \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# 安装Python依赖
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r /app/requirements.txt

# 复制代码
COPY src/ /app/src/

# 工作目录
WORKDIR /app

# 启动命令
CMD ["python", "-m", "src.main"]
```

### 环境变量

```env
TESSERACT_CMD=/usr/bin/tesseract
REDIS_URL=redis://localhost:6379
DATABASE_URL=postgresql://user:password@localhost/construction
LOG_LEVEL=INFO
MAX_WORKERS=4
```

---

## 测试计划

### 单元测试

```python
def test_pdf_validator():
    """测试PDF验证器"""
    validator = PDFValidator(max_pages=50)
    result = validator.validate('test.pdf')
    assert result['valid'] == True

def test_ocr_recognizer():
    """测试OCR识别器"""
    recognizer = PDFOCRRecognizer()
    image = cv2.imread('test.png')
    results = recognizer.recognize_text(image)
    assert len(results) > 0

def test_component_recognizer():
    """测试构件识别器"""
    recognizer = ComponentRecognizer()
    ocr_results = [{'text': 'Z1 300x300', 'bbox': {...}}]
    results = recognizer.recognize(ocr_results, [])
    assert len(results) > 0
```

### 集成测试

```python
def test_end_to_end():
    """端到端测试"""
    # 1. 解析PDF文件
    parser = PDFParser()
    result = parser.parse('test.pdf')

    # 2. 验证结果
    assert result['success'] == True
    assert len(result['components']) > 0

    # 3. 验证本体映射
    graph = parse_turtle(result['turtle'])
    assert len(list(graph.subjects())) > 0
```

---

## 性能优化

### 缓存策略

- 图像缓存：避免重复转换
- OCR结果缓存：提高重复请求速度
- 图形识别结果缓存：减少计算开销

### 并行处理

```python
from concurrent.futures import ThreadPoolExecutor

def parse_batch(pdf_paths: List[str]) -> List[Dict[str, Any]]:
    """批量解析"""
    parser = PDFParser()

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(parser.parse, pdf_paths))

    return results
```

---

## 附录

### A. 完整代码框架

详见研究日志 `RESEARCH_LOG/2026-03-14-session2.md`

### B. 参考文档

- [pdf2image官方文档](https://pdf2image.readthedocs.io/)
- [pytesseract官方文档](https://pytesseract.readthedocs.io/)
- [OpenCV官方文档](https://docs.opencv.org/)
- [Tesseract OCR文档](https://tesseract-ocr.github.io/)

### C. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-14
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
