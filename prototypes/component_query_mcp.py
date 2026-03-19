"""
Construction Knowledge Base - Component Query MCP Tool (Prototype)

This is a prototype implementation of component query MCP tool
for Construction Knowledge Base.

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


class ComponentCategory(Enum):
    """Component category enumeration"""
    STRUCTURAL = "structural"
    BUILDING_ENVELOPE = "building_envelope"
    INTERIOR = "interior"
    MEP = "mep"


@dataclass
class Component:
    """Component data model"""
    component_id: str
    component_name: str
    component_type: str
    category: str
    description: str
    related_processes: List[str]
    related_materials: List[str]
    related_standards: List[str]


@dataclass
class QueryResult:
    """Query result data model"""
    total_results: int
    results: List[Dict]
    query: str


class InputValidationError(Exception):
    """Input validation error"""
    pass


class MockKnowledgeBase:
    """Mock knowledge base for prototype testing"""
    
    def __init__(self):
        """Initialize mock knowledge base with sample components"""
        self.components = {}
        self._load_sample_components()
    
    def _load_sample_components(self):
        """Load sample components"""
        # Structural components
        component1 = Component(
            component_id="con:Beam",
            component_name="梁",
            component_type="Structural",
            category="structural",
            description="承受荷载并传递给柱或墙的水平承重构件",
            related_processes=["钢筋绑扎", "模板支设", "混凝土浇筑"],
            related_materials=["C30混凝土", "钢筋", "水泥"],
            related_standards=["GB50204", "GB50010"]
        )
        
        component2 = Component(
            component_id="con:Column",
            component_name="柱",
            component_type="Structural",
            category="structural",
            description="承受竖向荷载的垂直承重构件",
            related_processes=["钢筋绑扎", "模板支设", "混凝土浇筑"],
            related_materials=["C30混凝土", "钢筋", "水泥"],
            related_standards=["GB50204", "GB50010"]
        )
        
        component3 = Component(
            component_id="con:Slab",
            component_name="楼板",
            component_type="Structural",
            category="structural",
            description="楼层的水平承重构件，承受楼层荷载",
            related_processes=["钢筋绑扎", "模板支设", "混凝土浇筑"],
            related_materials=["C30混凝土", "钢筋", "水泥"],
            related_standards=["GB50204", "GB50010"]
        )
        
        # Building envelope components
        component4 = Component(
            component_id="con:Wall",
            component_name="墙",
            component_type="BuildingEnvelope",
            category="building_envelope",
            description="围护结构，承受荷载或分隔空间",
            related_processes=["砌筑工程", "抹灰工程"],
            related_materials=["砖", "砂浆", "混凝土"],
            related_standards=["GB50203", "GB50204"]
        )
        
        component5 = Component(
            component_id="con:Door",
            component_name="门",
            component_type="BuildingEnvelope",
            category="building_envelope",
            description="用于通行和通风的开口部构件",
            related_processes=["门窗安装", "装饰装修"],
            related_materials=["木材", "铝合金", "五金件"],
            related_standards=["GB50210", "GB50327"]
        )
        
        component6 = Component(
            component_id="con:Window",
            component_name="窗",
            component_type="BuildingEnvelope",
            category="building_envelope",
            description="用于采光和通风的开口部构件",
            related_processes=["门窗安装", "装饰装修"],
            related_materials=["铝合金", "玻璃", "密封胶"],
            related_standards=["GB50210", "GB50327"]
        )
        
        # Interior components
        component7 = Component(
            component_id="con:Ceiling",
            component_name="吊顶",
            component_type="Interior",
            category="interior",
            description="室内顶棚装饰结构",
            related_processes=["吊顶安装", "装饰装修"],
            related_materials=["石膏板", "龙骨", "吊杆"],
            related_standards=["GB50210", "GB50327"]
        )
        
        component8 = Component(
            component_id="con:Flooring",
            component_name="地面",
            component_type="Interior",
            category="interior",
            description="室内地面装饰层",
            related_processes=["地面铺设", "装饰装修"],
            related_materials=["地砖", "木地板", "水泥"],
            related_standards=["GB50209", "GB50327"]
        )
        
        # MEP components
        component9 = Component(
            component_id="con:Pipe",
            component_name="管道",
            component_type="MEP",
            category="mep",
            description="输送流体的管状构件",
            related_processes=["管道安装", "机电安装"],
            related_materials=["钢管", "塑料管", "管件"],
            related_standards=["GB50242", "GB50303"]
        )
        
        component10 = Component(
            component_id="con:Electrical",
            component_name="电气设备",
            component_type="MEP",
            category="mep",
            description="电力系统的设备和线路",
            related_processes=["电气安装", "机电安装"],
            related_materials=["电缆", "开关", "插座"],
            related_standards=["GB50303", "GB50150"]
        )
        
        self.components[component1.component_id] = component1
        self.components[component2.component_id] = component2
        self.components[component3.component_id] = component3
        self.components[component4.component_id] = component4
        self.components[component5.component_id] = component5
        self.components[component6.component_id] = component6
        self.components[component7.component_id] = component7
        self.components[component8.component_id] = component8
        self.components[component9.component_id] = component9
        self.components[component10.component_id] = component10
        
        logger.info(f"Loaded {len(self.components)} sample components")
    
    def get_component(self, component_id: str) -> Optional[Component]:
        """Get component by ID"""
        return self.components.get(component_id)
    
    def search_components(self, keyword: str, limit: int = 20) -> List[Component]:
        """Search components by keyword"""
        results = []
        
        keyword_lower = keyword.lower()
        for component in self.components.values():
            if (keyword_lower in component.component_name.lower() or
                keyword_lower in component.description.lower() or
                keyword_lower in component.component_type.lower()):
                results.append(component)
        
        return results[:limit]
    
    def get_components_by_category(self, category: str, limit: int = 20) -> List[Component]:
        """Get components by category"""
        results = []
        
        for component in self.components.values():
            if component.category == category:
                results.append(component)
        
        return results[:limit]


class ComponentQueryMCP:
    """Component query MCP tool prototype"""
    
    name = "component_query"
    description = "Query construction components"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize component query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, component_id: str = None,
                     keyword: str = None, category: str = None,
                     limit: int = 20) -> Dict:
        """Execute component query"""
        try:
            # Route to appropriate query method
            if query_type == "get_component":
                if not component_id:
                    raise InputValidationError("get_component query requires component_id parameter")
                result = await self._get_component(component_id)
                
            elif query_type == "search_components":
                if not keyword:
                    raise InputValidationError("search_components query requires keyword parameter")
                result = await self._search_components(keyword, limit)
                
            elif query_type == "list_by_category":
                if not category:
                    raise InputValidationError("list_by_category query requires category parameter")
                result = await self._list_by_category(category, limit)
                
            elif query_type == "get_related_processes":
                if not component_id:
                    raise InputValidationError("get_related_processes query requires component_id parameter")
                result = await self._get_related_processes(component_id)
                
            elif query_type == "get_related_materials":
                if not component_id:
                    raise InputValidationError("get_related_materials query requires component_id parameter")
                result = await self._get_related_materials(component_id)
                
            elif query_type == "get_related_standards":
                if not component_id:
                    raise InputValidationError("get_related_standards query requires component_id parameter")
                result = await self._get_related_standards(component_id)
                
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
            logger.error(f"Component query failed: {e}")
            return {
                "success": False,
                "error": f"Component query failed: {str(e)}"
            }
    
    async def _get_component(self, component_id: str) -> Dict:
        """Get component by ID"""
        # Get component
        component = self.kb.get_component(component_id)
        
        if not component:
            return {
                "error": f"Component not found: {component_id}"
            }
        
        # Build result
        result = {
            "component_id": component.component_id,
            "component_name": component.component_name,
            "component_type": component.component_type,
            "category": component.category,
            "description": component.description,
            "related_processes": component.related_processes,
            "related_materials": component.related_materials,
            "related_standards": component.related_standards,
            "total_related_processes": len(component.related_processes),
            "total_related_materials": len(component.related_materials),
            "total_related_standards": len(component.related_standards)
        }
        
        logger.info(f"Retrieved component: {component_id}")
        return result
    
    async def _search_components(self, keyword: str, limit: int) -> Dict:
        """Search components by keyword"""
        # Search components
        components = self.kb.search_components(keyword, limit)
        
        # Build result
        results = []
        for component in components:
            results.append({
                "component_id": component.component_id,
                "component_name": component.component_name,
                "component_type": component.component_type,
                "category": component.category,
                "description": component.description
            })
        
        result = {
            "keyword": keyword,
            "total_results": len(components),
            "results": results
        }
        
        logger.info(f"Searched components: {keyword} (found: {len(components)})")
        return result
    
    async def _list_by_category(self, category: str, limit: int) -> Dict:
        """List components by category"""
        # Get components by category
        components = self.kb.get_components_by_category(category, limit)
        
        # Build result
        results = []
        for component in components:
            results.append({
                "component_id": component.component_id,
                "component_name": component.component_name,
                "component_type": component.component_type,
                "description": component.description
            })
        
        result = {
            "category": category,
            "total_results": len(components),
            "results": results
        }
        
        logger.info(f"Listed components by category: {category} (found: {len(components)})")
        return result
    
    async def _get_related_processes(self, component_id: str) -> Dict:
        """Get related processes for component"""
        # Get component
        component = self.kb.get_component(component_id)
        
        if not component:
            return {
                "error": f"Component not found: {component_id}"
            }
        
        # Build result
        result = {
            "component_id": component_id,
            "component_name": component.component_name,
            "related_processes": component.related_processes,
            "total_related_processes": len(component.related_processes)
        }
        
        logger.info(f"Retrieved related processes: {component_id}")
        return result
    
    async def _get_related_materials(self, component_id: str) -> Dict:
        """Get related materials for component"""
        # Get component
        component = self.kb.get_component(component_id)
        
        if not component:
            return {
                "error": f"Component not found: {component_id}"
            }
        
        # Build result
        result = {
            "component_id": component_id,
            "component_name": component.component_name,
            "related_materials": component.related_materials,
            "total_related_materials": len(component.related_materials)
        }
        
        logger.info(f"Retrieved related materials: {component_id}")
        return result
    
    async def _get_related_standards(self, component_id: str) -> Dict:
        """Get related standards for component"""
        # Get component
        component = self.kb.get_component(component_id)
        
        if not component:
            return {
                "error": f"Component not found: {component_id}"
            }
        
        # Build result
        result = {
            "component_id": component_id,
            "component_name": component.component_name,
            "related_standards": component.related_standards,
            "total_related_standards": len(component.related_standards)
        }
        
        logger.info(f"Retrieved related standards: {component_id}")
        return result


# Test function
async def test_component_query_mcp():
    """Test component query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = ComponentQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Component Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Get component by ID
    print("\n[Test 1] Get component: Beam")
    result1 = await mcp.execute(
        query_type="get_component",
        component_id="con:Beam"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        data = result1['data']
        print(f"Component: {data['component_name']}")
        print(f"Type: {data['component_type']}")
        print(f"Category: {data['category']}")
        print(f"Description: {data['description'][:50]}...")
        print(f"Related Processes: {data['total_related_processes']}")
        print(f"Related Materials: {data['total_related_materials']}")
        print(f"Related Standards: {data['total_related_standards']}")
    
    # Test 2: Search components
    print("\n[Test 2] Search components: 梁")
    result2 = await mcp.execute(
        query_type="search_components",
        keyword="梁",
        limit=10
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        data = result2['data']
        print(f"Keyword: {data['keyword']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['component_name']} ({item['component_type']})")
    
    # Test 3: List by category
    print("\n[Test 3] List by category: structural")
    result3 = await mcp.execute(
        query_type="list_by_category",
        category="structural",
        limit=10
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        data = result3['data']
        print(f"Category: {data['category']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['component_name']} ({item['component_type']})")
    
    # Test 4: Get related processes
    print("\n[Test 4] Get related processes: Door")
    result4 = await mcp.execute(
        query_type="get_related_processes",
        component_id="con:Door"
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        data = result4['data']
        print(f"Component: {data['component_name']}")
        print(f"Related Processes: {', '.join(data['related_processes'])}")
    
    # Test 5: Get related materials
    print("\n[Test 5] Get related materials: Window")
    result5 = await mcp.execute(
        query_type="get_related_materials",
        component_id="con:Window"
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        data = result5['data']
        print(f"Component: {data['component_name']}")
        print(f"Related Materials: {', '.join(data['related_materials'])}")
    
    # Test 6: Get related standards
    print("\n[Test 6] Get related standards: Wall")
    result6 = await mcp.execute(
        query_type="get_related_standards",
        component_id="con:Wall"
    )
    print(f"Success: {result6['success']}")
    if result6['success']:
        data = result6['data']
        print(f"Component: {data['component_name']}")
        print(f"Related Standards: {', '.join(data['related_standards'])}")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_component_query_mcp())
