"""
Construction Knowledge Base - Material Query MCP Tool (Prototype)

This is a prototype implementation of material query MCP tool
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


class QueryType(Enum):
    """Query type enumeration"""
    MATERIAL_DETAIL = "material_detail"
    MATERIAL_SEARCH = "material_search"
    MATERIAL_BY_TYPE = "material_by_type"
    MATERIAL_BY_PROPERTY = "material_by_property"


class MaterialType(Enum):
    """Material type enumeration"""
    CONCRETE = "concrete"
    STEEL = "steel"
    WOOD = "wood"
    BRICK = "brick"
    GLASS = "glass"
    COATING = "coating"
    INSULATION = "insulation"
    WATERPROOF = "waterproof"


@dataclass
class Material:
    """Material data model"""
    material_id: str
    material_name: str
    material_type: str
    description: str
    properties: Optional[Dict[str, Any]] = None
    standards: Optional[List[str]] = None
    applications: Optional[List[str]] = None


@dataclass
class Property:
    """Property data model"""
    property_name: str
    property_value: str
    unit: Optional[str] = None


class InputValidationError(Exception):
    """Input validation error"""
    pass


class MockKnowledgeBase:
    """Mock knowledge base for prototype testing"""
    
    def __init__(self):
        """Initialize mock knowledge base with sample materials"""
        self.materials = {}
        self._load_sample_materials()
    
    def _load_sample_materials(self):
        """Load sample materials"""
        # C30 Concrete
        c30_concrete = Material(
            material_id="mat:C30_Concrete",
            material_name="C30混凝土",
            material_type="concrete",
            description="强度等级为C30的混凝土，适用于一般钢筋混凝土结构",
            properties={
                "compressive_strength": "30",
                "unit": "MPa",
                "density": "2400",
                "water_cement_ratio": "0.55"
            },
            standards=["GB/T 50081", "GB 50204"],
            applications=["梁板柱结构", "基础", "楼板"]
        )
        
        # C40 Concrete
        c40_concrete = Material(
            material_id="mat:C40_Concrete",
            material_name="C40混凝土",
            material_type="concrete",
            description="强度等级为C40的混凝土，适用于重要钢筋混凝土结构",
            properties={
                "compressive_strength": "40",
                "unit": "MPa",
                "density": "2450",
                "water_cement_ratio": "0.50"
            },
            standards=["GB/T 50081", "GB 50204"],
            applications=["重要结构", "梁板柱", "大跨度结构"]
        )
        
        # HRB400 Steel
        hrb400_steel = Material(
            material_id="mat:HRB400_Steel",
            material_name="HRB400钢筋",
            material_type="steel",
            description="屈服强度标准值为400MPa的热轧带肋钢筋",
            properties={
                "yield_strength": "400",
                "unit": "MPa",
                "tensile_strength": "540",
                "elongation": "16%"
            },
            standards=["GB/T 1499.2", "GB 50204"],
            applications=["钢筋混凝土", "预应力混凝土", "抗震结构"]
        )
        
        # HRB500 Steel
        hrb500_steel = Material(
            material_id="mat:HRB500_Steel",
            material_name="HRB500钢筋",
            material_type="steel",
            description="屈服强度标准值为500MPa的热轧带肋钢筋",
            properties={
                "yield_strength": "500",
                "unit": "MPa",
                "tensile_strength": "630",
                "elongation": "15%"
            },
            standards=["GB/T 1499.2", "GB 50204"],
            applications=["高强度结构", "大跨度结构", "重要构件"]
        )
        
        # Red Brick
        red_brick = Material(
            material_id="mat:Red_Brick",
            material_name="红砖",
            material_type="brick",
            description="以粘土为主要原料，经烧结而成的砌筑材料",
            properties={
                "compressive_strength": "10-15",
                "unit": "MPa",
                "density": "1800",
                "water_absorption": "12%"
            },
            standards=["GB/T 5101", "GB 50203"],
            applications=["砌体结构", "围墙", "隔墙"]
        )
        
        # Hollow Brick
        hollow_brick = Material(
            material_id="mat:Hollow_Brick",
            material_name="空心砖",
            material_type="brick",
            description="内部有空洞的砌筑材料，重量轻、保温隔热性能好",
            properties={
                "compressive_strength": "5-10",
                "unit": "MPa",
                "density": "1200",
                "void_ratio": "35%"
            },
            standards=["GB/T 13544", "GB 50203"],
            applications=["非承重墙", "隔墙", "填充墙"]
        )
        
        # Float Glass
        float_glass = Material(
            material_id="mat:Float_Glass",
            material_name="浮法玻璃",
            material_type="glass",
            description="采用浮法工艺生产的平板玻璃，表面平整、光学性能好",
            properties={
                "thickness": "3-19",
                "unit": "mm",
                "transmittance": "89%",
                "hardness": "Mohs 6"
            },
            standards=["GB 11614", "JG/T 113"],
            applications=["建筑门窗", "幕墙", "隔断"]
        )
        
        # Waterproof Coating
        waterproof_coating = Material(
            material_id="mat:Waterproof_Coating",
            material_name="防水涂料",
            material_type="waterproof",
            description="用于建筑防水工程的涂料，具有良好的防水性能",
            properties={
                "solid_content": "65%",
                "film_thickness": "1.5-2.0",
                "unit": "mm",
                "tensile_strength": "1.5",
                "unit2": "MPa"
            },
            standards=["GB/T 23445", "GB 50345"],
            applications=["屋面防水", "卫生间防水", "地下室防水"]
        )
        
        # Store materials
        self.materials[c30_concrete.material_id] = c30_concrete
        self.materials[c40_concrete.material_id] = c40_concrete
        self.materials[hrb400_steel.material_id] = hrb400_steel
        self.materials[hrb500_steel.material_id] = hrb500_steel
        self.materials[red_brick.material_id] = red_brick
        self.materials[hollow_brick.material_id] = hollow_brick
        self.materials[float_glass.material_id] = float_glass
        self.materials[waterproof_coating.material_id] = waterproof_coating
        
        logger.info(f"Loaded {len(self.materials)} sample materials")
    
    def get_material(self, material_id: str) -> Optional[Material]:
        """Get material by ID"""
        return self.materials.get(material_id)
    
    def search_materials(self, keyword: str, limit: int = 20) -> List[Material]:
        """Search materials by keyword"""
        keyword = keyword.lower()
        results = []
        
        for material in self.materials.values():
            # Search in material name
            if keyword in material.material_name.lower():
                results.append(material)
                continue
            
            # Search in description
            if keyword in material.description.lower():
                results.append(material)
                continue
            
            # Search in applications
            if material.applications:
                for app in material.applications:
                    if keyword in app.lower():
                        results.append(material)
                        break
        
        return results[:limit]
    
    def get_materials_by_type(self, material_type: str, limit: int = 20) -> List[Material]:
        """Get materials by type"""
        results = []
        
        for material in self.materials.values():
            if material.material_type == material_type:
                results.append(material)
        
        return results[:limit]
    
    def get_materials_by_property(self, property_name: str, property_value: str,
                                   limit: int = 20) -> List[Material]:
        """Get materials by property"""
        results = []
        
        for material in self.materials.values():
            if material.properties:
                # Check if property matches
                if property_name in material.properties:
                    value = str(material.properties[property_name])
                    if property_value.lower() in value.lower():
                        results.append(material)
        
        return results[:limit]


class MaterialQueryMCP:
    """Material query MCP tool prototype"""
    
    name = "material_query"
    description = "Query construction materials, properties, and applications"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize material query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, material_id: str = None,
                     keyword: str = None, material_type: str = None,
                     property_name: str = None, property_value: str = None,
                     limit: int = 20) -> Dict:
        """Execute material query"""
        try:
            # Convert query type
            query_type_enum = QueryType(query_type)
            
            # Route to appropriate query method
            if query_type_enum == QueryType.MATERIAL_DETAIL:
                if not material_id:
                    raise InputValidationError("material_detail query requires material_id parameter")
                result = await self._query_material_detail(material_id)
                
            elif query_type_enum == QueryType.MATERIAL_SEARCH:
                if not keyword:
                    raise InputValidationError("material_search query requires keyword parameter")
                result = await self._search_materials(keyword, limit)
                
            elif query_type_enum == QueryType.MATERIAL_BY_TYPE:
                if not material_type:
                    raise InputValidationError("material_by_type query requires material_type parameter")
                result = await self._query_materials_by_type(material_type, limit)
                
            elif query_type_enum == QueryType.MATERIAL_BY_PROPERTY:
                if not property_name or not property_value:
                    raise InputValidationError("material_by_property query requires property_name and property_value parameters")
                result = await self._query_materials_by_property(property_name, property_value, limit)
                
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
    
    async def _query_material_detail(self, material_id: str) -> Dict:
        """Query material detail"""
        # Get material from knowledge base
        material = self.kb.get_material(material_id)
        
        if not material:
            return {
                "error": f"Material not found: {material_id}"
            }
        
        # Build result
        result = {
            "material_id": material.material_id,
            "material_name": material.material_name,
            "material_type": material.material_type,
            "description": material.description,
            "properties": material.properties if material.properties else {},
            "standards": material.standards if material.standards else [],
            "applications": material.applications if material.applications else []
        }
        
        logger.info(f"Retrieved material detail: {material_id}")
        return result
    
    async def _search_materials(self, keyword: str, limit: int) -> Dict:
        """Search materials by keyword"""
        # Search materials in knowledge base
        materials = self.kb.search_materials(keyword, limit)
        
        # Build result
        result = {
            "keyword": keyword,
            "limit": limit,
            "total": len(materials),
            "materials": []
        }
        
        # Format materials
        for material in materials:
            result["materials"].append({
                "material_id": material.material_id,
                "material_name": material.material_name,
                "material_type": material.material_type,
                "description": material.description
            })
        
        logger.info(f"Searched materials: {keyword} (found: {len(materials)})")
        return result
    
    async def _query_materials_by_type(self, material_type: str, limit: int) -> Dict:
        """Query materials by type"""
        # Get materials by type
        materials = self.kb.get_materials_by_type(material_type, limit)
        
        # Build result
        result = {
            "material_type": material_type,
            "limit": limit,
            "total": len(materials),
            "materials": []
        }
        
        # Format materials
        for material in materials:
            result["materials"].append({
                "material_id": material.material_id,
                "material_name": material.material_name,
                "description": material.description
            })
        
        logger.info(f"Queried materials by type: {material_type} (found: {len(materials)})")
        return result
    
    async def _query_materials_by_property(self, property_name: str,
                                          property_value: str, limit: int) -> Dict:
        """Query materials by property"""
        # Get materials by property
        materials = self.kb.get_materials_by_property(property_name, property_value, limit)
        
        # Build result
        result = {
            "property_name": property_name,
            "property_value": property_value,
            "limit": limit,
            "total": len(materials),
            "materials": []
        }
        
        # Format materials
        for material in materials:
            result["materials"].append({
                "material_id": material.material_id,
                "material_name": material.material_name,
                "material_type": material.material_type,
                "property_value": material.properties.get(property_name, "")
            })
        
        logger.info(f"Queried materials by property: {property_name}={property_value} (found: {len(materials)})")
        return result


# Test function
async def test_material_query_mcp():
    """Test material query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = MaterialQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Material Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Query material detail
    print("\n[Test 1] Query material detail: mat:C30_Concrete")
    result1 = await mcp.execute(
        query_type="material_detail",
        material_id="mat:C30_Concrete"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        print(f"Material Name: {result1['data']['material_name']}")
        print(f"Material Type: {result1['data']['material_type']}")
        print(f"Description: {result1['data']['description']}")
        print(f"Properties: {result1['data']['properties']}")
        print(f"Standards: {result1['data']['standards']}")
        print(f"Applications: {result1['data']['applications']}")
    
    # Test 2: Search materials
    print("\n[Test 2] Search materials: 混凝土")
    result2 = await mcp.execute(
        query_type="material_search",
        keyword="混凝土",
        limit=10
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        print(f"Total: {result2['data']['total']}")
        for mat in result2['data']['materials']:
            print(f"  - {mat['material_name']} ({mat['material_type']})")
    
    # Test 3: Query materials by type
    print("\n[Test 3] Query materials by type: steel")
    result3 = await mcp.execute(
        query_type="material_by_type",
        material_type="steel",
        limit=10
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        print(f"Total: {result3['data']['total']}")
        for mat in result3['data']['materials']:
            print(f"  - {mat['material_name']}")
    
    # Test 4: Query materials by property
    print("\n[Test 4] Query materials by property: compressive_strength=40")
    result4 = await mcp.execute(
        query_type="material_by_property",
        property_name="compressive_strength",
        property_value="40",
        limit=10
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        print(f"Total: {result4['data']['total']}")
        for mat in result4['data']['materials']:
            print(f"  - {mat['material_name']} (strength: {mat['property_value']} MPa)")
    
    # Test 5: Search materials for application
    print("\n[Test 5] Search materials for application: 钢筋混凝土")
    result5 = await mcp.execute(
        query_type="material_search",
        keyword="钢筋混凝土",
        limit=10
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        print(f"Total: {result5['data']['total']}")
        for mat in result5['data']['materials']:
            print(f"  - {mat['material_name']} - {mat['description'][:30]}...")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_material_query_mcp())
