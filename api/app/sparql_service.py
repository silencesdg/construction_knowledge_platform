"""
SPARQL查询服务
封装所有SPARQL查询逻辑
"""

from SPARQLWrapper import SPARQLWrapper, JSON
from typing import List, Dict, Any, Optional
from datetime import datetime
import hashlib

from app.config import settings, NAMESPACES
from app.models import (
    ConceptDetail, ConceptHierarchy, ConceptRelation,
    Mapping, MappingGroup, CollectionMember,
    SearchResult, Recommendation
)


class SPARQLService:
    """SPARQL查询服务类"""
    
    def __init__(self):
        """初始化SPARQL服务"""
        self.sparql = SPARQLWrapper(settings.SPARQL_ENDPOINT)
        self.sparql.setReturnFormat(JSON)
        
        # 构建命名空间前缀
        self.prefixes = "\n".join([
            f"PREFIX {prefix}: <{uri}>"
            for prefix, uri in NAMESPACES.items()
        ])
    
    def execute_query(self, query: str) -> Dict[str, Any]:
        """
        执行SPARQL查询
        
        Args:
            query: SPARQL查询字符串
            
        Returns:
            查询结果字典
        """
        self.sparql.setQuery(query)
        return self.sparql.query().convert()
    
    def generate_cache_key(self, query: str) -> str:
        """生成查询缓存键"""
        return f"sparql:{hashlib.md5(query.encode()).hexdigest()}"
    
    # ========== 概念查询方法 ==========
    
    def get_concept_detail(self, concept_id: str, lang: str = "zh") -> Optional[ConceptDetail]:
        """
        获取概念详情
        
        Args:
            concept_id: 概念ID
            lang: 语言（zh/en）
            
        Returns:
            概念详情或None
        """
        # 构建概念URI
        concept_uri = f"{NAMESPACES['con-skos']}{concept_id}"
        
        query = f"""
        {self.prefixes}
        
        SELECT ?prefLabel ?altLabel ?definition ?broader
        WHERE {{
          <{concept_uri}> a skos:Concept ;
                        skos:prefLabel ?prefLabel ;
                        OPTIONAL {{ <{concept_uri}> skos:altLabel ?altLabel . }} ;
                        OPTIONAL {{ <{concept_uri}> skos:definition ?definition . }} ;
                        OPTIONAL {{ <{concept_uri}> skos:broader ?broader . }} .
          FILTER (lang(?prefLabel) = "{lang}")
        }}
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            if not bindings:
                return None
            
            # 提取数据
            row = bindings[0]
            pref_label = row.get("prefLabel", {}).get("value")
            alt_labels = [b.get("altLabel", {}).get("value") for b in bindings]
            definition = row.get("definition", {}).get("value")
            broader = row.get("broader", {}).get("value")
            
            # 提取narrower和related
            narrower = self._get_narrower(concept_uri, lang)
            related = self._get_related(concept_uri, lang)
            
            return ConceptDetail(
                concept_id=concept_id,
                pref_label=pref_label,
                alt_labels=list(set(alt_labels)),  # 去重
                definition=definition,
                broader=broader,
                narrower=narrower,
                related=related
            )
        except Exception as e:
            print(f"Error querying concept detail: {e}")
            return None
    
    def _get_narrower(self, concept_uri: str, lang: str = "zh") -> List[str]:
        """获取下级概念ID列表"""
        query = f"""
        {self.prefixes}
        
        SELECT ?narrower ?narrowerLabel
        WHERE {{
          <{concept_uri}> skos:narrower ?narrower .
          ?narrower skos:prefLabel ?narrowerLabel .
          FILTER (lang(?narrowerLabel) = "{lang}")
        }}
        ORDER BY ?narrowerLabel
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            return [b.get("narrower", {}).get("value") for b in bindings]
        except Exception as e:
            print(f"Error querying narrower: {e}")
            return []
    
    def _get_related(self, concept_uri: str, lang: str = "zh") -> List[str]:
        """获取相关概念ID列表"""
        query = f"""
        {self.prefixes}
        
        SELECT ?related ?relatedLabel
        WHERE {{
          <{concept_uri}> skos:relatedMatch ?related .
          ?related skos:prefLabel ?relatedLabel .
          FILTER (lang(?relatedLabel) = "{lang}")
        }}
        ORDER BY ?relatedLabel
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            return [b.get("related", {}).get("value") for b in bindings]
        except Exception as e:
            print(f"Error querying related: {e}")
            return []
    
    # ========== 层次查询方法 ==========
    
    def get_concept_hierarchy(self, concept_id: str, max_depth: int = 10, lang: str = "zh") -> List[ConceptHierarchy]:
        """
        获取概念层次结构
        
        Args:
            concept_id: 概念ID
            max_depth: 最大深度
            lang: 语言
            
        Returns:
            概念层次列表
        """
        concept_uri = f"{NAMESPACES['con-skos']}{concept_id}"
        
        # 递归查询所有下级概念
        query = f"""
        {self.prefixes}
        
        SELECT ?concept ?prefLabel ?depth
        WHERE {{
          {{
            SELECT ?concept ?prefLabel (COUNT(?mid) AS ?depth)
            WHERE {{
              <{concept_uri}> skos:narrower* ?mid .
              ?mid skos:narrower ?concept .
              ?concept skos:prefLabel ?prefLabel .
              FILTER (lang(?prefLabel) = "{lang}")
            }}
            GROUP BY ?concept ?prefLabel
          }}
        }}
        ORDER BY ?depth
        LIMIT 100
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            # 构建层次结构
            hierarchy_map = {}
            root_list = []
            
            for b in bindings:
                concept = b.get("concept", {}).get("value")
                label = b.get("prefLabel", {}).get("value")
                depth = int(b.get("depth", {}).get("value", 0))
                
                # 提取concept_id
                concept_simple_id = concept.split("/")[-1]
                
                hierarchy_map[concept] = ConceptHierarchy(
                    concept=ConceptDetail(
                        concept_id=concept_simple_id,
                        pref_label=label
                    ),
                    depth=depth,
                    children=[]
                )
            
            # 构建树形结构（简化版，只返回平铺列表）
            return list(hierarchy_map.values())
        except Exception as e:
            print(f"Error querying hierarchy: {e}")
            return []
    
    # ========== 关系查询方法 ==========
    
    def get_concept_relations(self, concept_id: str, relation_type: Optional[str] = None, lang: str = "zh") -> List[ConceptRelation]:
        """
        获取概念关系
        
        Args:
            concept_id: 概念ID
            relation_type: 关系类型（可选）
            lang: 语言
            
        Returns:
            概念关系列表
        """
        concept_uri = f"{NAMESPACES['con-skos']}{concept_id}"
        
        # 构建关系类型过滤
        relation_filter = ""
        if relation_type:
            relation_filter = f"FILTER (?relationType = skos:{relation_type})"
        else:
            relation_filter = f'FILTER (?relationType IN (skos:exactMatch, skos:closeMatch, skos:relatedMatch))'
        
        query = f"""
        {self.prefixes}
        
        SELECT ?relationType ?target ?targetLabel
        WHERE {{
          <{concept_uri}> ?relationType ?target .
          OPTIONAL {{
            ?target skos:prefLabel ?targetLabel .
            FILTER (lang(?targetLabel) = "{lang}")
          }}
          {relation_filter}
        }}
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            relations = []
            for b in bindings:
                relation_type_str = b.get("relationType", {}).get("value", "").split("/")[-1]
                target = b.get("target", {}).get("value")
                target_label = b.get("targetLabel", {}).get("value")
                
                # 判断目标类型
                target_type = None
                if "ontology" in target:
                    target_type = "ontology"
                elif "ifc" in target:
                    target_type = "ifc"
                elif "skos" in target:
                    target_type = "skos"
                
                relations.append(ConceptRelation(
                    relation_type=relation_type_str,
                    target=target,
                    target_label=target_label,
                    target_type=target_type
                ))
            
            return relations
        except Exception as e:
            print(f"Error querying relations: {e}")
            return []
    
    # ========== 映射查询方法 ==========
    
    def get_mappings_to_ontology(self, concept_id: str, mapping_type: Optional[str] = None) -> MappingGroup:
        """
        获取到本体类的映射
        
        Args:
            concept_id: 概念ID
            mapping_type: 映射类型（可选）
            
        Returns:
            映射分组
        """
        concept_uri = f"{NAMESPACES['con-skos']}{concept_id}"
        
        # 构建映射类型过滤
        mapping_filter = ""
        if mapping_type:
            mapping_filter = f"FILTER (?mappingType = skos:{mapping_type})"
        else:
            mapping_filter = f'FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))'
        
        query = f"""
        {self.prefixes}
        
        SELECT ?mappingType ?target ?targetLabel ?confidence ?note
        WHERE {{
          <{concept_uri}> ?mappingType ?target .
          FILTER (regex(str(?target), "ontology"))
          OPTIONAL {{ ?target rdfs:label ?targetLabel . }}
          OPTIONAL {{ ?target con:mappingConfidence ?confidence . }}
          OPTIONAL {{ ?target skos:note ?note . }}
          {mapping_filter}
        }}
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [])
            
            mapping_group = MappingGroup()
            
            for b in bindings:
                mapping_type_str = b.get("mappingType", {}).get("value", "").split("/")[-1]
                target = b.get("target", {}).get("value")
                target_label = b.get("targetLabel", {}).get("value")
                confidence = b.get("confidence", {}).get("value")
                note = b.get("note", {}).get("value")
                
                mapping = Mapping(
                    mapping_type=mapping_type_str,
                    target=target,
                    target_label=target_label,
                    confidence=confidence,
                    note=note
                )
                
                # 按类型分组
                if mapping_type_str == "exactMatch":
                    mapping_group.exact_match.append(mapping)
                elif mapping_type_str == "closeMatch":
                    mapping_group.close_match.append(mapping)
                elif mapping_type_str == "broadMatch":
                    mapping_group.broad_match.append(mapping)
                elif mapping_type_str == "narrowMatch":
                    mapping_group.narrow_match.append(mapping)
                elif mapping_type_str == "relatedMatch":
                    mapping_group.related_match.append(mapping)
            
            return mapping_group
        except Exception as e:
            print(f"Error querying ontology mappings: {e}")
            return MappingGroup()
    
    # ========== 搜索方法 ==========
    
    def search_concepts(self, query_str: str, lang: str = "zh", limit: int = 20, offset: int = 0) -> SearchResponse:
        """
        搜索概念
        
        Args:
            query_str: 搜索关键词
            lang: 语言
            limit: 返回数量
            offset: 偏移量
            
        Returns:
            搜索响应
        """
        # 多条件搜索（精确+模糊+定义）
        query = f"""
        {self.prefixes}
        
        SELECT ?concept ?prefLabel ?altLabel ?definition ?matchType
        WHERE {{
          {{
            # 精确匹配prefLabel
            ?concept skos:prefLabel ?prefLabel .
            FILTER (regex(str(?prefLabel), "{query_str}", "i"))
            BIND("exact" AS ?matchType)
          }} UNION {{
            # 模糊匹配altLabel
            ?concept skos:prefLabel ?prefLabel2 ;
                     skos:altLabel ?altLabel .
            FILTER (regex(str(?altLabel), "{query_str}", "i"))
            BIND(?prefLabel2 AS ?prefLabel)
            BIND("fuzzy" AS ?matchType)
          }} UNION {{
            # 定义匹配
            ?concept skos:prefLabel ?prefLabel ;
                     skos:definition ?definition .
            FILTER (regex(str(?definition), "{query_str}", "i"))
            BIND("definition" AS ?matchType)
          }}
          FILTER (lang(?prefLabel) = "{lang}")
        }}
        LIMIT {limit + offset}
        """
        
        try:
            results = self.execute_query(query)
            bindings = results.get("results", {}).get("bindings", [offset:])
            
            # 分页
            total = len(bindings)
            paged_bindings = bindings[offset:offset + limit]
            
            search_results = []
            for b in paged_bindings:
                concept = b.get("concept", {}).get("value")
                pref_label = b.get("prefLabel", {}).get("value")
                alt_label = b.get("altLabel", {}).get("value")
                definition = b.get("definition", {}).get("value")
                match_type = b.get("matchType", {}).get("value")
                
                concept_id = concept.split("/")[-1]
                
                search_results.append(SearchResult(
                    concept_id=concept_id,
                    pref_label=pref_label,
                    alt_labels=[alt_label] if alt_label else [],
                    definition=definition,
                    match_type=match_type
                ))
            
            return SearchResponse(
                query=query_str,
                total=total,
                results=search_results
            )
        except Exception as e:
            print(f"Error searching concepts: {e}")
            return SearchResponse(query=query_str, total=0, results=[])


# 全局SPARQL服务实例
sparql_service = SPARQLService()
