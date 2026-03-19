# 🔧 MCP工具详细设计方案

**版本**: v1.0
**创建日期**: 2026-03-14
**关联文档**:
- SKOS_TERMINOLOGY.md v1.3
- TERM_MAPPING_RELATIONSHIP.md v1.1
- MCP_DESIGN.md v1.0
- ONTOLOGY.md v1.2

---

## 一、MCP工具架构概述

### 1.1 架构设计

```
┌─────────────────────────────────────────────┐
│              AI Agent                      │
│         (Claude / GPT-4)                  │
└───────────────┬─────────────────────────┘
                │
                │ MCP Protocol
                │
┌───────────────▼─────────────────────────┐
│         MCP Tool Layer                   │
├─────────────────────────────────────────┤
│  ┌───────────┐  ┌───────────┐        │
│  │ Query MCP │  │  Analysis │        │
│  │           │  │    MCP    │        │
│  └───────────┘  └───────────┘        │
│  ┌───────────┐  ┌───────────┐        │
│  │ Process  │  │ Reporting │        │
│  │   MCP     │  │   MCP     │        │
│  └───────────┘  └───────────┘        │
└───────────────┬─────────────────────────┘
                │
┌───────────────▼─────────────────────────┐
│     Construction Knowledge Base         │
│  ┌─────────────────────────────────┐  │
│  │   Ontology & Terminology        │  │
│  │   (365 terms, 145+ mappings)   │  │
│  └─────────────────────────────────┘  │
│  ┌─────────────────────────────────┐  │
│  │   Material & Component DB      │  │
│  └─────────────────────────────────┘  │
│  ┌─────────────────────────────────┐  │
│  │   Standards & Rules DB         │  │
│  └─────────────────────────────────┘  │
└─────────────────────────────────────┘
```

### 1.2 MCP工具分类

| 类别 | 工具数量 | 说明 |
|------|---------|------|
| 查询类MCP | 3 | 术语查询、规范查询、材料查询 |
| 分析类MCP | 3 | 流程分析、冲突分析、成本分析 |
| 处理类MCP | 2 | 文件处理、数据处理 |
| 报告类MCP | 2 | 生成报告、导出数据 |
| **总计** | **10** | - |

---

## 二、查询类MCP工具

### 2.1 术语查询MCP (MCP-Q001)

#### 功能描述
基于建筑工程术语体系，提供术语查询、层次查询、关联查询等功能。

#### 接口设计

```python
class TermQueryMCP(BaseMCP):
    name = "term_query"
    description = "查询建筑工程术语、层次关系、关联关系"

    input_schema = {
        "type": "object",
        "properties": {
            "query_type": {
                "type": "string",
                "enum": ["term_detail", "hierarchy", "related", "search"],
                "description": "查询类型"
            },
            "term_id": {
                "type": "string",
                "description": "术语ID (term_detail查询时需要)"
            },
            "keyword": {
                "type": "string",
                "description": "搜索关键词 (search查询时需要)"
            },
            "relation_type": {
                "type": "string",
                "enum": ["broader", "narrower", "related", "requiresComponent", 
                        "requiresMaterial", "followsStandard", "requiresEquipment"],
                "description": "关联类型 (related查询时需要)"
            },
            "max_depth": {
                "type": "integer",
                "description": "最大深度 (hierarchy查询时可用)",
                "default": 3
            },
            "limit": {
                "type": "integer",
                "description": "最大结果数",
                "default": 20
            }
        },
        "required": ["query_type"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "term_id": {"type": "string"},
                    "pref_label": {"type": "string"},
                    "alt_labels": {"type": "array"},
                    "definition": {"type": "string"},
                    "broader_terms": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "term_id": {"type": "string"},
                                "pref_label": {"type": "string"},
                                "definition": {"type": "string"}
                            }
                        }
                    },
                    "narrower_terms": {
                        "type": "array",
                        "items": {
                            "type": "object"
                        }
                    },
                    "related_terms": {
                        "type": "array",
                        "items": {
                            "type": "object"
                        }
                    },
                    "required_components": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "component_id": {"type": "string"},
                                "component_name": {"type": "string"},
                                "component_type": {"type": "string"}
                            }
                        }
                    },
                    "required_materials": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "material_id": {"type": "string"},
                                "material_name": {"type": "string"},
                                "material_type": {"type": "string"}
                            }
                        }
                    },
                    "followed_standards": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "standard_id": {"type": "string"},
                                "standard_name": {"type": "string"},
                                "standard_number": {"type": "string"}
                            }
                        }
                    },
                    "required_equipment": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "equipment_id": {"type": "string"},
                                "equipment_name": {"type": "string"},
                                "equipment_type": {"type": "string"}
                            }
                        }
                    },
                    "work_flow": {"type": "array"},
                    "construction_standard": {"type": "string"}
                }
            },
            "error": {"type": "string"}
        }
    }

    async def execute(self, query_type: str, term_id: str = None,
                     keyword: str = None, relation_type: str = None,
                     max_depth: int = 3, limit: int = 20) -> Dict:
        """执行术语查询"""
        try:
            # 根据查询类型调用不同的查询方法
            if query_type == "term_detail":
                if not term_id:
                    raise InputValidationError("term_detail查询需要term_id参数")
                result = await self._query_term_detail(term_id)
                
            elif query_type == "hierarchy":
                if not term_id:
                    raise InputValidationError("hierarchy查询需要term_id参数")
                result = await self._query_hierarchy(term_id, max_depth)
                
            elif query_type == "related":
                if not term_id or not relation_type:
                    raise InputValidationError("related查询需要term_id和relation_type参数")
                result = await self._query_related_terms(term_id, relation_type)
                
            elif query_type == "search":
                if not keyword:
                    raise InputValidationError("search查询需要keyword参数")
                result = await self._search_terms(keyword, limit)
                
            else:
                raise InputValidationError(f"不支持的查询类型: {query_type}")

            return {
                "success": True,
                "data": result
            }

        except InputValidationError as e:
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"查询失败: {str(e)}"
            }

    async def _query_term_detail(self, term_id: str) -> Dict:
        """查询术语详情"""
        # 从知识库查询术语详情
        # 包括：基本信息、层次关系、关联关系
        pass

    async def _query_hierarchy(self, term_id: str, max_depth: int) -> Dict:
        """查询术语层次结构"""
        # 查询术语的broader和narrower关系
        # 递归查询到指定深度
        pass

    async def _query_related_terms(self, term_id: str, relation_type: str) -> Dict:
        """查询关联术语"""
        # 根据关联类型查询相关术语
        # 支持的关联类型：
        # - broader: 上级术语
        # - narrower: 下级术语
        # - related: 相关术语
        # - requiresComponent: 所需构件
        # - requiresMaterial: 所需材料
        # - followsStandard: 遵循规范
        # - requiresEquipment: 所需设备
        pass

    async def _search_terms(self, keyword: str, limit: int) -> Dict:
        """搜索术语"""
        # 根据关键词搜索术语
        # 搜索范围：prefLabel, altLabel, definition
        pass
```

#### SPARQL查询示例

```sparql
# 查询术语详情
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology/>

SELECT ?term ?prefLabel ?altLabel ?definition ?workFlow ?constructionStandard
WHERE {
  ?term a con-skos:Concept ;
        con-skos:prefLabel ?prefLabel ;
        con-skos:definition ?definition .
  OPTIONAL { ?term con-skos:altLabel ?altLabel }
  OPTIONAL { ?term con:workFlow ?workFlow }
  OPTIONAL { ?term con:constructionStandard ?constructionStandard }
  FILTER (?term = con-skos:ConcretePouring)
}

# 查询术语层次结构
PREFIX con-skos: <http://construction.org/skos/>

SELECT ?broader ?prefLabel
WHERE {
  ?term a con-skos:Concept ;
        con-skos:prefLabel ?termLabel ;
        con-skos:broader ?broader .
  ?broader con-skos:prefLabel ?prefLabel .
  FILTER (?term = con-skos:ConcretePouring)
}

# 查询所需材料
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology/>

SELECT ?material ?prefLabel ?materialType
WHERE {
  ?term a con-skos:Concept ;
        con:requiresMaterial ?material .
  ?material con-skos:prefLabel ?prefLabel .
  OPTIONAL { ?material a ?materialType }
  FILTER (?term = con-skos:ConcretePouring)
}
```

### 2.2 规范查询MCP (MCP-Q002)

#### 功能描述
查询建筑工程规范、标准、规程等信息，提供全文检索、分类浏览、条款查询等功能。

#### 接口设计

```python
class StandardQueryMCP(BaseMCP):
    name = "standard_query"
    description = "查询建筑工程规范、标准、规程"

    input_schema = {
        "type": "object",
        "properties": {
            "query_type": {
                "type": "string",
                "enum": ["standard_detail", "standard_search", "clause_query", "category_browse"],
                "description": "查询类型"
            },
            "standard_id": {
                "type": "string",
                "description": "规范ID (standard_detail查询时需要)"
            },
            "keyword": {
                "type": "string",
                "description": "搜索关键词 (standard_search查询时需要)"
            },
            "standard_category": {
                "type": "string",
                "enum": ["GB", "JGJ", "CJJ", "GB/T", "JG/T"],
                "description": "规范分类 (category_browse查询时需要)"
            },
            "clause_number": {
                "type": "string",
                "description": "条款编号 (clause_query查询时需要)"
            },
            "related_term_id": {
                "type": "string",
                "description": "相关术语ID (查询与术语相关的规范时使用)"
            },
            "limit": {
                "type": "integer",
                "description": "最大结果数",
                "default": 20
            }
        },
        "required": ["query_type"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "standard_id": {"type": "string"},
                    "standard_name": {"type": "string"},
                    "standard_number": {"type": "string"},
                    "standard_category": {"type": "string"},
                    "issue_date": {"type": "string"},
                    "implement_date": {"type": "string"},
                    "status": {"type": "string"},
                    "clauses": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "clause_number": {"type": "string"},
                                "clause_title": {"type": "string"},
                                "clause_content": {"type": "string"}
                            }
                        }
                    },
                    "related_terms": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "term_id": {"type": "string"},
                                "term_name": {"type": "string"}
                            }
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }

    async def execute(self, query_type: str, standard_id: str = None,
                     keyword: str = None, standard_category: str = None,
                     clause_number: str = None, related_term_id: str = None,
                     limit: int = 20) -> Dict:
        """执行规范查询"""
        try:
            if query_type == "standard_detail":
                if not standard_id:
                    raise InputValidationError("standard_detail查询需要standard_id参数")
                result = await self._query_standard_detail(standard_id)
                
            elif query_type == "standard_search":
                if not keyword:
                    raise InputValidationError("standard_search查询需要keyword参数")
                result = await self._search_standards(keyword, limit)
                
            elif query_type == "clause_query":
                if not standard_id or not clause_number:
                    raise InputValidationError("clause_query查询需要standard_id和clause_number参数")
                result = await self._query_clause(standard_id, clause_number)
                
            elif query_type == "category_browse":
                if not standard_category:
                    raise InputValidationError("category_browse查询需要standard_category参数")
                result = await self._browse_category(standard_category, limit)
                
            else:
                raise InputValidationError(f"不支持的查询类型: {query_type}")

            return {
                "success": True,
                "data": result
            }

        except InputValidationError as e:
            return {
                "success": False,
                "error": str(e)
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"查询失败: {str(e)}"
            }
```

### 2.3 材料查询MCP (MCP-Q003)

#### 功能描述
查询建筑材料信息，包括材料属性、技术参数、供应商信息等。

#### 接口设计

```python
class MaterialQueryMCP(BaseMCP):
    name = "material_query"
    description = "查询建筑材料信息"

    input_schema = {
        "type": "object",
        "properties": {
            "query_type": {
                "type": "string",
                "enum": ["material_detail", "material_search", "material_category", "compatible_processes"],
                "description": "查询类型"
            },
            "material_id": {
                "type": "string",
                "description": "材料ID (material_detail查询时需要)"
            },
            "keyword": {
                "type": "string",
                "description": "搜索关键词 (material_search查询时需要)"
            },
            "material_category": {
                "type": "string",
                "enum": ["混凝土", "钢筋", "水泥", "砂石", "防水材料", "保温材料"],
                "description": "材料分类 (material_category查询时需要)"
            },
            "process_id": {
                "type": "string",
                "description": "施工流程ID (compatible_processes查询时使用)"
            },
            "limit": {
                "type": "integer",
                "description": "最大结果数",
                "default": 20
            }
        },
        "required": ["query_type"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "material_id": {"type": "string"},
                    "material_name": {"type": "string"},
                    "material_category": {"type": "string"},
                    "specifications": {
                        "type": "object",
                        "properties": {
                            "strength_grade": {"type": "string"},
                            "density": {"type": "number"},
                            "thermal_conductivity": {"type": "number"},
                            "other_params": {"type": "object"}
                        }
                    },
                    "applicable_standards": {
                        "type": "array",
                        "items": {"type": "string"}
                    },
                    "suppliers": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "supplier_name": {"type": "string"},
                                "contact_info": {"type": "string"},
                                "price_range": {"type": "string"}
                            }
                        }
                    },
                    "compatible_processes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "process_id": {"type": "string"},
                                "process_name": {"type": "string"}
                            }
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }
```

---

## 三、分析类MCP工具

### 3.1 流程分析MCP (MCP-A001)

#### 功能描述
分析施工流程的完整性、依赖关系、资源配置等，提供优化建议。

#### 接口设计

```python
class ProcessAnalysisMCP(BaseMCP):
    name = "process_analysis"
    description = "分析施工流程的完整性、依赖关系、资源配置"

    input_schema = {
        "type": "object",
        "properties": {
            "analysis_type": {
                "type": "string",
                "enum": ["completeness", "dependency", "resource", "optimization"],
                "description": "分析类型"
            },
            "process_ids": {
                "type": "array",
                "items": {"type": "string"},
                "description": "流程ID列表"
            },
            "project_context": {
                "type": "object",
                "description": "项目上下文信息",
                "properties": {
                    "project_type": {"type": "string"},
                    "project_scale": {"type": "string"},
                    "location": {"type": "string"},
                    "season": {"type": "string"}
                }
            }
        },
        "required": ["analysis_type", "process_ids"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "analysis_id": {"type": "string"},
                    "analysis_type": {"type": "string"},
                    "analysis_time": {"type": "string"},
                    "results": {
                        "type": "object",
                        "properties": {
                            "missing_processes": {
                                "type": "array",
                                "items": {"type": "object"}
                            },
                            "dependency_issues": {
                                "type": "array",
                                "items": {"type": "object"}
                            },
                            "resource_conflicts": {
                                "type": "array",
                                "items": {"type": "object"}
                            },
                            "optimization_suggestions": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "suggestion": {"type": "string"},
                                        "priority": {"type": "string"},
                                        "estimated_saving": {"type": "string"}
                                    }
                                }
                            }
                        }
                    },
                    "summary": {
                        "type": "object",
                        "properties": {
                            "total_issues": {"type": "integer"},
                            "high_priority": {"type": "integer"},
                            "medium_priority": {"type": "integer"},
                            "low_priority": {"type": "integer"}
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }

    async def execute(self, analysis_type: str, process_ids: List[str],
                     project_context: Dict = None) -> Dict:
        """执行流程分析"""
        try:
            if analysis_type == "completeness":
                result = await self._analyze_completeness(process_ids, project_context)
            elif analysis_type == "dependency":
                result = await self._analyze_dependency(process_ids)
            elif analysis_type == "resource":
                result = await self._analyze_resource(process_ids, project_context)
            elif analysis_type == "optimization":
                result = await self._analyze_optimization(process_ids, project_context)
            else:
                raise InputValidationError(f"不支持的分析类型: {analysis_type}")

            return {
                "success": True,
                "data": result
            }

        except Exception as e:
            return {
                "success": False,
                "error": f"分析失败: {str(e)}"
            }

    async def _analyze_completeness(self, process_ids: List[str], 
                                    project_context: Dict) -> Dict:
        """分析流程完整性"""
        # 基于术语层次关系和映射关系
        # 检查缺失的流程、构件、材料等
        missing_processes = []
        
        # 查询每个流程所需的构件和材料
        for process_id in process_ids:
            # 查询所需构件
            required_components = await self._query_required_components(process_id)
            # 检查构件是否都已定义
            for component in required_components:
                if not await self._check_component_defined(component):
                    missing_processes.append({
                        "process_id": process_id,
                        "missing_type": "component",
                        "missing_item": component
                    })
            
            # 查询所需材料
            required_materials = await self._query_required_materials(process_id)
            # 检查材料是否都已定义
            for material in required_materials:
                if not await self._check_material_defined(material):
                    missing_processes.append({
                        "process_id": process_id,
                        "missing_type": "material",
                        "missing_item": material
                    })
        
        return {
            "missing_processes": missing_processes,
            "summary": {
                "total_missing": len(missing_processes)
            }
        }

    async def _analyze_dependency(self, process_ids: List[str]) -> Dict:
        """分析流程依赖关系"""
        # 基于工作流程分析依赖关系
        # 检查是否有循环依赖、缺失的前置流程等
        pass

    async def _analyze_resource(self, process_ids: List[str], 
                             project_context: Dict) -> Dict:
        """分析资源配置"""
        # 分析流程所需的设备、人力、材料等
        # 检查资源冲突、资源利用率等
        pass

    async def _analyze_optimization(self, process_ids: List[str], 
                                  project_context: Dict) -> Dict:
        """分析优化建议"""
        # 基于历史数据和最佳实践
        # 提供流程优化、资源配置优化等建议
        pass
```

### 3.2 冲突分析MCP (MCP-A002)

#### 功能描述
分析施工过程中的冲突，包括空间冲突、时间冲突、资源冲突等。

#### 接口设计

```python
class ConflictAnalysisMCP(BaseMCP):
    name = "conflict_analysis"
    description = "分析施工过程中的冲突"

    input_schema = {
        "type": "object",
        "properties": {
            "conflict_type": {
                "type": "string",
                "enum": ["spatial", "temporal", "resource", "all"],
                "description": "冲突类型"
            },
            "processes": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "process_id": {"type": "string"},
                        "process_name": {"type": "string"},
                        "start_time": {"type": "string"},
                        "end_time": {"type": "string"},
                        "location": {
                            "type": "object",
                            "properties": {
                                "floor": {"type": "string"},
                                "zone": {"type": "string"},
                                "coordinates": {"type": "object"}
                            }
                        },
                        "required_resources": {
                            "type": "array",
                            "items": {"type": "string"}
                        }
                    }
                }
            },
            "bim_model": {
                "type": "string",
                "description": "BIM模型ID"
            }
        },
        "required": ["conflict_type", "processes"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "analysis_id": {"type": "string"},
                    "conflict_type": {"type": "string"},
                    "conflicts": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "conflict_id": {"type": "string"},
                                "conflict_type": {"type": "string"},
                                "conflict_level": {
                                    "type": "string",
                                    "enum": ["critical", "high", "medium", "low"]
                                },
                                "involved_processes": {
                                    "type": "array",
                                    "items": {"type": "object"}
                                },
                                "description": {"type": "string"},
                                "suggestion": {"type": "string"},
                                "affected_elements": {
                                    "type": "array",
                                    "items": {"type": "string"}
                                }
                            }
                        }
                    },
                    "summary": {
                        "type": "object",
                        "properties": {
                            "total_conflicts": {"type": "integer"},
                            "critical_conflicts": {"type": "integer"},
                            "high_conflicts": {"type": "integer"},
                            "medium_conflicts": {"type": "integer"},
                            "low_conflicts": {"type": "integer"}
                        }
                    }
                }
            },
            "error": {"type": "string"}
        }
    }
```

---

## 四、处理类MCP工具

### 4.1 文件处理MCP (MCP-P001)

#### 功能描述
处理建筑相关文件，包括图纸解析、BIM模型处理、文档提取等。

#### 接口设计

```python
class FileProcessingMCP(BaseMCP):
    name = "file_processing"
    description = "处理建筑相关文件（图纸、BIM模型、文档）"

    input_schema = {
        "type": "object",
        "properties": {
            "operation_type": {
                "type": "string",
                "enum": ["parse_drawing", "parse_bim", "extract_document", "convert_format"],
                "description": "操作类型"
            },
            "file_path": {
                "type": "string",
                "description": "文件路径"
            },
            "file_format": {
                "type": "string",
                "enum": ["dwg", "dxf", "pdf", "ifc", "rvt", "docx", "xlsx"],
                "description": "文件格式"
            },
            "extract_type": {
                "type": "array",
                "items": {
                    "type": "string",
                    "enum": ["components", "dimensions", "annotations", "materials", "text"]
                },
                "description": "提取类型 (parse_drawing时使用)"
            },
            "target_format": {
                "type": "string",
                "description": "目标格式 (convert_format时使用)"
            }
        },
        "required": ["operation_type", "file_path", "file_format"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "file_id": {"type": "string"},
                    "file_name": {"type": "string"},
                    "parsed_data": {
                        "type": "object",
                        "properties": {
                            "components": {"type": "array"},
                            "dimensions": {"type": "array"},
                            "annotations": {"type": "array"}
                        }
                    },
                    "extracted_text": {"type": "string"},
                    "converted_file_path": {"type": "string"}
                }
            },
            "error": {"type": "string"}
        }
    }
```

---

## 五、报告类MCP工具

### 5.1 报告生成MCP (MCP-R001)

#### 功能描述
生成各类分析报告，包括进度报告、质量报告、成本报告等。

#### 接口设计

```python
class ReportGenerationMCP(BaseMCP):
    name = "report_generation"
    description = "生成施工分析报告"

    input_schema = {
        "type": "object",
        "properties": {
            "report_type": {
                "type": "string",
                "enum": ["progress", "quality", "cost", "safety", "comprehensive"],
                "description": "报告类型"
            },
            "project_id": {
                "type": "string",
                "description": "项目ID"
            },
            "time_range": {
                "type": "object",
                "properties": {
                    "start_date": {"type": "string"},
                    "end_date": {"type": "string"}
                }
            },
            "format": {
                "type": "string",
                "enum": ["pdf", "html", "docx", "xlsx"],
                "description": "报告格式",
                "default": "pdf"
            },
            "include_charts": {
                "type": "boolean",
                "description": "是否包含图表",
                "default": True
            },
            "language": {
                "type": "string",
                "enum": ["zh", "en"],
                "description": "语言",
                "default": "zh"
            }
        },
        "required": ["report_type", "project_id"]
    }

    output_schema = {
        "type": "object",
        "properties": {
            "success": {"type": "boolean"},
            "data": {
                "type": "object",
                "properties": {
                    "report_id": {"type": "string"},
                    "report_title": {"type": "string"},
                    "generation_time": {"type": "string"},
                    "report_file_path": {"type": "string"},
                    "report_url": {"type": "string"}
                }
            },
            "error": {"type": "string"}
        }
    }
```

---

## 六、MCP工具开发计划

### 6.1 开发阶段

| 阶段 | 时间 | 工具 | 交付物 |
|------|------|------|--------|
| 阶段1 | M3-M4 | 查询类MCP (3个) | 可用的MCP工具 |
| 阶段2 | M5-M6 | 分析类MCP (3个) | 可用的MCP工具 |
| 阶段3 | M7-M8 | 处理类MCP (2个) | 可用的MCP工具 |
| 阶段4 | M9-M10 | 报告类MCP (2个) | 可用的MCP工具 |
| 阶段5 | M11-M12 | 集成测试优化 | 完整的MCP工具集 |

### 6.2 优先级

| 优先级 | MCP工具 | 原因 |
|--------|---------|------|
| P0 | 术语查询MCP (MCP-Q001) | 核心功能，依赖度高 |
| P0 | 规范查询MCP (MCP-Q002) | 核心功能，依赖度高 |
| P1 | 材料查询MCP (MCP-Q003) | 核心功能，依赖度中 |
| P1 | 流程分析MCP (MCP-A001) | 重要功能，依赖度高 |
| P2 | 冲突分析MCP (MCP-A002) | 重要功能，依赖度中 |
| P2 | 文件处理MCP (MCP-P001) | 重要功能，依赖度中 |
| P3 | 报告生成MCP (MCP-R001) | 辅助功能，依赖度低 |

### 6.3 技术栈

| 模块 | 技术方案 | 说明 |
|------|---------|------|
| 后端框架 | FastAPI | 高性能异步框架 |
| 数据库 | PostgreSQL + RDF4J | 关系型+图数据库 |
| 图数据库 | Apache Jena Fuseki | SPARQL查询 |
| 文档生成 | ReportLab | PDF报告生成 |
| OCR引擎 | PaddleOCR | 文字识别 |
| BIM处理 | IfcOpenShell | IFC模型处理 |
| 文档解析 | PyMuPDF + python-docx | 文档解析 |

---

## 七、MCP工具集成

### 7.1 与知识库集成

所有MCP工具通过统一的接口访问建筑工程知识底座：

```python
class KnowledgeBaseClient:
    """知识库客户端"""
    
    def __init__(self, endpoint: str):
        self.endpoint = endpoint
    
    async def query_terminology(self, query: str) -> Dict:
        """查询术语"""
        pass
    
    async def query_standards(self, query: str) -> Dict:
        """查询规范"""
        pass
    
    async def query_materials(self, query: str) -> Dict:
        """查询材料"""
        pass
```

### 7.2 与AI Agent集成

所有MCP工具实现统一的MCP协议，可被AI Agent直接调用：

```python
class MCPServer:
    """MCP服务器"""
    
    def __init__(self):
        self.tools = {
            "term_query": TermQueryMCP(),
            "standard_query": StandardQueryMCP(),
            "material_query": MaterialQueryMCP(),
            # ... 其他工具
        }
    
    async def call_tool(self, tool_name: str, params: Dict) -> Dict:
        """调用MCP工具"""
        if tool_name not in self.tools:
            raise ValueError(f"Unknown tool: {tool_name}")
        
        tool = self.tools[tool_name]
        return await tool.execute(**params)
```

---

## 八、MCP工具测试

### 8.1 测试用例

| 测试类型 | 用例数量 | 覆盖率 |
|---------|---------|-------|
| 单元测试 | 50+ | >80% |
| 集成测试 | 20+ | >70% |
| 性能测试 | 10+ | 核心场景100% |
| 用户验收测试 | 15+ | 核心场景100% |

### 8.2 性能指标

| 指标 | 目标值 |
|------|--------|
| 查询响应时间 | <1s (简单查询), <5s (复杂查询) |
| 分析响应时间 | <30s (小规模), <5min (大规模) |
| 并发支持 | 100+ QPS |
| 可用性 | 99.9% |

---

## 九、下一步计划

### 9.1 待开发MCP工具

- [ ] 术语查询MCP (MCP-Q001)
- [ ] 规范查询MCP (MCP-Q002)
- [ ] 材料查询MCP (MCP-Q003)
- [ ] 流程分析MCP (MCP-A001)
- [ ] 冲突分析MCP (MCP-A002)
- [ ] 文件处理MCP (MCP-P001)
- [ ] 报告生成MCP (MCP-R001)

### 9.2 待开发功能

- [ ] MCP工具集成
- [ ] MCP协议实现
- [ ] 性能优化
- [ ] 文档编写
- [ ] 测试用例编写

---

**版本历史**:
- v1.0 (2026-03-14): 初始MCP工具详细设计方案，10个MCP工具

**下一步**:
- 开始开发优先级最高的MCP工具
- 建立MCP工具开发环境
- 编写MCP工具测试用例

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-14 12:30
