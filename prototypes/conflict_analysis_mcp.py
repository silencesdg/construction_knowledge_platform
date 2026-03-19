"""
Construction Knowledge Base - Conflict Analysis MCP Tool (Prototype)

This is a prototype implementation of conflict analysis MCP tool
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


class ConflictType(Enum):
    """Conflict type enumeration"""
    STANDARD_CONFLICT = "standard_conflict"
    MATERIAL_CONFLICT = "material_conflict"
    PROCESS_CONFLICT = "process_conflict"
    SEQUENCE_CONFLICT = "sequence_conflict"
    COMPREHENSIVE = "comprehensive"


@dataclass
class Conflict:
    """Conflict data model"""
    conflict_id: str
    conflict_type: str
    conflict_source: str
    conflict_target: str
    description: str
    severity: str
    recommendation: str


@dataclass
class Process:
    """Process data model"""
    process_id: str
    process_name: str
    sequence: int
    required_standards: List[str]
    required_materials: List[str]


@dataclass
class Standard:
    """Standard data model"""
    standard_id: str
    standard_name: str
    standard_number: str
    conflict_standards: List[str]


@dataclass
class Material:
    """Material data model"""
    material_id: str
    material_name: str
    material_type: str
    compatible_processes: List[str]


class InputValidationError(Exception):
    """Input validation error"""
    pass


class MockKnowledgeBase:
    """Mock knowledge base for prototype testing"""
    
    def __init__(self):
        """Initialize mock knowledge base with sample data"""
        self.processes = {}
        self.standards = {}
        self.materials = {}
        self._load_sample_data()
    
    def _load_sample_data(self):
        """Load sample data"""
        # Define standards
        gb50204 = Standard(
            standard_id="std:GB50204",
            standard_name="混凝土结构工程施工质量验收规范",
            standard_number="GB50204-2015",
            conflict_standards=[]
        )
        
        gb50010 = Standard(
            standard_id="std:GB50010",
            standard_name="混凝土结构设计规范",
            standard_number="GB50010-2010",
            conflict_standards=["std:JGJ369"]
        )
        
        jgj369 = Standard(
            standard_id="std:JGJ369",
            standard_name="混凝土结构工程施工规范",
            standard_number="JGJ369-2016",
            conflict_standards=["std:GB50010"]
        )
        
        self.standards[gb50204.standard_id] = gb50204
        self.standards[gb50010.standard_id] = gb50010
        self.standards[jgj369.standard_id] = jgj369
        
        # Define materials
        c30_concrete = Material(
            material_id="mat:C30_Concrete",
            material_name="C30混凝土",
            material_type="concrete",
            compatible_processes=[
                "con-skos:ConcretePouring",
                "con-skos:ConcreteCuring"
            ]
        )
        
        c50_concrete = Material(
            material_id="mat:C50_Concrete",
            material_name="C50混凝土",
            material_type="concrete",
            compatible_processes=[
                "con-skos:ConcretePouring",
                "con-skos:ConcreteCuring"
            ]
        )
        
        self.materials[c30_concrete.material_id] = c30_concrete
        self.materials[c50_concrete.material_id] = c50_concrete
        
        # Define processes
        process1 = Process(
            process_id="con-skos:Survey",
            process_name="测量放样",
            sequence=1,
            required_standards=["std:GB50026"],
            required_materials=[]
        )
        
        process2 = Process(
            process_id="con-skos:ReinforcementBinding",
            process_name="钢筋绑扎",
            sequence=2,
            required_standards=["std:GB50204", "std:GB50010"],
            required_materials=["mat:Steel"]
        )
        
        process3 = Process(
            process_id="con-skos:FormworkInstallation",
            process_name="模板支设",
            sequence=3,
            required_standards=["std:GB50204"],
            required_materials=["mat:Formwork"]
        )
        
        process4 = Process(
            process_id="con-skos:ConcretePouring",
            process_name="混凝土浇筑",
            sequence=4,
            required_standards=["std:GB50204", "std:JGJ369"],
            required_materials=["mat:C30_Concrete"]
        )
        
        process5 = Process(
            process_id="con-skos:ConcreteCuring",
            process_name="养护",
            sequence=5,
            required_standards=["std:GB50204"],
            required_materials=["mat:Water"]
        )
        
        self.processes[process1.process_id] = process1
        self.processes[process2.process_id] = process2
        self.processes[process3.process_id] = process3
        self.processes[process4.process_id] = process4
        self.processes[process5.process_id] = process5
        
        logger.info(f"Loaded {len(self.processes)} sample processes")


class ConflictAnalysisMCP:
    """Conflict analysis MCP tool prototype"""
    
    name = "conflict_analysis"
    description = "Analyze conflicts in construction processes, standards, and materials"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize conflict analysis MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, conflict_type: str, source_id: str = None,
                     target_id: str = None, process_id: str = None,
                     depth: int = 3) -> Dict:
        """Execute conflict analysis"""
        try:
            # Convert conflict type
            conflict_type_enum = ConflictType(conflict_type)
            
            # Route to appropriate analysis method
            if conflict_type_enum == ConflictType.STANDARD_CONFLICT:
                result = await self._analyze_standard_conflict(source_id, target_id)
                
            elif conflict_type_enum == ConflictType.MATERIAL_CONFLICT:
                result = await self._analyze_material_conflict(source_id, target_id)
                
            elif conflict_type_enum == ConflictType.PROCESS_CONFLICT:
                if not process_id:
                    raise InputValidationError("process_conflict analysis requires process_id parameter")
                result = await self._analyze_process_conflict(process_id)
                
            elif conflict_type_enum == ConflictType.SEQUENCE_CONFLICT:
                if not process_id:
                    raise InputValidationError("sequence_conflict analysis requires process_id parameter")
                result = await self._analyze_sequence_conflict(process_id)
                
            elif conflict_type_enum == ConflictType.COMPREHENSIVE:
                if not process_id:
                    raise InputValidationError("comprehensive analysis requires process_id parameter")
                result = await self._comprehensive_conflict_analysis(process_id)
                
            else:
                raise InputValidationError(f"Unsupported conflict type: {conflict_type}")
            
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
            logger.error(f"Conflict analysis failed: {e}")
            return {
                "success": False,
                "error": f"Conflict analysis failed: {str(e)}"
            }
    
    async def _analyze_standard_conflict(self, source_id: str, target_id: str) -> Dict:
        """Analyze conflict between two standards"""
        # Get standards
        source_std = self.kb.standards.get(source_id)
        target_std = self.kb.standards.get(target_id)
        
        if not source_std or not target_std:
            return {
                "error": f"Standard not found"
            }
        
        # Check for conflicts
        conflicts = []
        
        # Check if target is in conflict list
        if target_std.standard_id in source_std.conflict_standards:
            conflicts.append(Conflict(
                conflict_id=f"conflict:{source_id}_{target_id}",
                conflict_type="standard_conflict",
                conflict_source=source_std.standard_name,
                conflict_target=target_std.standard_name,
                description=f"{source_std.standard_name}与{target_std.standard_name}存在冲突",
                severity="high",
                recommendation=f"建议根据项目实际情况选择其中一个规范执行，并咨询专业工程师意见"
            ))
        
        # Check for mutual conflicts
        if source_std.standard_id in target_std.conflict_standards:
            conflicts.append(Conflict(
                conflict_id=f"conflict:{target_id}_{source_id}",
                conflict_type="standard_conflict",
                conflict_source=target_std.standard_name,
                conflict_target=source_std.standard_name,
                description=f"{target_std.standard_name}与{source_std.standard_name}存在冲突",
                severity="high",
                recommendation=f"建议根据项目实际情况选择其中一个规范执行，并咨询专业工程师意见"
            ))
        
        # Build result
        result = {
            "source_standard": source_std.standard_name,
            "target_standard": target_std.standard_name,
            "total_conflicts": len(conflicts),
            "conflicts": []
        }
        
        # Format conflicts
        for conflict in conflicts:
            result["conflicts"].append({
                "conflict_id": conflict.conflict_id,
                "conflict_type": conflict.conflict_type,
                "conflict_source": conflict.conflict_source,
                "conflict_target": conflict.conflict_target,
                "description": conflict.description,
                "severity": conflict.severity,
                "recommendation": conflict.recommendation
            })
        
        logger.info(f"Analyzed standard conflict: {source_id} vs {target_id} (conflicts: {len(conflicts)})")
        return result
    
    async def _analyze_material_conflict(self, material_id: str, process_id: str) -> Dict:
        """Analyze conflict between material and process"""
        # Get material and process
        material = self.kb.materials.get(material_id)
        process = self.kb.processes.get(process_id)
        
        if not material or not process:
            return {
                "error": f"Material or process not found"
            }
        
        # Check for conflicts
        conflicts = []
        
        # Check if material is compatible with process
        if process_id not in material.compatible_processes:
            conflicts.append(Conflict(
                conflict_id=f"conflict:{material_id}_{process_id}",
                conflict_type="material_conflict",
                conflict_source=material.material_name,
                conflict_target=process.process_name,
                description=f"{material.material_name}不适用于{process.process_name}流程",
                severity="medium",
                recommendation=f"建议使用适用于{process.process_name}的其他材料，或更换流程"
            ))
        
        # Build result
        result = {
            "material": material.material_name,
            "process": process.process_name,
            "total_conflicts": len(conflicts),
            "conflicts": []
        }
        
        # Format conflicts
        for conflict in conflicts:
            result["conflicts"].append({
                "conflict_id": conflict.conflict_id,
                "conflict_type": conflict.conflict_type,
                "conflict_source": conflict.conflict_source,
                "conflict_target": conflict.conflict_target,
                "description": conflict.description,
                "severity": conflict.severity,
                "recommendation": conflict.recommendation
            })
        
        logger.info(f"Analyzed material conflict: {material_id} vs {process_id} (conflicts: {len(conflicts)})")
        return result
    
    async def _analyze_process_conflict(self, process_id: str) -> Dict:
        """Analyze conflicts in process requirements"""
        # Get process
        process = self.kb.processes.get(process_id)
        
        if not process:
            return {
                "error": f"Process not found: {process_id}"
            }
        
        # Analyze standard conflicts
        conflicts = []
        
        # Check for conflicts in required standards
        for std_id in process.required_standards:
            standard = self.kb.standards.get(std_id)
            if standard:
                for conflict_std_id in standard.conflict_standards:
                    if conflict_std_id in process.required_standards:
                        conflict_std = self.kb.standards.get(conflict_std_id)
                        if conflict_std:
                            conflicts.append(Conflict(
                                conflict_id=f"conflict:{std_id}_{conflict_std_id}",
                                conflict_type="process_conflict",
                                conflict_source=standard.standard_name,
                                conflict_target=conflict_std.standard_name,
                                description=f"{process.process_name}流程要求的{standard.standard_name}与{conflict_std.standard_name}存在冲突",
                                severity="high",
                                recommendation=f"建议根据项目实际情况选择其中一个规范，或咨询专业工程师意见"
                            ))
        
        # Build result
        result = {
            "process": process.process_name,
            "total_conflicts": len(conflicts),
            "conflicts": []
        }
        
        # Format conflicts
        for conflict in conflicts:
            result["conflicts"].append({
                "conflict_id": conflict.conflict_id,
                "conflict_type": conflict.conflict_type,
                "conflict_source": conflict.conflict_source,
                "conflict_target": conflict.conflict_target,
                "description": conflict.description,
                "severity": conflict.severity,
                "recommendation": conflict.recommendation
            })
        
        logger.info(f"Analyzed process conflict: {process_id} (conflicts: {len(conflicts)})")
        return result
    
    async def _analyze_sequence_conflict(self, process_id: str) -> Dict:
        """Analyze conflicts in process sequence"""
        # Get process
        process = self.kb.processes.get(process_id)
        
        if not process:
            return {
                "error": f"Process not found: {process_id}"
            }
        
        # Analyze sequence conflicts
        conflicts = []
        
        # Check for sequence issues (simplified for prototype)
        # In a real implementation, this would check logical dependencies
        
        # Build result
        result = {
            "process": process.process_name,
            "sequence": process.sequence,
            "total_conflicts": len(conflicts),
            "conflicts": []
        }
        
        # Format conflicts
        for conflict in conflicts:
            result["conflicts"].append({
                "conflict_id": conflict.conflict_id,
                "conflict_type": conflict.conflict_type,
                "conflict_source": conflict.conflict_source,
                "conflict_target": conflict.conflict_target,
                "description": conflict.description,
                "severity": conflict.severity,
                "recommendation": conflict.recommendation
            })
        
        logger.info(f"Analyzed sequence conflict: {process_id} (conflicts: {len(conflicts)})")
        return result
    
    async def _comprehensive_conflict_analysis(self, process_id: str) -> Dict:
        """Comprehensive conflict analysis for process"""
        # Get process
        process = self.kb.processes.get(process_id)
        
        if not process:
            return {
                "error": f"Process not found: {process_id}"
            }
        
        # Analyze all conflicts
        conflicts = []
        
        # Analyze standard conflicts
        for std_id in process.required_standards:
            standard = self.kb.standards.get(std_id)
            if standard:
                for conflict_std_id in standard.conflict_standards:
                    if conflict_std_id in process.required_standards:
                        conflict_std = self.kb.standards.get(conflict_std_id)
                        if conflict_std:
                            conflicts.append(Conflict(
                                conflict_id=f"conflict:{std_id}_{conflict_std_id}",
                                conflict_type="standard_conflict",
                                conflict_source=standard.standard_name,
                                conflict_target=conflict_std.standard_name,
                                description=f"{process.process_name}流程要求的{standard.standard_name}与{conflict_std.standard_name}存在冲突",
                                severity="high",
                                recommendation=f"建议根据项目实际情况选择其中一个规范，或咨询专业工程师意见"
                            ))
        
        # Analyze material conflicts
        for mat_id in process.required_materials:
            material = self.kb.materials.get(mat_id)
            if material and process_id not in material.compatible_processes:
                conflicts.append(Conflict(
                    conflict_id=f"conflict:{mat_id}_{process_id}",
                    conflict_type="material_conflict",
                    conflict_source=material.material_name,
                    conflict_target=process.process_name,
                    description=f"{material.material_name}可能不适用于{process.process_name}流程",
                    severity="medium",
                    recommendation=f"建议验证材料适用性，或更换为更合适的材料"
                ))
        
        # Build result
        result = {
            "process": process.process_name,
            "total_conflicts": len(conflicts),
            "standard_conflicts": len([c for c in conflicts if c.conflict_type == "standard_conflict"]),
            "material_conflicts": len([c for c in conflicts if c.conflict_type == "material_conflict"]),
            "conflicts": []
        }
        
        # Format conflicts
        for conflict in conflicts:
            result["conflicts"].append({
                "conflict_id": conflict.conflict_id,
                "conflict_type": conflict.conflict_type,
                "conflict_source": conflict.conflict_source,
                "conflict_target": conflict.conflict_target,
                "description": conflict.description,
                "severity": conflict.severity,
                "recommendation": conflict.recommendation
            })
        
        logger.info(f"Comprehensive conflict analysis: {process_id} (conflicts: {len(conflicts)})")
        return result


# Test function
async def test_conflict_analysis_mcp():
    """Test conflict analysis MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = ConflictAnalysisMCP(kb)
    
    print("=" * 60)
    print("Testing Conflict Analysis MCP Tool")
    print("=" * 60)
    
    # Test 1: Analyze standard conflict
    print("\n[Test 1] Analyze standard conflict: GB50010 vs JGJ369")
    result1 = await mcp.execute(
        conflict_type="standard_conflict",
        source_id="std:GB50010",
        target_id="std:JGJ369"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        print(f"Source: {result1['data']['source_standard']}")
        print(f"Target: {result1['data']['target_standard']}")
        print(f"Total Conflicts: {result1['data']['total_conflicts']}")
        for conflict in result1['data']['conflicts']:
            print(f"  - {conflict['severity']}: {conflict['description']}")
            print(f"    Recommendation: {conflict['recommendation']}")
    
    # Test 2: Analyze material conflict
    print("\n[Test 2] Analyze material conflict: C50_Concrete vs Survey")
    result2 = await mcp.execute(
        conflict_type="material_conflict",
        source_id="mat:C50_Concrete",
        target_id="con-skos:Survey"
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        print(f"Material: {result2['data']['material']}")
        print(f"Process: {result2['data']['process']}")
        print(f"Total Conflicts: {result2['data']['total_conflicts']}")
        for conflict in result2['data']['conflicts']:
            print(f"  - {conflict['severity']}: {conflict['description']}")
    
    # Test 3: Analyze process conflict
    print("\n[Test 3] Analyze process conflict: ConcretePouring")
    result3 = await mcp.execute(
        conflict_type="process_conflict",
        process_id="con-skos:ConcretePouring"
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        print(f"Process: {result3['data']['process']}")
        print(f"Total Conflicts: {result3['data']['total_conflicts']}")
        for conflict in result3['data']['conflicts']:
            print(f"  - {conflict['severity']}: {conflict['description']}")
    
    # Test 4: Analyze sequence conflict
    print("\n[Test 4] Analyze sequence conflict: ConcreteCuring")
    result4 = await mcp.execute(
        conflict_type="sequence_conflict",
        process_id="con-skos:ConcreteCuring"
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        print(f"Process: {result4['data']['process']}")
        print(f"Sequence: {result4['data']['sequence']}")
        print(f"Total Conflicts: {result4['data']['total_conflicts']}")
    
    # Test 5: Comprehensive conflict analysis
    print("\n[Test 5] Comprehensive conflict analysis: ReinforcementBinding")
    result5 = await mcp.execute(
        conflict_type="comprehensive",
        process_id="con-skos:ReinforcementBinding"
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        data = result5['data']
        print(f"Process: {data['process']}")
        print(f"Total Conflicts: {data['total_conflicts']}")
        print(f"Standard Conflicts: {data['standard_conflicts']}")
        print(f"Material Conflicts: {data['material_conflicts']}")
        for conflict in data['conflicts']:
            print(f"  - [{conflict['conflict_type']}] {conflict['severity']}: {conflict['description']}")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_conflict_analysis_mcp())
