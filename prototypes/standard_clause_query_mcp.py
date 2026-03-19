"""
Construction Knowledge Base - Standard Clause Query MCP Tool (Prototype)

This is a prototype implementation of standard clause query MCP tool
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


class ClauseType(Enum):
    """Clause type enumeration"""
    REQUIREMENT = "requirement"
    ACCEPTANCE = "acceptance"
    INSPECTION = "inspection"
    TEST = "test"


@dataclass
class StandardClause:
    """Standard clause data model"""
    clause_id: str
    clause_number: str
    clause_title: str
    standard_id: str
    standard_name: str
    clause_type: str
    content: str
    requirements: List[str]
    applicable_processes: List[str]
    acceptance_criteria: List[str]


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
        """Initialize mock knowledge base with sample clauses"""
        self.clauses = {}
        self._load_sample_clauses()
    
    def _load_sample_clauses(self):
        """Load sample clauses"""
        # GB50204-2015 混凝土结构工程施工质量验收规范
        clause1 = StandardClause(
            clause_id="cls:GB50204:4.1.1",
            clause_number="4.1.1",
            clause_title="模板安装主控项目",
            standard_id="GB50204-2015",
            standard_name="混凝土结构工程施工质量验收规范",
            clause_type="requirement",
            content="模板及其支架应根据工程结构形式、荷载大小、地基土类别、施工设备和材料供应等条件进行设计。模板及其支架应具有足够的承载能力、刚度和稳定性，能可靠地承受浇筑混凝土的重量、侧压力以及施工荷载。",
            requirements=[
                "模板及支架设计应进行强度、刚度和稳定性计算",
                "模板及支架应有足够的承载能力",
                "模板及支架应有足够的刚度",
                "模板及支架应有足够的稳定性"
            ],
            applicable_processes=["模板支设", "钢筋绑扎", "混凝土浇筑"],
            acceptance_criteria=["承载能力满足设计要求", "刚度满足设计要求", "稳定性满足设计要求"]
        )
        
        clause2 = StandardClause(
            clause_id="cls:GB50204:4.2.1",
            clause_number="4.2.1",
            clause_title="钢筋加工主控项目",
            standard_id="GB50204-2015",
            standard_name="混凝土结构工程施工质量验收规范",
            clause_type="requirement",
            content="钢筋进场时，应按国家现行相关标准的规定抽取试件作力学性能和重量偏差检验，检验结果必须符合有关标准的规定。检查数量：按进场的批次和产品的抽样检验方案确定。检验方法：检查产品合格证、出厂检验报告和进场复验报告。",
            requirements=[
                "钢筋进场时应进行力学性能检验",
                "钢筋进场时应进行重量偏差检验",
                "检验结果必须符合国家标准",
                "应检查产品合格证",
                "应检查出厂检验报告",
                "应检查进场复验报告"
            ],
            applicable_processes=["钢筋加工", "钢筋绑扎", "材料验收"],
            acceptance_criteria=["力学性能符合标准", "重量偏差符合标准", "资料齐全"]
        )
        
        # GB50203-2011 砌体结构工程施工质量验收规范
        clause3 = StandardClause(
            clause_id="cls:GB50203:3.1.1",
            clause_number="3.1.1",
            clause_title="砌体材料进场验收",
            standard_id="GB50203-2011",
            standard_name="砌体结构工程施工质量验收规范",
            clause_type="requirement",
            content="砌体工程所用的材料应有产品的合格证书、产品性能型式检验报告，质量应符合国家现行有关标准的要求。块材、水泥、钢筋、外加剂等应有材料主要性能的进场复验报告，严禁使用国家明令淘汰的材料。",
            requirements=[
                "砌体材料应有产品合格证书",
                "砌体材料应有产品性能型式检验报告",
                "质量应符合国家标准",
                "块材应有进场复验报告",
                "水泥应有进场复验报告",
                "钢筋应有进场复验报告",
                "外加剂应有进场复验报告",
                "严禁使用国家明令淘汰的材料"
            ],
            applicable_processes=["砌筑工程", "材料验收"],
            acceptance_criteria=["资料齐全", "质量符合标准", "无淘汰材料"]
        )
        
        # GB50300-2013 建筑工程施工质量验收统一标准
        clause4 = StandardClause(
            clause_id="cls:GB50300:3.0.1",
            clause_number="3.0.1",
            clause_title="施工质量验收基本要求",
            standard_id="GB50300-2013",
            standard_name="建筑工程施工质量验收统一标准",
            clause_type="acceptance",
            content="施工现场质量管理应有相应的施工技术标准，健全的质量管理体系、施工质量检验制度和综合施工质量水平评定考核制度。施工现场质量管理可按本标准附录A的要求进行检查记录。",
            requirements=[
                "应有相应的施工技术标准",
                "应有健全的质量管理体系",
                "应有施工质量检验制度",
                "应有综合施工质量水平评定考核制度"
            ],
            applicable_processes=["质量验收", "质量检测", "竣工验收"],
            acceptance_criteria=["技术标准齐全", "质量管理体系健全", "检验制度完善"]
        )
        
        # GB50210-2018 建筑装饰装修工程质量验收标准
        clause5 = StandardClause(
            clause_id="cls:GB50210:4.1.1",
            clause_number="4.1.1",
            clause_title="抹灰工程主控项目",
            standard_id="GB50210-2018",
            standard_name="建筑装饰装修工程质量验收标准",
            clause_type="requirement",
            content="抹灰工程应对下列部位进行隐蔽工程验收：不同材料交接处加强措施；预埋件及螺栓位置；管道穿越孔洞处理；墙体开槽部位。验收应有记录。",
            requirements=[
                "应对不同材料交接处加强措施进行验收",
                "应对预埋件及螺栓位置进行验收",
                "应对管道穿越孔洞处理进行验收",
                "应对墙体开槽部位进行验收",
                "验收应有记录"
            ],
            applicable_processes=["抹灰工程", "装饰装修"],
            acceptance_criteria=["隐蔽工程验收合格", "验收记录齐全"]
        )
        
        self.clauses[clause1.clause_id] = clause1
        self.clauses[clause2.clause_id] = clause2
        self.clauses[clause3.clause_id] = clause3
        self.clauses[clause4.clause_id] = clause4
        self.clauses[clause5.clause_id] = clause5
        
        logger.info(f"Loaded {len(self.clauses)} sample clauses")
    
    def get_clause(self, clause_id: str) -> Optional[StandardClause]:
        """Get clause by ID"""
        return self.clauses.get(clause_id)
    
    def search_clauses(self, keyword: str, limit: int = 20) -> List[StandardClause]:
        """Search clauses by keyword"""
        results = []
        
        keyword_lower = keyword.lower()
        for clause in self.clauses.values():
            if (keyword_lower in clause.clause_title.lower() or
                keyword_lower in clause.content.lower() or
                keyword_lower in clause.standard_id.lower() or
                keyword_lower in clause.standard_name.lower()):
                results.append(clause)
        
        return results[:limit]
    
    def get_clauses_by_standard(self, standard_id: str, limit: int = 20) -> List[StandardClause]:
        """Get clauses by standard ID"""
        results = []
        
        for clause in self.clauses.values():
            if clause.standard_id == standard_id:
                results.append(clause)
        
        return results[:limit]
    
    def get_clauses_by_type(self, clause_type: str, limit: int = 20) -> List[StandardClause]:
        """Get clauses by type"""
        results = []
        
        for clause in self.clauses.values():
            if clause.clause_type == clause_type:
                results.append(clause)
        
        return results[:limit]


class StandardClauseQueryMCP:
    """Standard clause query MCP tool prototype"""
    
    name = "standard_clause_query"
    description = "Query standard clauses"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize standard clause query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, clause_id: str = None,
                     keyword: str = None, standard_id: str = None,
                     clause_type: str = None, limit: int = 20) -> Dict:
        """Execute standard clause query"""
        try:
            # Route to appropriate query method
            if query_type == "get_clause":
                if not clause_id:
                    raise InputValidationError("get_clause query requires clause_id parameter")
                result = await self._get_clause(clause_id)
                
            elif query_type == "search_clauses":
                if not keyword:
                    raise InputValidationError("search_clauses query requires keyword parameter")
                result = await self._search_clauses(keyword, limit)
                
            elif query_type == "list_by_standard":
                if not standard_id:
                    raise InputValidationError("list_by_standard query requires standard_id parameter")
                result = await self._list_by_standard(standard_id, limit)
                
            elif query_type == "list_by_type":
                if not clause_type:
                    raise InputValidationError("list_by_type query requires clause_type parameter")
                result = await self._list_by_type(clause_type, limit)
                
            elif query_type == "get_requirements":
                if not clause_id:
                    raise InputValidationError("get_requirements query requires clause_id parameter")
                result = await self._get_requirements(clause_id)
                
            elif query_type == "get_acceptance_criteria":
                if not clause_id:
                    raise InputValidationError("get_acceptance_criteria query requires clause_id parameter")
                result = await self._get_acceptance_criteria(clause_id)
                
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
            logger.error(f"Standard clause query failed: {e}")
            return {
                "success": False,
                "error": f"Standard clause query failed: {str(e)}"
            }
    
    async def _get_clause(self, clause_id: str) -> Dict:
        """Get clause by ID"""
        # Get clause
        clause = self.kb.get_clause(clause_id)
        
        if not clause:
            return {
                "error": f"Clause not found: {clause_id}"
            }
        
        # Build result
        result = {
            "clause_id": clause.clause_id,
            "clause_number": clause.clause_number,
            "clause_title": clause.clause_title,
            "standard_id": clause.standard_id,
            "standard_name": clause.standard_name,
            "clause_type": clause.clause_type,
            "content": clause.content,
            "requirements": clause.requirements,
            "applicable_processes": clause.applicable_processes,
            "acceptance_criteria": clause.acceptance_criteria,
            "total_requirements": len(clause.requirements),
            "total_applicable_processes": len(clause.applicable_processes),
            "total_acceptance_criteria": len(clause.acceptance_criteria)
        }
        
        logger.info(f"Retrieved clause: {clause_id}")
        return result
    
    async def _search_clauses(self, keyword: str, limit: int) -> Dict:
        """Search clauses by keyword"""
        # Search clauses
        clauses = self.kb.search_clauses(keyword, limit)
        
        # Build result
        results = []
        for clause in clauses:
            results.append({
                "clause_id": clause.clause_id,
                "clause_number": clause.clause_number,
                "clause_title": clause.clause_title,
                "standard_id": clause.standard_id,
                "standard_name": clause.standard_name,
                "clause_type": clause.clause_type
            })
        
        result = {
            "keyword": keyword,
            "total_results": len(clauses),
            "results": results
        }
        
        logger.info(f"Searched clauses: {keyword} (found: {len(clauses)})")
        return result
    
    async def _list_by_standard(self, standard_id: str, limit: int) -> Dict:
        """List clauses by standard ID"""
        # Get clauses by standard ID
        clauses = self.kb.get_clauses_by_standard(standard_id, limit)
        
        # Build result
        results = []
        for clause in clauses:
            results.append({
                "clause_id": clause.clause_id,
                "clause_number": clause.clause_number,
                "clause_title": clause.clause_title,
                "clause_type": clause.clause_type
            })
        
        result = {
            "standard_id": standard_id,
            "total_results": len(clauses),
            "results": results
        }
        
        logger.info(f"Listed clauses by standard: {standard_id} (found: {len(clauses)})")
        return result
    
    async def _list_by_type(self, clause_type: str, limit: int) -> Dict:
        """List clauses by type"""
        # Get clauses by type
        clauses = self.kb.get_clauses_by_type(clause_type, limit)
        
        # Build result
        results = []
        for clause in clauses:
            results.append({
                "clause_id": clause.clause_id,
                "clause_number": clause.clause_number,
                "clause_title": clause.clause_title,
                "standard_id": clause.standard_id,
                "standard_name": clause.standard_name
            })
        
        result = {
            "clause_type": clause_type,
            "total_results": len(clauses),
            "results": results
        }
        
        logger.info(f"Listed clauses by type: {clause_type} (found: {len(clauses)})")
        return result
    
    async def _get_requirements(self, clause_id: str) -> Dict:
        """Get requirements for clause"""
        # Get clause
        clause = self.kb.get_clause(clause_id)
        
        if not clause:
            return {
                "error": f"Clause not found: {clause_id}"
            }
        
        # Build result
        result = {
            "clause_id": clause_id,
            "clause_title": clause.clause_title,
            "requirements": clause.requirements,
            "total_requirements": len(clause.requirements)
        }
        
        logger.info(f"Retrieved requirements: {clause_id}")
        return result
    
    async def _get_acceptance_criteria(self, clause_id: str) -> Dict:
        """Get acceptance criteria for clause"""
        # Get clause
        clause = self.kb.get_clause(clause_id)
        
        if not clause:
            return {
                "error": f"Clause not found: {clause_id}"
            }
        
        # Build result
        result = {
            "clause_id": clause_id,
            "clause_title": clause.clause_title,
            "acceptance_criteria": clause.acceptance_criteria,
            "total_acceptance_criteria": len(clause.acceptance_criteria)
        }
        
        logger.info(f"Retrieved acceptance criteria: {clause_id}")
        return result


# Test function
async def test_standard_clause_query_mcp():
    """Test standard clause query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = StandardClauseQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Standard Clause Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Get clause by ID
    print("\n[Test 1] Get clause: GB50204:4.1.1")
    result1 = await mcp.execute(
        query_type="get_clause",
        clause_id="cls:GB50204:4.1.1"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        data = result1['data']
        print(f"Clause: {data['clause_number']} {data['clause_title']}")
        print(f"Standard: {data['standard_name']}")
        print(f"Type: {data['clause_type']}")
        print(f"Content Preview: {data['content'][:80]}...")
        print(f"Requirements: {data['total_requirements']}")
        print(f"Acceptance Criteria: {data['total_acceptance_criteria']}")
    
    # Test 2: Search clauses
    print("\n[Test 2] Search clauses: 模板")
    result2 = await mcp.execute(
        query_type="search_clauses",
        keyword="模板",
        limit=10
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        data = result2['data']
        print(f"Keyword: {data['keyword']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['clause_number']} {item['clause_title']} ({item['standard_id']})")
    
    # Test 3: List by standard
    print("\n[Test 3] List by standard: GB50204-2015")
    result3 = await mcp.execute(
        query_type="list_by_standard",
        standard_id="GB50204-2015",
        limit=10
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        data = result3['data']
        print(f"Standard: {data['standard_id']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['clause_number']} {item['clause_title']}")
    
    # Test 4: List by type
    print("\n[Test 4] List by type: requirement")
    result4 = await mcp.execute(
        query_type="list_by_type",
        clause_type="requirement",
        limit=10
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        data = result4['data']
        print(f"Type: {data['clause_type']}")
        print(f"Total Results: {data['total_results']}")
        for item in data['results']:
            print(f"  - {item['clause_number']} {item['clause_title']} ({item['standard_name']})")
    
    # Test 5: Get requirements
    print("\n[Test 5] Get requirements: GB50204:4.2.1")
    result5 = await mcp.execute(
        query_type="get_requirements",
        clause_id="cls:GB50204:4.2.1"
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        data = result5['data']
        print(f"Clause: {data['clause_title']}")
        print(f"Requirements:")
        for i, req in enumerate(data['requirements'], 1):
            print(f"  {i}. {req}")
    
    # Test 6: Get acceptance criteria
    print("\n[Test 6] Get acceptance criteria: GB50203:3.1.1")
    result6 = await mcp.execute(
        query_type="get_acceptance_criteria",
        clause_id="cls:GB50203:3.1.1"
    )
    print(f"Success: {result6['success']}")
    if result6['success']:
        data = result6['data']
        print(f"Clause: {data['clause_title']}")
        print(f"Acceptance Criteria:")
        for i, criteria in enumerate(data['acceptance_criteria'], 1):
            print(f"  {i}. {criteria}")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_standard_clause_query_mcp())
