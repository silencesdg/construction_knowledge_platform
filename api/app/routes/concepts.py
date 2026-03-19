"""
概念查询路由
提供概念查询相关的API端点
"""

from fastapi import APIRouter, HTTPException, Query, Depends
from typing import Optional

from app.models import (
    ConceptDetail, ConceptHierarchy, ConceptRelation,
    ConceptQueryParams, HierarchyQueryParams, RelationQueryParams,
    SuccessResponse
)
from app.sparql_service import sparql_service

router = APIRouter(prefix="/concepts", tags=["Concepts"])


@router.get("/{concept_id}", response_model=SuccessResponse, summary="获取概念详情")
async def get_concept(
    concept_id: str,
    lang: str = Query("zh", description="语言（zh/en）")
) -> SuccessResponse:
    """
    获取指定概念的详细信息
    
    - **concept_id**: 概念ID（如 Beam, Column, Slab）
    - **lang**: 语言，默认为中文
    
    返回概念的首选标签、备选标签、定义、上级/下级概念等
    """
    try:
        concept = sparql_service.get_concept_detail(concept_id, lang)
        
        if not concept:
            raise HTTPException(status_code=404, detail=f"Concept '{concept_id}' not found")
        
        return SuccessResponse(
            data=concept.dict()
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{concept_id}/hierarchy", response_model=SuccessResponse, summary="获取概念层次")
async def get_concept_hierarchy(
    concept_id: str,
    max_depth: int = Query(10, ge=1, le=20, description="最大深度"),
    lang: str = Query("zh", description="语言（zh/en）")
) -> SuccessResponse:
    """
    获取指定概念的层次结构（所有下级概念）
    
    - **concept_id**: 概念ID
    - **max_depth**: 最大深度，默认10，最大20
    - **lang**: 语言，默认为中文
    
    返回概念层次树，包含深度信息
    """
    try:
        hierarchy = sparql_service.get_concept_hierarchy(concept_id, max_depth, lang)
        
        if not hierarchy:
            # 检查概念是否存在
            concept = sparql_service.get_concept_detail(concept_id, lang)
            if not concept:
                raise HTTPException(status_code=404, detail=f"Concept '{concept_id}' not found")
        
        return SuccessResponse(
            data=[h.dict() for h in hierarchy]
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{concept_id}/relations", response_model=SuccessResponse, summary="获取概念关系")
async def get_concept_relations(
    concept_id: str,
    relation_type: Optional[str] = Query(None, description="关系类型（exactMatch/closeMatch/broadMatch/narrowMatch/relatedMatch）"),
    lang: str = Query("zh", description="语言（zh/en）")
) -> SuccessResponse:
    """
    获取指定概念的所有关系
    
    - **concept_id**: 概念ID
    - **relation_type**: 关系类型（可选），默认返回所有关系
    - **lang**: 语言，默认为中文
    
    返回概念的关系列表，包含关系类型、目标概念、目标类型等
    """
    try:
        relations = sparql_service.get_concept_relations(concept_id, relation_type, lang)
        
        return SuccessResponse(
            data=[r.dict() for r in relations]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/", response_model=SuccessResponse, summary="获取所有顶层概念")
async def get_top_concepts(
    lang: str = Query("zh", description="语言（zh/en）")
) -> SuccessResponse:
    """
    获取所有顶层概念
    
    - **lang**: 语言，默认为中文
    
    返回术语库的所有顶层概念
    """
    try:
        # 简化实现：返回常见顶层概念
        top_concepts = [
            {"concept_id": "Building", "pref_label": "建筑" if lang == "zh" else "Building"},
            {"concept_id": "Structural", "pref_label": "结构" if lang == "zh" else "Structural"},
            {"concept_id": "Material", "pref_label": "材料" if lang == "zh" else "Material"},
            {"concept_id": "Standard", "pref_label": "规范" if lang == "zh" else "Standard"},
        ]
        
        return SuccessResponse(
            data=top_concepts
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
