"""
API数据模型
定义请求和响应的数据结构
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class LanguageEnum(str, Enum):
    """支持的语言"""
    ZH = "zh"  # 中文
    EN = "en"  # 英文


class RelationTypeEnum(str, Enum):
    """关系类型枚举"""
    EXACT_MATCH = "exactMatch"
    CLOSE_MATCH = "closeMatch"
    BROAD_MATCH = "broadMatch"
    NARROW_MATCH = "narrowMatch"
    RELATED_MATCH = "relatedMatch"


class MappingTargetTypeEnum(str, Enum):
    """映射目标类型"""
    ONTOLOGY = "ontology"  # 本体类
    IFC = "ifc"  # IFC类
    SKOS = "skos"  # SKOS概念


# ========== 概念相关模型 ==========

class ConceptBase(BaseModel):
    """概念基础模型"""
    concept_id: str = Field(..., description="概念ID")
    pref_label: str = Field(..., description="首选标签")
    alt_labels: List[str] = Field(default_factory=list, description="备选标签")
    definition: Optional[str] = Field(None, description="概念定义")


class ConceptDetail(ConceptBase):
    """概念详情模型"""
    broader: Optional[str] = Field(None, description="上级概念ID")
    narrower: List[str] = Field(default_factory=list, description="下级概念ID列表")
    related: List[str] = Field(default_factory=list, description="相关概念ID列表")
    in_scheme: Optional[str] = Field(None, description="所属概念方案ID")


class ConceptHierarchy(BaseModel):
    """概念层次结构模型"""
    concept: ConceptDetail
    depth: int = Field(..., ge=0, description="层次深度")
    children: List["ConceptHierarchy"] = Field(default_factory=list, description="子概念层次")


# 更新类型注解以支持递归
ConceptHierarchy.model_rebuild()


# ========== 关系相关模型 ==========

class ConceptRelation(BaseModel):
    """概念关系模型"""
    relation_type: RelationTypeEnum = Field(..., description="关系类型")
    target: str = Field(..., description="目标概念URI")
    target_label: Optional[str] = Field(None, description="目标标签")
    target_type: Optional[MappingTargetTypeEnum] = Field(None, description="目标类型")


# ========== 映射相关模型 ==========

class Mapping(BaseModel):
    """映射关系模型"""
    mapping_type: RelationTypeEnum = Field(..., description="映射类型")
    target: str = Field(..., description="目标URI")
    target_label: Optional[str] = Field(None, description="目标标签")
    confidence: Optional[str] = Field(None, description="置信度（high/medium/low）")
    note: Optional[str] = Field(None, description="映射备注")


class MappingGroup(BaseModel):
    """映射分组模型（按类型分组）"""
    exact_match: List[Mapping] = Field(default_factory=list, description="精确匹配")
    close_match: List[Mapping] = Field(default_factory=list, description="贴近匹配")
    broad_match: List[Mapping] = Field(default_factory=list, description="宽泛匹配")
    narrow_match: List[Mapping] = Field(default_factory=list, description="狭窄匹配")
    related_match: List[Mapping] = Field(default_factory=list, description="相关匹配")


# ========== 集合相关模型 ==========

class CollectionMember(BaseModel):
    """集合成员模型"""
    concept_id: str = Field(..., description="概念ID")
    pref_label: str = Field(..., description="首选标签")


# ========== 搜索相关模型 ==========

class SearchResult(BaseModel):
    """搜索结果模型"""
    concept_id: str = Field(..., description="概念ID")
    pref_label: str = Field(..., description="首选标签")
    alt_labels: List[str] = Field(default_factory=list, description="备选标签")
    definition: Optional[str] = Field(None, description="概念定义")
    match_type: str = Field(..., description="匹配类型（exact/fuzzy/definition）")


class SearchResponse(BaseModel):
    """搜索响应模型"""
    query: str = Field(..., description="搜索关键词")
    total: int = Field(..., ge=0, description="结果总数")
    results: List[SearchResult] = Field(default_factory=list, description="结果列表")


# ========== 推荐相关模型 ==========

class Recommendation(BaseModel):
    """推荐概念模型"""
    concept_id: str = Field(..., description="概念ID")
    pref_label: str = Field(..., description="首选标签")
    relation_type: str = Field(..., description="关系类型")
    relevance: float = Field(..., ge=0, le=1, description="相关性评分")


# ========== 验证相关模型 ==========

class ConceptValidationResult(BaseModel):
    """概念验证结果模型"""
    concept_id: str = Field(..., description="概念ID")
    valid: bool = Field(..., description="是否有效")
    missing_properties: List[str] = Field(default_factory=list, description="缺失的属性")
    warnings: List[str] = Field(default_factory=list, description="警告信息")


class MappingValidationResult(BaseModel):
    """映射验证结果模型"""
    total_mappings: int = Field(..., ge=0, description="映射总数")
    invalid_mappings: List[Dict[str, Any]] = Field(default_factory=list, description="无效映射列表")
    valid: bool = Field(..., description="是否全部有效")


# ========== 通用响应模型 ==========

class ResponseMeta(BaseModel):
    """响应元数据"""
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="响应时间戳")
    request_id: Optional[str] = Field(None, description="请求ID")


class SuccessResponse(BaseModel):
    """成功响应模型"""
    code: int = Field(200, description="HTTP状态码")
    message: str = Field("success", description="响应消息")
    data: Any = Field(None, description="响应数据")
    meta: Optional[ResponseMeta] = Field(None, description="响应元数据")


class ErrorResponse(BaseModel):
    """错误响应模型"""
    code: int = Field(..., description="错误码")
    message: str = Field(..., description="错误消息")
    error: Dict[str, Any] = Field(..., description="错误详情")
    meta: Optional[ResponseMeta] = Field(None, description="响应元数据")


class ValidationErrorDetail(BaseModel):
    """验证错误详情"""
    type: str = Field(..., description="错误类型")
    details: str = Field(..., description="错误详情")


# ========== 请求参数模型 ==========

class ConceptQueryParams(BaseModel):
    """概念查询参数"""
    lang: LanguageEnum = Field(LanguageEnum.ZH, description="语言")


class SearchQueryParams(BaseModel):
    """搜索查询参数"""
    q: str = Field(..., min_length=1, max_length=100, description="搜索关键词")
    search_fields: str = Field("prefLabel,altLabel,definition", description="搜索字段")
    lang: LanguageEnum = Field(LanguageEnum.ZH, description="语言")
    limit: int = Field(20, ge=1, le=100, description="返回数量")
    offset: int = Field(0, ge=0, description="偏移量")


class HierarchyQueryParams(BaseModel):
    """层次查询参数"""
    max_depth: int = Field(10, ge=1, le=20, description="最大深度")
    lang: LanguageEnum = Field(LanguageEnum.ZH, description="语言")


class RelationQueryParams(BaseModel):
    """关系查询参数"""
    relation_type: Optional[RelationTypeEnum] = Field(None, description="关系类型")
    lang: LanguageEnum = Field(LanguageEnum.ZH, description="语言")


class MappingQueryParams(BaseModel):
    """映射查询参数"""
    mapping_type: Optional[RelationTypeEnum] = Field(None, description="映射类型")
