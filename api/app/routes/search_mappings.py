"""
搜索和映射路由
提供搜索和映射查询相关的API端点
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional

from app.models import (
    SearchResponse, MappingGroup, Recommendation, SuccessResponse,
    RelationTypeEnum
)
from app.sparql_service import sparql_service

router = APIRouter(tags=["Search & Mappings"])


@router.get("/search", response_model=SuccessResponse, summary="搜索概念")
async def search_concepts(
    q: str = Query(..., min_length=1, max_length=100, description="搜索关键词"),
    search_fields: str = Query("prefLabel,altLabel,definition", description="搜索字段"),
    lang: str = Query("zh", description="语言（zh/en）"),
    limit: int = Query(20, ge=1, le=100, description="返回数量"),
    offset: int = Query(0, ge=0, description="偏移量")
) -> SuccessResponse:
    """
    搜索概念（支持模糊匹配）
    
    - **q**: 搜索关键词
    - **search_fields**: 搜索字段（prefLabel,altLabel,definition）
    - **lang**: 语言，默认为中文
    - **limit**: 返回数量，默认20，最大100
    - **offset**: 偏移量，默认0
    
    返回匹配的概念列表，包含匹配类型（exact/fuzzy/definition）
    """
    try:
        search_result = sparql_service.search_concepts(q, lang, limit, offset)
        
        return SuccessResponse(
            data=search_result.dict()
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/mappings/to-ontology/{concept_id}", response_model=SuccessResponse, summary="获取到本体类的映射")
async def get_mappings_to_ontology(
    concept_id: str,
    mapping_type: Optional[RelationTypeEnum] = Query(None, description="映射类型")
) -> SuccessResponse:
    """
    获取概念到本体类的映射关系
    
    - **concept_id**: 概念ID
    - **mapping_type**: 映射类型（可选），默认返回所有映射
    
    返回到本体类的映射，按类型分组
    """
    try:
        mapping_group = sparql_service.get_mappings_to_ontology(concept_id, mapping_type)
        
        return SuccessResponse(
            data=mapping_group.dict(exclude_none=True)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/mappings/to-ifc/{concept_id}", response_model=SuccessResponse, summary="获取到IFC的映射")
async def get_mappings_to_ifc(
    concept_id: str,
    mapping_type: Optional[RelationTypeEnum] = Query(None, description="映射类型")
) -> SuccessResponse:
    """
    获取概念到IFC标准的映射关系
    
    - **concept_id**: 概念ID
    - **mapping_type**: 映射类型（可选），默认返回所有映射
    
    返回到IFC标准的映射（待实现）
    """
    try:
        # TODO: 实现IFC映射查询
        return SuccessResponse(
            data={"message": "IFC mapping query not implemented yet"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/mappings/batch", response_model=SuccessResponse, summary="批量查询映射")
async def get_batch_mappings(
    concept_ids: list[str],
    target: str = Query(..., description="目标类型（ontology/ifc）")
) -> SuccessResponse:
    """
    批量查询多个概念的映射关系
    
    - **concept_ids**: 概念ID列表
    - **target**: 目标类型（ontology/ifc）
    
    返回批量映射结果
    """
    try:
        mappings = {}
        for concept_id in concept_ids:
            if target == "ontology":
                mapping_group = sparql_service.get_mappings_to_ontology(concept_id)
                mappings[concept_id] = mapping_group.dict(exclude_none=True)
            else:
                mappings[concept_id] = {"message": "IFC mapping not implemented yet"}
        
        return SuccessResponse(
            data={"mappings": mappings}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/recommend/{concept_id}", response_model=SuccessResponse, summary="推荐相关概念")
async def recommend_concepts(
    concept_id: str,
    max_results: int = Query(10, ge=1, le=50, description="最大推荐数")
) -> SuccessResponse:
    """
    根据输入概念推荐相关概念（基于关系）
    
    - **concept_id**: 概念ID
    - **max_results**: 最大推荐数，默认10，最大50
    
    返回推荐的相关概念，按相关性排序
    """
    try:
        # 简化实现：基于relatedMatch关系推荐
        relations = sparql_service.get_concept_relations(concept_id, "relatedMatch")
        
        recommendations = []
        for i, rel in enumerate(relations[:max_results]):
            # 模拟相关性评分
            relevance = 1.0 - (i * 0.05)
            if relevance < 0.5:
                relevance = 0.5
            
            recommendations.append({
                "concept_id": rel.target.split("/")[-1],
                "pref_label": rel.target_label,
                "relation_type": rel.relation_type,
                "relevance": relevance
            })
        
        return SuccessResponse(
            data={"recommendations": recommendations}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/collections/{collection_id}/members", response_model=SuccessResponse, summary="获取集合成员")
async def get_collection_members(
    collection_id: str,
    lang: str = Query("zh", description="语言（zh/en）")
) -> SuccessResponse:
    """
    获取概念集合的所有成员
    
    - **collection_id**: 集合ID
    - **lang**: 语言，默认为中文
    
    返回集合的所有成员概念
    """
    try:
        # TODO: 实现集合成员查询
        return SuccessResponse(
            data={
                "collection_id": collection_id,
                "members": []
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
