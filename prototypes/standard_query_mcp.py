"""
Construction Knowledge Base - Standard Query MCP Tool (Prototype)

This is a prototype implementation of standard query MCP tool
for Construction Knowledge Base.

Author: 三德子 🐈
Version: 0.1.0
"""

from typing import Dict, List, Optional, Any
import logging
from dataclasses import dataclass
from enum import Enum
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QueryType(Enum):
    """Query type enumeration"""
    STANDARD_DETAIL = "standard_detail"
    STANDARD_SEARCH = "standard_search"
    CLAUSE_QUERY = "clause_query"
    CATEGORY_BROWSE = "category_browse"


class StandardCategory(Enum):
    """Standard category enumeration"""
    GB = "GB"
    JGJ = "JGJ"
    CJJ = "CJJ"
    GB_T = "GB/T"
    JG_T = "JG/T"


@dataclass
class Standard:
    """Standard data model"""
    standard_id: str
    standard_name: str
    standard_number: str
    standard_category: str
    issue_date: Optional[datetime] = None
    implement_date: Optional[datetime] = None
    status: str = "current"
    clauses: Optional[List[Dict]] = None


@dataclass
class Clause:
    """Clause data model"""
    clause_number: str
    clause_title: str
    clause_content: str


class InputValidationError(Exception):
    """Input validation error"""
    pass


class MockKnowledgeBase:
    """Mock knowledge base for prototype testing"""
    
    def __init__(self):
        """Initialize mock knowledge base with sample standards"""
        self.standards = {}
        self._load_sample_standards()
    
    def _load_sample_standards(self):
        """Load sample standards"""
        # GB50204 - 混凝土结构工程施工质量验收规范
        gb50204 = Standard(
            standard_id="con:GB50204",
            standard_name="混凝土结构工程施工质量验收规范",
            standard_number="GB50204-2015",
            standard_category="GB",
            issue_date=datetime(2015, 5, 1),
            implement_date=datetime(2015, 9, 1),
            status="current",
            clauses=[
                Clause(
                    clause_number="4.1",
                    clause_title="模板工程",
                    clause_content="模板及其支架应根据工程结构形式、荷载大小、地基土类别、施工设备和材料供应等条件进行设计。"
                ),
                Clause(
                    clause_number="4.2",
                    clause_title="钢筋工程",
                    clause_content="钢筋进场时，应按国家现行标准的规定抽取试件作力学性能检验，其质量必须符合有关标准的规定。"
                ),
                Clause(
                    clause_number="7.1",
                    clause_title="一般规定",
                    clause_content="结构构件的混凝土强度应按现行国家标准《混凝土强度检验评定标准》GB/T 50107的规定分批检验评定。"
                ),
                Clause(
                    clause_number="7.2",
                    clause_title="原材料",
                    clause_content="水泥进场时，应对其品种、级别、包装或散装仓号、出厂日期等进行检查，并应对其强度、安定性及其他必要的性能指标进行复验。"
                )
            ]
        )
        
        # JGJ55 - 普通混凝土配合比设计规程
        jgj55 = Standard(
            standard_id="con:JGJ55",
            standard_name="普通混凝土配合比设计规程",
            standard_number="JGJ55-2011",
            standard_category="JGJ",
            issue_date=datetime(2011, 5, 1),
            implement_date=datetime(2011, 12, 1),
            status="current",
            clauses=[
                Clause(
                    clause_number="3.0",
                    clause_title="一般规定",
                    clause_content="混凝土配合比设计应满足混凝土施工强度要求，满足混凝土施工和易性要求，满足混凝土耐久性要求，满足经济合理的要求。"
                ),
                Clause(
                    clause_number="4.1",
                    clause_title="混凝土配制强度的确定",
                    clause_content="混凝土配制强度应根据设计强度等级、强度保证率、施工水平等因素确定。"
                )
            ]
        )
        
        # GB50010 - 混凝土结构设计规范
        gb50010 = Standard(
            standard_id="con:GB50010",
            standard_name="混凝土结构设计规范",
            standard_number="GB50010-2010",
            standard_category="GB",
            issue_date=datetime(2010, 5, 1),
            implement_date=datetime(2011, 7, 1),
            status="current",
            clauses=[
                Clause(
                    clause_number="3.1",
                    clause_title="一般规定",
                    clause_content="混凝土结构构件应根据承载能力极限状态和正常使用极限状态的要求，分别进行承载能力计算和变形、裂缝宽度验算。"
                ),
                Clause(
                    clause_number="4.1",
                    clause_title="混凝土",
                    clause_content="混凝土强度等级应按立方体抗压强度标准值确定。立方体抗压强度标准值系指按照标准方法制作养护的边长为150mm的立方体试件，在28d龄期用标准试验方法测得的具有95%保证率的抗压强度。"
                )
            ]
        )
        
        # CJJ1 - 城镇道路工程施工与质量验收规范
        cjj1 = Standard(
            standard_id="con:CJJ1",
            standard_name="城镇道路工程施工与质量验收规范",
            standard_number="CJJ1-2008",
            standard_category="CJJ",
            issue_date=datetime(2008, 3, 1),
            implement_date=datetime(2008, 9, 1),
            status="current",
            clauses=[
                Clause(
                    clause_number="3.0",
                    clause_title="基本规定",
                    clause_content="城镇道路工程施工与质量验收应按照本规范执行。"
                )
            ]
        )
        
        # Store standards
        self.standards[gb50204.standard_id] = gb50204
        self.standards[jgj55.standard_id] = jgj55
        self.standards[gb50010.standard_id] = gb50010
        self.standards[cjj1.standard_id] = cjj1
        
        logger.info(f"Loaded {len(self.standards)} sample standards")
    
    def get_standard(self, standard_id: str) -> Optional[Standard]:
        """Get standard by ID"""
        return self.standards.get(standard_id)
    
    def search_standards(self, keyword: str, limit: int = 20) -> List[Standard]:
        """Search standards by keyword"""
        keyword = keyword.lower()
        results = []
        
        for standard in self.standards.values():
            # Search in standard name
            if keyword in standard.standard_name.lower():
                results.append(standard)
                continue
            
            # Search in standard number
            if keyword in standard.standard_number.lower():
                results.append(standard)
                continue
            
            # Search in clauses
            if standard.clauses:
                for clause in standard.clauses:
                    if keyword in clause.clause_content.lower():
                        results.append(standard)
                        break
        
        return results[:limit]
    
    def get_standard_by_category(self, category: str, limit: int = 20) -> List[Standard]:
        """Get standards by category"""
        results = []
        
        for standard in self.standards.values():
            if standard.standard_category == category:
                results.append(standard)
        
        return results[:limit]
    
    def get_clause(self, standard_id: str, clause_number: str) -> Optional[Clause]:
        """Get clause by standard ID and clause number"""
        standard = self.get_standard(standard_id)
        
        if not standard or not standard.clauses:
            return None
        
        for clause in standard.clauses:
            if clause.clause_number == clause_number:
                return clause
        
        return None


class StandardQueryMCP:
    """Standard query MCP tool prototype"""
    
    name = "standard_query"
    description = "Query construction standards, codes, and specifications"
    version = "0.1.0"
    
    def __init__(self, knowledge_base: MockKnowledgeBase):
        """Initialize standard query MCP tool"""
        self.kb = knowledge_base
        logger.info(f"Initialized {self.name} v{self.version}")
    
    async def execute(self, query_type: str, standard_id: str = None,
                     keyword: str = None, standard_category: str = None,
                     clause_number: str = None, limit: int = 20) -> Dict:
        """Execute standard query"""
        try:
            # Convert query type
            query_type_enum = QueryType(query_type)
            
            # Route to appropriate query method
            if query_type_enum == QueryType.STANDARD_DETAIL:
                if not standard_id:
                    raise InputValidationError("standard_detail query requires standard_id parameter")
                result = await self._query_standard_detail(standard_id)
                
            elif query_type_enum == QueryType.STANDARD_SEARCH:
                if not keyword:
                    raise InputValidationError("standard_search query requires keyword parameter")
                result = await self._search_standards(keyword, limit)
                
            elif query_type_enum == QueryType.CLAUSE_QUERY:
                if not standard_id or not clause_number:
                    raise InputValidationError("clause_query requires standard_id and clause_number parameters")
                result = await self._query_clause(standard_id, clause_number)
                
            elif query_type_enum == QueryType.CATEGORY_BROWSE:
                if not standard_category:
                    raise InputValidationError("category_browse query requires standard_category parameter")
                result = await self._browse_category(standard_category, limit)
                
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
    
    async def _query_standard_detail(self, standard_id: str) -> Dict:
        """Query standard detail"""
        # Get standard from knowledge base
        standard = self.kb.get_standard(standard_id)
        
        if not standard:
            return {
                "error": f"Standard not found: {standard_id}"
            }
        
        # Build result
        result = {
            "standard_id": standard.standard_id,
            "standard_name": standard.standard_name,
            "standard_number": standard.standard_number,
            "standard_category": standard.standard_category,
            "status": standard.status,
            "clauses": []
        }
        
        # Add dates if available
        if standard.issue_date:
            result["issue_date"] = standard.issue_date.isoformat()
        if standard.implement_date:
            result["implement_date"] = standard.implement_date.isoformat()
        
        # Add clauses
        if standard.clauses:
            for clause in standard.clauses:
                result["clauses"].append({
                    "clause_number": clause.clause_number,
                    "clause_title": clause.clause_title,
                    "clause_content": clause.clause_content
                })
        
        logger.info(f"Retrieved standard detail: {standard_id}")
        return result
    
    async def _search_standards(self, keyword: str, limit: int) -> Dict:
        """Search standards by keyword"""
        # Search standards in knowledge base
        standards = self.kb.search_standards(keyword, limit)
        
        # Build result
        result = {
            "keyword": keyword,
            "limit": limit,
            "total": len(standards),
            "standards": []
        }
        
        # Format standards
        for standard in standards:
            result["standards"].append({
                "standard_id": standard.standard_id,
                "standard_name": standard.standard_name,
                "standard_number": standard.standard_number,
                "standard_category": standard.standard_category,
                "status": standard.status
            })
        
        logger.info(f"Searched standards: {keyword} (found: {len(standards)})")
        return result
    
    async def _query_clause(self, standard_id: str, clause_number: str) -> Dict:
        """Query clause by standard ID and clause number"""
        # Get clause from knowledge base
        clause = self.kb.get_clause(standard_id, clause_number)
        
        if not clause:
            return {
                "error": f"Clause not found: {standard_id}:{clause_number}"
            }
        
        # Get standard
        standard = self.kb.get_standard(standard_id)
        
        # Build result
        result = {
            "standard_id": standard_id,
            "standard_name": standard.standard_name if standard else "",
            "standard_number": standard.standard_number if standard else "",
            "clause_number": clause.clause_number,
            "clause_title": clause.clause_title,
            "clause_content": clause.clause_content
        }
        
        logger.info(f"Retrieved clause: {standard_id}:{clause_number}")
        return result
    
    async def _browse_category(self, standard_category: str, limit: int) -> Dict:
        """Browse standards by category"""
        # Get standards by category
        standards = self.kb.get_standard_by_category(standard_category, limit)
        
        # Build result
        result = {
            "standard_category": standard_category,
            "limit": limit,
            "total": len(standards),
            "standards": []
        }
        
        # Format standards
        for standard in standards:
            result["standards"].append({
                "standard_id": standard.standard_id,
                "standard_name": standard.standard_name,
                "standard_number": standard.standard_number,
                "status": standard.status
            })
        
        logger.info(f"Browsed category: {standard_category} (found: {len(standards)})")
        return result


# Test function
async def test_standard_query_mcp():
    """Test standard query MCP tool"""
    # Initialize knowledge base
    kb = MockKnowledgeBase()
    
    # Initialize MCP tool
    mcp = StandardQueryMCP(kb)
    
    print("=" * 60)
    print("Testing Standard Query MCP Tool")
    print("=" * 60)
    
    # Test 1: Query standard detail
    print("\n[Test 1] Query standard detail: con:GB50204")
    result1 = await mcp.execute(
        query_type="standard_detail",
        standard_id="con:GB50204"
    )
    print(f"Success: {result1['success']}")
    if result1['success']:
        print(f"Standard Name: {result1['data']['standard_name']}")
        print(f"Standard Number: {result1['data']['standard_number']}")
        print(f"Category: {result1['data']['standard_category']}")
        print(f"Clauses: {len(result1['data']['clauses'])}")
        for clause in result1['data']['clauses']:
            print(f"  - {clause['clause_number']}: {clause['clause_title']}")
    
    # Test 2: Search standards
    print("\n[Test 2] Search standards: 混凝土")
    result2 = await mcp.execute(
        query_type="standard_search",
        keyword="混凝土",
        limit=5
    )
    print(f"Success: {result2['success']}")
    if result2['success']:
        print(f"Total: {result2['data']['total']}")
        for std in result2['data']['standards']:
            print(f"  - {std['standard_number']}: {std['standard_name']}")
    
    # Test 3: Query clause
    print("\n[Test 3] Query clause: con:GB50204:4.1")
    result3 = await mcp.execute(
        query_type="clause_query",
        standard_id="con:GB50204",
        clause_number="4.1"
    )
    print(f"Success: {result3['success']}")
    if result3['success']:
        print(f"Standard: {result3['data']['standard_number']}")
        print(f"Clause: {result3['data']['clause_number']} - {result3['data']['clause_title']}")
        print(f"Content: {result3['data']['clause_content'][:50]}...")
    
    # Test 4: Browse category
    print("\n[Test 4] Browse category: GB")
    result4 = await mcp.execute(
        query_type="category_browse",
        standard_category="GB",
        limit=10
    )
    print(f"Success: {result4['success']}")
    if result4['success']:
        print(f"Total: {result4['data']['total']}")
        for std in result4['data']['standards']:
            print(f"  - {std['standard_number']}: {std['standard_name']}")
    
    # Test 5: Browse category JGJ
    print("\n[Test 5] Browse category: JGJ")
    result5 = await mcp.execute(
        query_type="category_browse",
        standard_category="JGJ",
        limit=10
    )
    print(f"Success: {result5['success']}")
    if result5['success']:
        print(f"Total: {result5['data']['total']}")
        for std in result5['data']['standards']:
            print(f"  - {std['standard_number']}: {std['standard_name']}")
    
    print("\n" + "=" * 60)
    print("All tests completed!")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio
    
    # Run tests
    asyncio.run(test_standard_query_mcp())
