# 🔧 MCP工具设计文档

**版本**: v1.0
**最后更新**: 2026-03-12

---

## 一、MCP架构概述

### 1.1 MCP协议

本项目基于 Model Context Protocol (MCP) 标准实现工具链，实现AI Agent与建筑行业工具的标准化交互。

### 1.2 MCP工具列表

| MCP ID | 名称 | 功能 | 状态 |
|--------|------|------|------|
| MCP-001 | CAD识图MCP | 解析DWG/PDF图纸，提取构件信息 | ⏳ 待开发 |
| MCP-002 | 智能审图MCP | 自动审查合规性，检测冲突 | ⏳ 待开发 |
| MCP-003 | 现场记录MCP | 语音/图像/视频记录与识别 | ⏳ 待开发 |
| MCP-004 | 规范查询MCP | 自然语言查询建筑规范 | ⏳ 待开发 |
| MCP-005 | BIM分析MCP | BIM模型分析与查询 | ⏳ 待开发 |
| MCP-006 | 模型对比MCP | 图纸与BIM模型对比 | ⏳ 待开发 |
| MCP-007 | 数据导出MCP | 多格式数据导出 | ⏳ 待开发 |

---

## 二、MCP通用设计规范

### 2.1 接口规范

所有MCP工具遵循统一的接口规范：

```python
class BaseMCP:
    """
    MCP工具基类
    """
    @property
    def name(self) -> str:
        """MCP工具名称"""
        pass

    @property
    def description(self) -> str:
        """MCP工具描述"""
        pass

    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        执行工具

        Args:
            **kwargs: 输入参数

        Returns:
            Dict: 执行结果
                - success: bool 是否成功
                - data: Any 返回数据
                - error: Optional[str] 错误信息
        """
        pass

    @property
    def input_schema(self) -> Dict:
        """输入参数schema (JSON Schema)"""
        pass

    @property
    def output_schema(self) -> Dict:
        """输出数据schema (JSON Schema)"""
        pass
```

### 2.2 错误处理规范

```python
class MCPError(Exception):
    """MCP工具错误基类"""
    pass

class InputValidationError(MCPError):
    """输入参数验证错误"""
    pass

class FileFormatError(MCPError):
    """文件格式错误"""
    pass

class ProcessingError(MCPError):
    """处理错误"""
    pass

class ConfigurationError(MCPError):
    """配置错误"""
    pass
```

---

## 三、MCP详细设计

### 3.1 CAD识图MCP (MCP-001)

#### 功能描述
解析建筑图纸（DWG/DXF/PDF格式），提取构件信息、尺寸标注、材料信息等。

#### 接口设计

```python
class CADRecognitionMCP(BaseMCP):
    name = "cad_recognition"
    description = "解析建筑图纸，提取构件信息和标注"

    input_schema = {
        "type": "object",
        "properties": {
            "file_path": {
                "type": "string",
                "description": "图纸文件路径"
            },
            "file_format": {
                "type": "string",
                "enum": ["dwg", "dxf", "pdf"],
                "description": "文件格式"
            },
            "extract_dimensions": {
                "type": "boolean",
                "description": "是否提取尺寸标注",
                "default": True
            },
            "extract_annotations": {
                "type": "boolean",
                "description": "是否提取文字标注",
                "default": True
            }
        },
        "required": ["file_path", "file_format"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "components": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "type": {"type": "string"},
                                "id": {"type": "string"},
                                "position": {
                                    "type": "object",
                                    "properties": {
                                        "x": {"type": "number"},
                                        "y": {"type": "number"},
                                        "z": {"type": "number"}
                                    }
                                },
                                "dimensions": {
                                    "type": "object",
                                    "properties": {
                                        "length": {"type": "number"},
                                        "width": {"type": "number"},
                                        "height": {"type": "number"}
                                    }
                                },
                                "material": {"type": "string"},
                                "annotation": {"type": "string"}
                            }
                        }
                    },
                    "annotations": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "text": {"type": "string"},
                                "position": {"type": "object"}
                            }
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }

    async def execute(self, file_path: str, file_format: str,
                     extract_dimensions: bool = True,
                     extract_annotations: bool = True) -> Dict:
        """执行图纸解析"""
        try:
            # 1. 文件格式验证
            if not self._validate_file(file_path, file_format):
                raise FileFormatError(f"Invalid file format: {file_format}")

            # 2. 解析文件
            if file_format == "dwg":
                components, annotations = await self._parse_dwg(file_path)
            elif file_format == "dxf":
                components, annotations = await self._parse_dxf(file_path)
            elif file_format == "pdf":
                components, annotations = await self._parse_pdf(file_path)
            else:
                raise FileFormatError(f"Unsupported format: {file_format}")

            return {
                "success": True,
                "data": {
                    "components": components,
                    "annotations": annotations
                }
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
```

#### 技术实现要点

| 模块 | 技术方案 | 工作量 |
|------|---------|--------|
| DWG解析 | ODA Teigha SDK | 80h |
| DXF解析 | ezdxf库 | 40h |
| PDF解析 | PyMuPDF + OpenCV | 60h |
| 构件检测 | YOLOv8目标检测 | 80h |
| OCR识别 | TrOCR/PaddleOCR | 80h |
| 数据结构化 | 自定义schema | 60h |

---

### 3.2 智能审图MCP (MCP-002)

#### 功能描述
基于规范和规则，自动审查图纸和BIM模型的合规性，检测跨专业冲突。

#### 接口设计

```python
class IntelligentReviewMCP(BaseMCP):
    name = "intelligent_review"
    description = "智能审图，检测合规性和冲突"

    input_schema = {
        "type": "object",
        "properties": {
            "drawing_id": {
                "type": "string",
                "description": "图纸ID"
            },
            "bim_model_id": {
                "type": "string",
                "description": "BIM模型ID"
            },
            "review_type": {
                "type": "string",
                "enum": ["consistency", "compliance", "conflict", "all"],
                "description": "审查类型",
                "default": "all"
            },
            "standard_ids": {
                "type": "array",
                "items": {"type": "string"},
                "description": "适用的规范ID列表"
            }
        },
        "required": ["drawing_id"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "review_id": {"type": "string"},
                    "review_time": {"type": "string"},
                    "issues": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "type": {
                                    "type": "string",
                                    "enum": ["design_conflict", "code_violation", "construction_defect"]
                                },
                                "severity": {
                                    "type": "string",
                                    "enum": ["high", "medium", "low"]
                                },
                                "element_id": {"type": "string"},
                                "description": {"type": "string"},
                                "code_reference": {"type": "string"},
                                "suggestion": {"type": "string"},
                                "location": {
                                    "type": "object"
                                }
                            }
                        }
                    },
                    "summary": {
                        "type": "object",
                        "properties": {
                            "total_issues": {"type": "integer"},
                            "high_severity": {"type": "integer"},
                            "medium_severity": {"type": "integer"},
                            "low_severity": {"type": "integer"}
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }
```

#### 审查规则示例

```python
# 规则: 梁高检查 (GB50010-2010)
RULE_BEAM_HEIGHT_MIN = {
    "rule_id": "GB50010-2010-001",
    "description": "梁高不小于跨度的1/10",
    "element_type": "Beam",
    "conditions": {
        "span": {"operator": ">", "value": 0}
    },
    "requirements": {
        "height": {"operator": ">=", "expression": "span / 10"}
    },
    "code_reference": "GB50010-2010 9.2.1",
    "severity": "high",
    "suggestion": "建议梁高调整为 {span/10:.0f}mm 或以上"
}

# 规则: 剪力墙厚度 (GB50011-2010)
RULE_SHEAR_WALL_THICKNESS = {
    "rule_id": "GB50011-2010-001",
    "description": "底部加强区剪力墙厚度不小于200mm",
    "element_type": "ShearWall",
    "conditions": {
        "location": {"operator": "==", "value": "seismic_strengthening_zone"}
    },
    "requirements": {
        "thickness": {"operator": ">=", "value": 200}
    },
    "code_reference": "GB50011-2010 6.4.1",
    "severity": "high"
}
```

#### 技术实现要点

| 模块 | 技术方案 | 工作量 |
|------|---------|--------|
| 规则引擎 | Drools / PyKE | 150h |
| 图模一致性检查 | 几何对比算法 | 100h |
| 规范合规性检查 | 本体推理 | 100h |
| 跨专业冲突检查 | 空间索引 + 碰撞检测 | 80h |
| 报告生成 | PDF/HTML模板 | 70h |

---

### 3.3 现场记录MCP (MCP-003)

#### 功能描述
支持现场施工员通过语音、照片、视频记录施工过程，自动识别问题和关联构件。

#### 接口设计

```python
class SiteRecordingMCP(BaseMCP):
    name = "site_recording"
    description = "现场施工记录与智能识别"

    input_schema = {
        "type": "object",
        "properties": {
            "media_type": {
                "type": "string",
                "enum": ["audio", "image", "video"],
                "description": "媒体类型"
            },
            "media_data": {
                "type": "string",
                "description": "媒体数据（base64或文件路径）"
            },
            "location": {
                "type": "object",
                "properties": {
                    "floor": {"type": "string"},
                    "zone": {"type": "string"},
                    "coordinates": {
                        "type": "object",
                        "properties": {
                            "x": {"type": "number"},
                            "y": {"type": "number"},
                            "z": {"type": "number"}
                        }
                    }
                }
            },
            "project_id": {
                "type": "string",
                "description": "项目ID"
            }
        },
        "required": ["media_type", "media_data"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "record_id": {"type": "string"},
                    "transcription": {"type": "string"},
                    "recognized_entities": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "type": {"type": "string"},
                                "name": {"type": "string"},
                                "confidence": {"type": "number"}
                            }
                        }
                    },
                    "related_bim_elements": {
                        "type": "array",
                        "items": {"type": "string"}
                    },
                    "detected_issues": {
                        "type": "array",
                        "items": {
                            "type": "object"
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }
```

#### 技术实现要点

| 模块 | 技术方案 | 工作量 |
|------|---------|--------|
| 语音识别 | Whisper | 80h |
| 图像识别 | YOLOv8 + 自定义模型 | 100h |
| 视频处理 | 关键帧提取 | 80h |
| 移动端SDK | Flutter | 90h |

---

## 四、MCP开发计划

### 4.1 开发阶段

| 阶段 | 时间 | 任务 | 交付物 |
|------|------|------|--------|
| 阶段1 | M1-M2 | CAD识图MCP开发 | 可用的MCP工具 |
| 阶段2 | M3-M4 | 智能审图MCP开发 | 可用的MCP工具 |
| 阶段3 | M5-M6 | 现场记录MCP开发 | 可用的MCP工具 |
| 阶段4 | M7-M9 | 其他MCP开发 | 完整MCP工具集 |

### 4.2 测试计划

| 测试类型 | 覆盖率 | 时间 |
|---------|--------|------|
| 单元测试 | >80% | 持续 |
| 集成测试 | 核心流程100% | M10 |
| 性能测试 | N/A | M11 |
| 用户验收测试 | 核心场景100% | M12 |

---

**版本历史**:
- v1.0 (2026-03-12): 初始设计文档
