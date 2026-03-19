"""
Construction Knowledge Base - Device Query MCP Tool (Prototype)

This is a prototype implementation of device query MCP tool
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


class DeviceCategory(Enum):
    """Device category enumeration"""
    CONSTRUCTION_EQUIPMENT = "construction_equipment"
    MEASUREMENT_INSTRUMENT = "measurement_instrument"
    TESTING_EQUIPMENT = "testing_equipment"
    SAFETY_EQUIPMENT = "safety_equipment"


@dataclass
class Device:
    """Device data model"""
    device_id: str
    device_name: str
    device_type: str
    category: str
    description: str
    specifications: Dict[str, Any]
    related_processes: List[str]
    maintenance_interval: str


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
        """Initialize mock knowledge base with sample devices"""
        self.devices = {}
        self._load_sample_devices()
    
    def _load_sample_devices(self):
        """Load sample devices"""
        # Construction equipment
        device1 = Device(
            device_id="dev:ConcreteMixer",
            device_name="混凝土搅拌机",
            device_type="ConstructionEquipment",
            category="construction_equipment",
            description="用于搅拌混凝土的机械设备",
            specifications={
                "capacity": "500L",
                "power": "15kW",
                "mixing_speed": "30rpm"
            },
            related_processes=["混凝土浇筑", "混凝土搅拌"],
            maintenance_interval="weekly"
        )
        
        device2 = Device(
            device_id="dev:Crane",
            device_name="塔式起重机",
            device_type="ConstructionEquipment",
            category="construction_equipment",
            description="用于垂直和水平运输重物的起重设备",
            specifications={
                "max_load": "10t",
                "max_height": "100m",
                "working_radius": "60m"
            },
            related_processes=["材料运输", "构件吊装"],
            maintenance_interval="monthly"
        )
        
        device3 = Device(
            device_id="dev:Excavator",
            device_name="挖掘机",
            device_type="ConstructionEquipment",
            category="construction_equipment",
            description="用于土方工程挖掘的机械设备",
            specifications={
                "bucket_capacity": "1.2m³",
                "digging_depth": "6m",
                "operating_weight": "20t"
            },
            related_processes=["土方工程", "场地平整"],
            maintenance_interval="monthly"
        )
        
        # Measurement instruments
        device4 = Device(
            device_id="dev:TotalStation",
            device_name="全站仪",
            device_type="MeasurementInstrument",
            category="measurement_instrument",
            description="用于角度和距离测量的精密仪器",
            specifications={
                "accuracy": "2mm",
                "range": "3000m",
                "magnification": "30x"
            },
            related_processes=["测量放样", "变形监测"],
            maintenance_interval="monthly"
        )
        
        device5 = Device(
            device_id="dev:Level",
            device_name="水准仪",
            device_type="MeasurementInstrument",
            category="measurement_instrument",
            description="用于高程测量的光学仪器",
            specifications={
                "accuracy": "1mm/km",
                "range": "100m",
                "magnification": "24x"
            },
            related_processes=["测量放样", "沉降观测"],
            maintenance_interval="monthly"
        )
        
        # Testing equipment
        device6 = Device(
            device_id="dev:CompressiveTestingMachine",
            device_name="压力试验机",
            device_type="TestingEquipment",
            category="testing_equipment",
            description="用于测试混凝土抗压强度的设备",
            specifications={
                "max_load": "2000kN",
                "loading_speed": "2-5kN/s",
                "test_space": "300x300mm"
            },
            related_processes=["强度检测", "质量检测"],
            maintenance_interval="quarterly"
        )
        
        device7 = Device(
            device_id="dev:RebarTestingMachine",
            device_name="钢筋拉伸试验机",
            device_type="TestingEquipment",
            category="testing_equipment",
            description="用于测试钢筋力学性能的设备",
            specifications={
                "max_load": "1000kN",
                "stroke": "200mm",
                "accuracy": "1%"
            },
            related_processes=["材料检测", "质量检测"],
            maintenance_interval="quarterly"
        )
        
        # Safety equipment
        device8 = Device(
            device_id="dev:SafetyHelmet",
            device_name="安全帽",
            device_type="SafetyEquipment",
            category="safety_equipment",
            description="用于保护头部的个人防护用品",
            specifications={
                "material": "ABS",
                "impact_resistance": "4900N",
                "penetration_resistance": "1000N"
            },
            related_processes=["安全施工", "现场管理"],
            maintenance_interval="monthly"
        )
        
        device9 = Device(
            device_id="dev:SafetyBelt",
            device_name="安全带",
            device_type="SafetyEquipment",
            category="safety_equipment",
            description="用于高空作业的坠落防护装备",
            specifications={
                "breaking_strength": "22kN",
                "length": "1.5-2.0m",
                "material": "polyester"
            },
            related_processes=["高空作业", "安全施工"],
            maintenance_interval="monthly"
        )
        
        device10 = Device(
            device_id="dev:GasDetector",
            device_name="气体检测仪",
            device_type="SafetyEquipment",
            category="safety_equipment",
            description="用于检测有害气体浓度的检测设备",
            specifications={
                "detection_range": "0-100%LEL",
                "response_time": "<30s",
                "sensor_type": "catalytic"
            },
            related_processes=["安全检查", "环境监测"],
            maintenance_interval="weekly"
        )
        
        self.devices[device1.device_id] = device1
        self.devices[device2.device_id] = device2
        self.devices[device3.device_id] = device3
        self.devices[device4.device_id] = device4
        self.devices[device5.device_id] = device5
        self.devices[device6.device_id] = device6
        self.devices[device7.device_id] = device7
        self.devices[device8.device_id] = device8
        self.devices[device9.device_id] = device9
        self.devices[device10.device_id] = device10
        
        logger.info(f"Loaded {len(self.devices)} sample devices")
    
    def get_device(self, device_id: str) -> Optional[Device]:
        """Get device by ID"""
        return self.devices.get(device_id)
    
    def search_devices(self, keyword: str, limit: int = 20) -> List[Device]:
        """Search devices by keyword"""
        results = []
        
        keyword_lower = keyword.lower()
        for device in self.devices.values():
            if (keyword_lower in device.device_name.lower() or
                keyword_lower in device.description.lower() or
                keyword_lower in device.device_type.lower()):
                results.append(device)
        
        return results[:limit]
    
    def get_devices_by_category(self, category: str, limit: int = 20) -> List[Device]:
        """Get devices by category"""
        results = []
        
        for device in self.devices.values():
            if device.category == category:
                results.append(device)
        
        return results[:limit]


class DeviceQueryMCP:
    """Device query MCP tool prototype"""
    
    name = "device_query"
    description = "Query construction devices and equipment"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize device query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, device_id: str = None,
                     keyword: str = None, category: str = None,
                     limit: int = 20) -> Dict:
        """Execute device query"""
        try:
            # Route to appropriate query method
            if query_type == "get_device":
                if not device_id:
                    raise InputValidationError("get_device query requires device_id parameter")
                result = await self._get_device(device_id)
                
            elif query_type == "search_devices":
                if not keyword:
                    raise InputValidationError("search_devices query requires keyword parameter")
                result = await self._search_devices(keyword, limit)
                
            elif query_type == "list_by_category":
                if not category:
                    raise InputValidationError("list_by_category query requires category parameter")
                result = await self._list_by_category(category, limit)
                
            elif query_type == "get_related_processes":
                if not device_id:
                    raise InputValidationError("get_related_processes query requires device_id parameter")
                result = await self._get_related_processes(device_id)
                
            elif query_type == "get_specifications":
                if not device_id:
                    raise InputValidationError("get_specifications query requires device_id parameter")
                result = await self._get_specifications(device_id)
                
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
            logger.error(f"Device query failed: {e}")
            return {
                "success": False,
                "error": f"Device query failed: {str(e)}"
            }
    
    async def _get_device(self, device_id: str) -> Dict:
        """Get device by ID"""
        # Get device
        device = self.kb.get_device(device_id)
        
        if not device:
            return {
                "error": f"Device not found: {device_id}"
            }
        
        # Build result
        result = {
            "device_id": device.device_id,
            "device_name": device.device_name,
            "device_type": device.device_type,
            "category": device.category,
            "description": device.description,
            "specifications": device.specifications,
            "related_processes": device.related_processes,
            "maintenance_interval": device.maintenance_interval,
            "total_related_processes": len(device.related_processes)
        }
        
        logger.info(f"Retrieved device: {device_id}")
        return result
    
    async def _search_devices(self, keyword: str, limit: int) -> Dict:
        """Search devices by keyword"""
        # Search devices
        devices = self.kb.search_devices(keyword, limit)
        
        # Build result
        results = []
        for device in devices:
            results.append({
                "device_id": device.device_id,
                "device_name": device.device_name,
                "device_type": device.device_type,
                "category": device.category,
                "description": device.description
            })
        
        result = {
            "keyword": keyword,
            "total_results": len(devices),
            "results": results
        }
        
        logger.info(f"Searched devices: {keyword} (found: {len(devices)})")
        return result
    
    async def _list_by_category(self, category: str, limit: int) -> Dict:
        """List devices by category"""
        # Get devices by category
        devices = self.kb.get_devices_by_category(category, limit)
        
        # Build result
        results = []
        for device in devices:
            results.append({
                "device_id": device.device_id,
                "device_name": device.device_name,
                "device_type": device.device_type,
                "description": device.description
            })
        
        result = {
            "category": category,
            "total_results": len(devices),
            "results": results
        }
        
        logger.info(f"Listed devices by category: {category} (found: {len(devices)})")
        return result
    
    async def _get_related_processes(self, device_id: str) -> Dict:
        """Get related processes for device"""
        # Get device
        device = self.kb.get_device(device_id)
        
        if not device:
            return {
                "error": f"Device not found: {device_id}"
            }
        
        # Build result
        result = {
            "device_id": device_id,
            "device_name": device.device_name,
            "related_processes": device.related_processes,
            "total_related_processes": len(device.related_processes)
        }
        
        logger.info(f"Retrieved related processes: {device_id}")
        return result
    
    async def _get_specifications(self, device_id: str) -> Dict:
        """Get specifications for device"""
        # Get device
        device = self.kb.get_device(device_id)
        
        if not device:
            return {
                "error": f"Device not found: {device_id}"
            }
        
        # Build result
        result = {
            "device_id": device_id,
            "device_name": device.device_name,
            "specifications": device.specifications,
            "maintenance_interval": device.maintenance_interval
        }
        
        logger.info(f"Retrieved specifications: {device_id}")
        return result


# Test function
async def test_device_query_mcp():
    """Test device query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = DeviceQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Device Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Get device by ID
    print("\n[Test 1] Get device: ConcreteMixer")
    result1 = await mcp.execute(
        query_type="get_device",
        device_id="dev:ConcreteMixer"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        data = result1['data']
        print(f"Device: {data['device_name']}")
        print(f"Type: {data['device_type']}")
        print(f"Category: {data['category']}")
        print(f"Description: {data['description'][:50]}...")
        print(f"Related Processes: {data['total_related_processes']}")
        print(f"Maintenance: {data['maintenance_interval']}")
    
    # Test 2: Search devices
    print("\n[Test 2] Search devices: 混凝土")
    result2 = await mcp.execute(
        query_type="search_devices",
        keyword="混凝土",
        limit=10
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        data = result2['data']
        print(f"Keyword: {data['keyword']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['device_name']} ({item['device_type']})")
    
    # Test 3: List by category
    print("\n[Test 3] List by category: measurement_instrument")
    result3 = await mcp.execute(
        query_type="list_by_category",
        category="measurement_instrument",
        limit=10
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        data = result3['data']
        print(f"Category: {data['category']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['device_name']} ({item['device_type']})")
    
    # Test 4: Get related processes
    print("\n[Test 4] Get related processes: Crane")
    result4 = await mcp.execute(
        query_type="get_related_processes",
        device_id="dev:Crane"
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        data = result4['data']
        print(f"Device: {data['device_name']}")
        print(f"Related Processes: {', '.join(data['related_processes'])}")
    
    # Test 5: Get specifications
    print("\n[Test 5] Get specifications: TotalStation")
    result5 = await mcp.execute(
        query_type="get_specifications",
        device_id="dev:TotalStation"
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        data = result5['data']
        print(f"Device: {data['device_name']}")
        print(f"Specifications:")
        for key, value in data['specifications'].items():
            print(f"  {key}: {value}")
        print(f"Maintenance: {data['maintenance_interval']}")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_device_query_mcp())
