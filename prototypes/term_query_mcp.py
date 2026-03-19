"""
Construction Knowledge Base - Term Query MCP Tool (Prototype)

This is a prototype implementation of the term query MCP tool
for the Construction Knowledge Base.

Author: 三德子 🐈
Version: 0.1.0
"""

from typing import Dict, List, Optional, Any
import logging
from dataclasses import dataclass
from enum import Enum

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QueryType(Enum):
    """Query type enumeration"""
    TERM_DETAIL = "term_detail"
    HIERARCHY = "hierarchy"
    RELATED = "related"
    SEARCH = "search"


class RelationType(Enum):
    """Relation type enumeration"""
    BROADER = "broader"
    NARROWER = "narrower"
    RELATED = "related"
    REQUIRES_COMPONENT = "requiresComponent"
    REQUIRES_MATERIAL = "requiresMaterial"
    FOLLOWS_STANDARD = "followsStandard"
    REQUIRES_EQUIPMENT = "requiresEquipment"


@dataclass
class Term:
    """Term data model"""
    term_id: str
    pref_label: str
    alt_labels: List[str]
    definition: str
    term_type: str
    work_flow: Optional[str] = None
    construction_standard: Optional[str] = None


@dataclass
class Component:
    """Component data model"""
    component_id: str
    component_name: str
    component_type: str


@dataclass
class Material:
    """Material data model"""
    material_id: str
    material_name: str
    material_type: str


@dataclass
class Standard:
    """Standard data model"""
    standard_id: str
    standard_name: str
    standard_number: Optional[str] = None


@dataclass
class Equipment:
    """Equipment data model"""
    equipment_id: str
    equipment_name: str
    equipment_type: str


class InputValidationError(Exception):
    """Input validation error"""
    pass


class MockKnowledgeBase:
    """Mock knowledge base for prototype testing"""
    
    def __init__(self):
        """Initialize mock knowledge base with sample terms"""
        self.terms = {}
        self._load_sample_terms()
    
    def _load_sample_terms(self):
        """Load sample terms"""
        # Concrete pouring process
        concrete_pouring = Term(
            term_id="con-skos:ConcretePouring",
            pref_label="混凝土浇筑",
            alt_labels=["砼浇筑", "浇注"],
            definition="将混凝土浇筑到模板中，形成混凝土结构的过程",
            term_type="Process",
            work_flow="测量放样 → 钢筋绑扎 → 模板支设 → 混凝土浇筑 → 养护",
            construction_standard="GB50204"
        )
        
        # Reinforcement
        reinforcement = Term(
            term_id="con:Reinforcement",
            pref_label="钢筋",
            alt_labels=["钢筋骨架", "配筋"],
            definition="用于增强混凝土抗拉强度的钢材",
            term_type="Component"
        )
        
        # Formwork
        formwork = Term(
            term_id="con:Formwork",
            pref_label="模板",
            alt_labels=["模板系统", "支撑模板"],
            definition="用于成型混凝土的临时结构",
            term_type="Component"
        )
        
        # Concrete
        concrete = Term(
            term_id="con:Concrete",
            pref_label="混凝土",
            alt_labels=["砼", "水泥混凝土"],
            definition="由水泥、砂、石子、水等材料组成的人工石材",
            term_type="Material"
        )
        
        # GB50204 standard
        gb50204 = Term(
            term_id="con:GB50204",
            pref_label="混凝土结构工程施工质量验收规范",
            alt_labels=["GB50204"],
            definition="混凝土结构工程施工质量的验收标准",
            term_type="Standard"
        )
        
        # Store terms
        self.terms[concrete_pouring.term_id] = concrete_pouring
        self.terms[reinforcement.term_id] = reinforcement
        self.terms[formwork.term_id] = formwork
        self.terms[concrete.term_id] = concrete
        self.terms[gb50204.term_id] = gb50204
        
        logger.info(f"Loaded {len(self.terms)} sample terms")
    
    def get_term(self, term_id: str) -> Optional[Term]:
        """Get term by ID"""
        return self.terms.get(term_id)
    
    def search_terms(self, keyword: str, limit: int = 20) -> List[Term]:
        """Search terms by keyword"""
        keyword = keyword.lower()
        results = []
        
        for term in self.terms.values():
            # Search in pref_label
            if keyword in term.pref_label.lower():
                results.append(term)
                continue
            
            # Search in alt_labels
            for alt_label in term.alt_labels:
                if keyword in alt_label.lower():
                    results.append(term)
                    break
            
            # Search in definition
            if keyword in term.definition.lower():
                results.append(term)
        
        return results[:limit]
    
    def get_related_components(self, term_id: str) -> List[Component]:
        """Get components required by a term"""
        components = []
        
        # Mock data: concrete pouring requires reinforcement and formwork
        if term_id == "con-skos:ConcretePouring":
            components.append(Component(
                component_id="con:Reinforcement",
                component_name="钢筋",
                component_type="Component"
            ))
            components.append(Component(
                component_id="con:Formwork",
                component_name="模板",
                component_type="Component"
            ))
        
        return components
    
    def get_related_materials(self, term_id: str) -> List[Material]:
        """Get materials required by a term"""
        materials = []
        
        # Mock data: concrete pouring requires concrete
        if term_id == "con-skos:ConcretePouring":
            materials.append(Material(
                material_id="con:Concrete",
                material_name="混凝土",
                material_type="Material"
            ))
        
        return materials
    
    def get_related_standards(self, term_id: str) -> List[Standard]:
        """Get standards followed by a term"""
        standards = []
        
        # Mock data: concrete pouring follows GB50204
        if term_id == "con-skos:ConcretePouring":
            standards.append(Standard(
                standard_id="con:GB50204",
                standard_name="混凝土结构工程施工质量验收规范",
                standard_number="GB50204"
            ))
        
        return standards


class TermQueryMCP:
    """Term query MCP tool prototype"""
    
    name = "term_query"
    description = "Query construction terminology, hierarchies, and relationships"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize term query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, term_id: str = None,
                     keyword: str = None, relation_type: str = None,
                     max_depth: int = 3, limit: int = 20) -> Dict:
        """Execute term query"""
        try:
            # Convert query type
            query_type_enum = QueryType(query_type)
            
            # Route to appropriate query method
            if query_type_enum == QueryType.TERM_DETAIL:
                if not term_id:
                    raise InputValidationError("term_detail query requires term_id parameter")
                result = await self._query_term_detail(term_id)
                
            elif query_type_enum == QueryType.HIERARCHY:
                if not term_id:
                    raise InputValidationError("hierarchy query requires term_id parameter")
                result = await self._query_hierarchy(term_id, max_depth)
                
            elif query_type_enum == QueryType.RELATED:
                if not term_id or not relation_type:
                    raise InputValidationError("related query requires term_id and relation_type parameters")
                result = await self._query_related_terms(term_id, relation_type)
                
            elif query_type_enum == QueryType.SEARCH:
                if not keyword:
                    raise InputValidationError("search query requires keyword parameter")
                result = await self._search_terms(keyword, limit)
                
            else:
                raise InputValidationError(f"Unsupported query type: {query_type}")
            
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
            logger.error(f"Query failed: {e}")
            return {
                "success": False,
                "error": f"Query failed: {str(e)}"
            }
    
    async def _query_term_detail(self, term_id: str) -> Dict:
        """Query term detail"""
        # Get term from knowledge base
        term = self.kb.get_term(term_id)
        
        if not term:
            return {
                "error": f"Term not found: {term_id}"
            }
        
        # Build result
        result = {
            "term_id": term.term_id,
            "pref_label": term.pref_label,
            "alt_labels": term.alt_labels,
            "definition": term.definition,
            "term_type": term.term_type,
            "broader_terms": [],
            "narrower_terms": [],
            "related_terms": [],
            "required_components": [],
            "required_materials": [],
            "followed_standards": [],
            "required_equipment": []
        }
        
        # Add workflow if available
        if term.work_flow:
            result["work_flow"] = term.work_flow
        
        # Add construction standard if available
        if term.construction_standard:
            result["construction_standard"] = term.construction_standard
        
        # Get related components
        components = self.kb.get_related_components(term_id)
        for comp in components:
            result["required_components"].append({
                "component_id": comp.component_id,
                "component_name": comp.component_name,
                "component_type": comp.component_type
            })
        
        # Get related materials
        materials = self.kb.get_related_materials(term_id)
        for mat in materials:
            result["required_materials"].append({
                "material_id": mat.material_id,
                "material_name": mat.material_name,
                "material_type": mat.material_type
            })
        
        # Get related standards
        standards = self.kb.get_related_standards(term_id)
        for std in standards:
            result["followed_standards"].append({
                "standard_id": std.standard_id,
                "standard_name": std.standard_name,
                "standard_number": std.standard_number
            })
        
        logger.info(f"Retrieved term detail: {term_id}")
        return result
    
    async def _query_hierarchy(self, term_id: str, max_depth: int) -> Dict:
        """Query term hierarchy"""
        # Get term from knowledge base
        term = self.kb.get_term(term_id)
        
        if not term:
            return {
                "error": f"Term not found: {term_id}"
            }
        
        # Build result
        result = {
            "term_id": term_id,
            "pref_label": term.pref_label,
            "max_depth": max_depth,
            "broader_terms": [],
            "narrower_terms": []
        }
        
        # For prototype, just return empty lists
        # In full implementation, this would recursively query
        
        logger.info(f"Retrieved term hierarchy: {term_id} (depth: {max_depth})")
        return result
    
    async def _query_related_terms(self, term_id: str, relation_type: str) -> Dict:
        """Query related terms by relation type"""
        # Convert relation type
        relation_enum = RelationType(relation_type)
        
        # Build result
        result = {
            "term_id": term_id,
            "relation_type": relation_type,
            "related_terms": []
        }
        
        # Route based on relation type
        if relation_enum == RelationType.REQUIRES_COMPONENT:
            components = self.kb.get_related_components(term_id)
            for comp in components:
                result["related_terms"].append({
                    "id": comp.component_id,
                    "name": comp.component_name,
                    "type": comp.component_type
                })
        
        elif relation_enum == RelationType.REQUIRES_MATERIAL:
            materials = self.kb.get_related_materials(term_id)
            for mat in materials:
                result["related_terms"].append({
                    "id": mat.material_id,
                    "name": mat.material_name,
                    "type": mat.material_type
                })
        
        elif relation_enum == RelationType.FOLLOWS_STANDARD:
            standards = self.kb.get_related_standards(term_id)
            for std in standards:
                term_data = {
                    "id": std.standard_id,
                    "name": std.standard_name,
                    "type": "Standard"
                }
                if std.standard_number:
                    term_data["standard_number"] = std.standard_number
                result["related_terms"].append(term_data)
        
        logger.info(f"Retrieved related terms: {term_id} ({relation_type})")
        return result
    
    async def _search_terms(self, keyword: str, limit: int) -> Dict:
        """Search terms by keyword"""
        # Search terms in knowledge base
        terms = self.kb.search_terms(keyword, limit)
        
        # Build result
        result = {
            "keyword": keyword,
            "limit": limit,
            "total": len(terms),
            "terms": []
        }
        
        # Format terms
        for term in terms:
            result["terms"].append({
                "term_id": term.term_id,
                "pref_label": term.pref_label,
                "alt_labels": term.alt_labels,
                "definition": term.definition,
                "term_type": term.term_type
            })
        
        logger.info(f"Searched terms: {keyword} (found: {len(terms)})")
        return result


# Test function
async def test_term_query_mcp():
    """Test term query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = TermQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Term Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Query term detail
    print("\n[Test 1] Query term detail: con-skos:ConcretePouring")
    result1 = await mcp.execute(
        query_type="term_detail",
        term_id="con-skos:ConcretePouring"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        print(f"Pref Label: {result1['data']['pref_label']}")
        print(f"Definition: {result1['data']['definition']}")
        print(f"Required Components: {[c['component_name'] for c in result1['data']['required_components']]}")
        print(f"Required Materials: {[m['material_name'] for m in result1['data']['required_materials']]}")
        print(f"Followed Standards: {[s['standard_name'] for s in result1['data']['followed_standards']]}")
    
    # Test 2: Search terms
    print("\n[Test 2] Search terms: 混凝土")
    result2 = await mcp.execute(
        query_type="search",
        keyword="混凝土",
        limit=5
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        print(f"Total: {result2['data']['total']}")
        for term in result2['data']['terms']:
            print(f"  - {term['pref_label']} ({term['term_type']})")
    
    # Test 3: Query related components
    print("\n[Test 3] Query related components: con-skos:ConcretePouring")
    result3 = await mcp.execute(
        query_type="related",
        term_id="con-skos:ConcretePouring",
        relation_type="requiresComponent"
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        for term in result3['data']['related_terms']:
            print(f"  - {term['name']} ({term['type']})")
    
    # Test 4: Query related materials
    print("\n[Test 4] Query related materials: con-skos:ConcretePouring")
    result4 = await mcp.execute(
        query_type="related",
        term_id="con-skos:ConcretePouring",
        relation_type="requiresMaterial"
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        for term in result4['data']['related_terms']:
            print(f"  - {term['name']} ({term['type']})")
    
    # Test 5: Query followed standards
    print("\n[Test 5] Query followed standards: con-skos:ConcretePouring")
    result5 = await mcp.execute(
        query_type="related",
        term_id="con-skos:ConcretePouring",
        relation_type="followsStandard"
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        for term in result5['data']['related_terms']:
            print(f"  - {term['name']} ({term['standard_number']})")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_term_query_mcp())
