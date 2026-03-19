# 🧪 SPARQL查询性能测试方案

**版本**: v1.0
**创建日期**: 2026-03-13
**关联文档**:
- QUERY_API_DESIGN.md v1.0
- TERM_MAPPING.md v1.0
- ONTOLOGY.md v1.2

---

## 一、测试目标

### 1.1 性能目标

| 查询类型 | P50响应时间 | P95响应时间 | P99响应时间 | 备注 |
|---------|-------------|-------------|-------------|------|
| **简单查询** | < 10ms | < 20ms | < 50ms | 概念详情查询 |
| **层次遍历** | < 50ms | < 100ms | < 200ms | broader/narrower查询 |
| **映射查询** | < 20ms | < 50ms | < 100ms | exactMatch/closeMatch查询 |
| **复杂查询** | < 100ms | < 200ms | < 500ms | 多表关联查询 |
| **模糊搜索** | < 50ms | < 100ms | < 200ms | 文本匹配查询 |
| **聚合查询** | < 30ms | < 50ms | < 100ms | COUNT/SUM等聚合 |

### 1.2 并发目标

| 指标 | 目标值 | 测试条件 |
|-----|--------|---------|
| **并发用户数** | 100+ | 稳定运行5分钟 |
| **吞吐量** | 1000 req/min | 并发50用户 |
| **错误率** | < 0.1% | 并发测试期间 |
| **可用性** | 100% | 测试期间无宕机 |

### 1.3 资源目标

| 资源 | 目标值 | 说明 |
|-----|--------|------|
| **CPU使用率** | < 80% | 查询高峰期 |
| **内存使用率** | < 80% | 查询高峰期 |
| **磁盘IO** | < 10MB/s | 查询期间 |
| **网络IO** | < 100Mbps | 查询期间 |

---

## 二、测试环境

### 2.1 硬件环境

| 组件 | 配置 | 说明 |
|-----|------|------|
| **CPU** | 8核 Intel i7 / AMD Ryzen 7 | 测试服务器 |
| **内存** | 16GB DDR4 | 保证充足内存 |
| **存储** | SSD 500GB | 减少IO瓶颈 |
| **网络** | 1Gbps | 保证网络带宽 |

### 2.2 软件环境

| 组件 | 版本 | 说明 |
|-----|------|------|
| **操作系统** | Ubuntu 22.04 LTS | Linux服务器 |
| **Jena Fuseki** | 4.9.0 | SPARQL服务器 |
| **Java** | JDK 17 | Jena运行环境 |
| **Python** | 3.10+ | 测试脚本 |
| **Redis** | 7.0+ | 缓存服务 |

### 2.3 数据规模

| 数据类型 | 数量 | 说明 |
|---------|------|------|
| **SKOS概念** | 200+ | 建筑术语 |
| **本体类** | 50+ | 核心类定义 |
| **映射关系** | 155+ | 各种映射 |
| **三元组总数** | 1000+ | RDF三元组 |

---

## 三、测试用例设计

### 3.1 简单查询测试

#### 测试用例1: 概念详情查询

```sparql
# 测试用例1.1: 查询单个概念详情
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?prefLabel ?altLabel ?definition
WHERE {
  con-skos:Beam skos:prefLabel ?prefLabel ;
               skos:altLabel ?altLabel ;
               skos:definition ?definition .
  FILTER (lang(?prefLabel) = "zh")
}
```

**性能目标**: P50 < 10ms, P95 < 20ms

**测试方法**:
- 执行100次查询
- 记录每次响应时间
- 计算P50/P95/P99

---

#### 测试用例1.2: 批量概念查询

```sparql
# 测试用例1.2: 批量查询多个概念
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?conceptId ?prefLabel
WHERE {
  VALUES ?conceptId { "Beam" "Column" "Slab" "Wall" "Foundation" }
  BIND (IRI(CONCAT("http://construction.org/skos/", ?conceptId)) AS ?concept)
  ?concept skos:prefLabel ?prefLabel .
  FILTER (lang(?prefLabel) = "zh")
}
```

**性能目标**: P50 < 20ms, P95 < 40ms

**测试方法**:
- 执行100次批量查询
- 每次查询5个概念
- 记录响应时间

---

### 3.2 层次遍历测试

#### 测试用例2.1: 查询broader层次

```sparql
# 测试用例2.1: 查询概念的broader层次
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?broader ?broaderLabel ?depth
WHERE {
  con-skos:MainBeam skos:broader+ ?broader .
  ?broader skos:prefLabel ?broaderLabel .
  FILTER (lang(?broaderLabel) = "zh")
  BIND (COUNT(?mid) AS ?depth)
}
```

**性能目标**: P50 < 50ms, P95 < 100ms

**测试方法**:
- 执行100次查询
- 记录响应时间和层次深度

---

#### 测试用例2.2: 查询narrower层次

```sparql
# 测试用例2.2: 递归查询所有narrower概念
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?depth
WHERE {
  {
    SELECT ?concept ?prefLabel (COUNT(?mid) AS ?depth)
    WHERE {
      con-skos:StructuralElement skos:narrower* ?mid .
      ?mid skos:narrower ?concept .
      ?concept skos:prefLabel ?prefLabel .
      FILTER (lang(?prefLabel) = "zh")
    }
    GROUP BY ?concept ?prefLabel
  }
}
ORDER BY ?depth
```

**性能目标**: P50 < 50ms, P95 < 100ms

**测试方法**:
- 执行100次查询
- 记录响应时间和结果数量

---

### 3.3 映射查询测试

#### 测试用例3.1: 查询exactMatch映射

```sparql
# 测试用例3.1: 查询概念的exactMatch映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?target ?targetType ?targetLabel
WHERE {
  con-skos:Beam skos:exactMatch ?target .
  OPTIONAL {
    ?target rdfs:label ?targetLabel .
  }
  BIND (IF (CONTAINS(STR(?target), "ontology"), "ontology",
           IF (CONTAINS(STR(?target), "ifc"), "ifc", "skos")) AS ?targetType)
}
```

**性能目标**: P50 < 20ms, P95 < 50ms

**测试方法**:
- 执行100次查询
- 记录响应时间和映射数量

---

#### 测试用例3.2: 批量映射查询

```sparql
# 测试用例3.2: 批量查询多个概念的映射
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?conceptId ?mappingType ?target
WHERE {
  VALUES ?conceptId { "Beam" "Column" "Slab" "Wall" "Foundation" }
  BIND (IRI(CONCAT("http://construction.org/skos/", ?conceptId)) AS ?concept)
  ?concept ?mappingType ?target .
  FILTER (?mappingType IN (skos:exactMatch, skos:closeMatch))
}
```

**性能目标**: P50 < 30ms, P95 < 60ms

**测试方法**:
- 执行100次批量查询
- 记录响应时间

---

### 3.4 复杂查询测试

#### 测试用例4.1: 多表关联查询

```sparql
# 测试用例4.1: 查询构件及其材料和规范
PREFIX con-skos: <http://construction.org/skos/>
PREFIX con: <http://construction.org/ontology#>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?element ?elementLabel ?material ?materialLabel ?standard ?standardLabel
WHERE {
  ?element skos:relatedMatch ?material .
  ?material skos:relatedMatch ?standard .
  ?element skos:prefLabel ?elementLabel .
  ?material skos:prefLabel ?materialLabel .
  ?standard skos:prefLabel ?standardLabel .
  FILTER (lang(?elementLabel) = "zh" && lang(?materialLabel) = "zh" && lang(?standardLabel) = "zh")
}
LIMIT 50
```

**性能目标**: P50 < 100ms, P95 < 200ms

**测试方法**:
- 执行100次查询
- 记录响应时间和结果数量

---

#### 测试用例4.2: 复杂条件查询

```sparql
# 测试用例4.2: 查询满足复杂条件的概念
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?definition
WHERE {
  ?concept skos:prefLabel ?prefLabel ;
           skos:definition ?definition .
  FILTER (
    lang(?prefLabel) = "zh" &&
    (
      regex(str(?prefLabel), "梁") ||
      regex(str(?prefLabel), "柱") ||
      regex(str(?prefLabel), "板")
    ) &&
    EXISTS { ?concept skos:exactMatch ?target . }
  )
}
LIMIT 100
```

**性能目标**: P50 < 100ms, P95 < 200ms

**测试方法**:
- 执行100次查询
- 记录响应时间

---

### 3.5 模糊搜索测试

#### 测试用例5.1: 标签模糊搜索

```sparql
# 测试用例5.1: 标签模糊搜索（精确匹配）
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?matchType
WHERE {
  {
    ?concept skos:prefLabel ?prefLabel .
    FILTER (regex(str(?prefLabel), "梁", "i"))
    BIND("exact" AS ?matchType)
  }
  LIMIT 50
}
```

**性能目标**: P50 < 50ms, P95 < 100ms

**测试方法**:
- 执行100次搜索
- 测试不同关键词

---

#### 测试用例5.2: 定义模糊搜索

```sparql
# 测试用例5.2: 定义模糊搜索
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?concept ?prefLabel ?definition
WHERE {
  ?concept skos:prefLabel ?prefLabel ;
           skos:definition ?definition .
  FILTER (
    lang(?prefLabel) = "zh" &&
    regex(str(?definition), "混凝土", "i")
  )
  LIMIT 50
}
```

**性能目标**: P50 < 50ms, P95 < 100ms

**测试方法**:
- 执行100次搜索
- 记录响应时间

---

### 3.6 聚合查询测试

#### 测试用例6.1: COUNT聚合

```sparql
# 测试用例6.1: 统计概念数量
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT (COUNT(?concept) AS ?totalConcepts)
WHERE {
  ?concept a skos:Concept .
}
```

**性能目标**: P50 < 10ms, P95 < 20ms

**测试方法**:
- 执行100次查询
- 记录响应时间

---

#### 测试用例6.2: GROUP BY聚合

```sparql
# 测试用例6.2: 按类型分组统计
PREFIX con-skos: <http://construction.org/skos/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

SELECT ?broaderLabel (COUNT(?concept) AS ?count)
WHERE {
  ?concept a skos:Concept ;
           skos:broader ?broader .
  ?broader skos:prefLabel ?broaderLabel .
  FILTER (lang(?broaderLabel) = "zh")
}
GROUP BY ?broaderLabel
ORDER BY DESC(?count)
```

**性能目标**: P50 < 30ms, P95 < 50ms

**测试方法**:
- 执行100次查询
- 记录响应时间

---

## 四、并发测试设计

### 4.1 并发查询测试

#### 测试场景1: 并发简单查询

**参数**:
- 并发数：50
- 每个并发执行：20次
- 总查询数：1000
- 持续时间：约2分钟

**查询**: 测试用例1.1（概念详情查询）

**监控指标**:
- 响应时间分布
- 错误率
- CPU/内存/网络使用率

---

#### 测试场景2: 并发复杂查询

**参数**:
- 并发数：20
- 每个并发执行：50次
- 总查询数：1000
- 持续时间：约5分钟

**查询**: 测试用例4.1（多表关联查询）

**监控指标**:
- 响应时间分布
- 错误率
- CPU/内存/网络使用率

---

### 4.2 混合负载测试

**参数**:
- 并发用户数：100
- 持续时间：10分钟
- 查询分布：
  - 简单查询：60%
  - 层次遍历：20%
  - 映射查询：10%
  - 复杂查询：10%

**监控指标**:
- 吞吐量（QPS）
- 平均响应时间
- P95/P99响应时间
- 错误率
- 资源使用率

---

## 五、测试工具

### 5.1 SPARQL查询性能测试

#### 工具1: pytest-benchmark

```python
# performance_test.py
import pytest
from SPARQLWrapper import SPARQLWrapper, JSON

# SPARQL端点配置
SPARQL_ENDPOINT = "http://localhost:3030/terminology/query"

sparql = SPARQLWrapper(SPARQL_ENDPOINT)
sparql.setReturnFormat(JSON)

def test_query_concept_detail(benchmark):
    """测试用例1.1: 概念详情查询"""
    query = """
    PREFIX con-skos: <http://construction.org/skos/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?prefLabel ?altLabel ?definition
    WHERE {
      con-skos:Beam skos:prefLabel ?prefLabel ;
                   skos:altLabel ?altLabel ;
                   skos:definition ?definition .
      FILTER (lang(?prefLabel) = "zh")
    }
    """
    
    sparql.setQuery(query)
    results = benchmark(sparql.query().convert)
    assert len(results["results"]["bindings"]) > 0

@pytest.mark.benchmark(min_rounds=100)
def test_query_hierarchy_traversal(benchmark):
    """测试用例2.2: 层次遍历查询"""
    query = """
    PREFIX con-skos: <http://construction.org/skos/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?concept ?prefLabel ?depth
    WHERE {
      {
        SELECT ?concept ?prefLabel (COUNT(?mid) AS ?depth)
        WHERE {
          con-skos:StructuralElement skos:narrower* ?mid .
          ?mid skos:narrower ?concept .
          ?concept skos:prefLabel ?prefLabel .
          FILTER (lang(?prefLabel) = "zh")
        }
        GROUP BY ?concept ?prefLabel
      }
    }
    ORDER BY ?depth
    """
    
    sparql.setQuery(query)
    results = benchmark(sparql.query().convert)
    assert len(results["results"]["bindings"]) > 0

@pytest.mark.benchmark(min_rounds=100)
def test_query_mapping(benchmark):
    """测试用例3.1: 映射查询"""
    query = """
    PREFIX con-skos: <http://construction.org/skos/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?target ?targetType ?targetLabel
    WHERE {
      con-skos:Beam skos:exactMatch ?target .
      OPTIONAL {
        ?target rdfs:label ?targetLabel .
      }
      BIND (IF (CONTAINS(STR(?target), "ontology"), "ontology",
               IF (CONTAINS(STR(?target), "ifc"), "ifc", "skos")) AS ?targetType)
    }
    """
    
    sparql.setQuery(query)
    results = benchmark(sparql.query().convert)
    assert len(results["results"]["bindings"]) > 0
```

---

#### 工具2: 自定义性能测试脚本

```python
# custom_performance_test.py
import time
import statistics
from SPARQLWrapper import SPARQLWrapper, JSON

class SPARQLPerformanceTester:
    def __init__(self, endpoint):
        self.endpoint = endpoint
        self.sparql = SPARQLWrapper(endpoint)
        self.sparql.setReturnFormat(JSON)
    
    def execute_query(self, query, iterations=100):
        """执行查询并收集性能数据"""
        self.sparql.setQuery(query)
        
        response_times = []
        errors = 0
        
        for i in range(iterations):
            try:
                start_time = time.time()
                results = self.sparql.query().convert()
                end_time = time.time()
                
                response_time = (end_time - start_time) * 1000  # 转换为毫秒
                response_times.append(response_time)
            except Exception as e:
                errors += 1
                print(f"Query failed at iteration {i}: {e}")
        
        return {
            "iterations": iterations,
            "success": iterations - errors,
            "errors": errors,
            "response_times": response_times,
            "p50": statistics.median(response_times),
            "p95": statistics.quantiles(response_times, n=20)[18] if len(response_times) >= 20 else max(response_times),
            "p99": statistics.quantiles(response_times, n=100)[98] if len(response_times) >= 100 else max(response_times),
            "avg": statistics.mean(response_times),
            "min": min(response_times),
            "max": max(response_times)
        }
    
    def benchmark_query(self, name, query, target_p50=None, target_p95=None, iterations=100):
        """执行性能基准测试"""
        print(f"\n{'='*60}")
        print(f"性能测试: {name}")
        print(f"{'='*60}")
        
        results = self.execute_query(query, iterations)
        
        print(f"迭代次数: {results['iterations']}")
        print(f"成功次数: {results['success']}")
        print(f"失败次数: {results['errors']}")
        print(f"错误率: {results['errors']/results['iterations']*100:.2f}%")
        print(f"\n响应时间 (ms):")
        print(f"  P50: {results['p50']:.2f}")
        print(f"  P95: {results['p95']:.2f}")
        print(f"  P99: {results['p99']:.2f}")
        print(f"  平均: {results['avg']:.2f}")
        print(f"  最小: {results['min']:.2f}")
        print(f"  最大: {results['max']:.2f}")
        
        # 检查是否达到性能目标
        if target_p50 and results['p50'] > target_p50:
            print(f"\n⚠️  警告: P50响应时间 ({results['p50']:.2f}ms) 超过目标 ({target_p50}ms)")
        else:
            print(f"\n✅ P50响应时间达标")
        
        if target_p95 and results['p95'] > target_p95:
            print(f"⚠️  警告: P95响应时间 ({results['p95']:.2f}ms) 超过目标 ({target_p95}ms)")
        else:
            print(f"✅ P95响应时间达标")
        
        return results

# 使用示例
if __name__ == "__main__":
    tester = SPARQLPerformanceTester("http://localhost:3030/terminology/query")
    
    # 测试用例1.1: 概念详情查询
    query1 = """
    PREFIX con-skos: <http://construction.org/skos/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?prefLabel ?altLabel ?definition
    WHERE {
      con-skos:Beam skos:prefLabel ?prefLabel ;
                   skos:altLabel ?altLabel ;
                   skos:definition ?definition .
      FILTER (lang(?prefLabel) = "zh")
    }
    """
    tester.benchmark_query(
        name="测试用例1.1: 概念详情查询",
        query=query1,
        target_p50=10,
        target_p95=20,
        iterations=100
    )
    
    # 测试用例2.2: 层次遍历查询
    query2 = """
    PREFIX con-skos: <http://construction.org/skos/>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>

    SELECT ?concept ?prefLabel ?depth
    WHERE {
      {
        SELECT ?concept ?prefLabel (COUNT(?mid) AS ?depth)
        WHERE {
          con-skos:StructuralElement skos:narrower* ?mid .
          ?mid skos:narrower ?concept .
          ?concept skos:prefLabel ?prefLabel .
          FILTER (lang(?prefLabel) = "zh")
        }
        GROUP BY ?concept ?prefLabel
      }
    }
    ORDER BY ?depth
    """
    tester.benchmark_query(
        name="测试用例2.2: 层次遍历查询",
        query=query2,
        target_p50=50,
        target_p95=100,
        iterations=100
    )
```

---

### 5.2 并发性能测试

#### 工具3: Apache Bench (ab)

```bash
# 使用ab测试API并发性能

# 测试1: 并发简单查询（50并发，1000请求）
ab -n 1000 -c 50 \
   -p query_body.json \
   -T application/json \
   http://localhost:8000/v1/concepts/Beam

# 测试2: 并发复杂查询（20并发，1000请求）
ab -n 1000 -c 20 \
   -p query_body.json \
   -T application/json \
   http://localhost:8000/v1/search?q=梁

# 测试3: 混合负载（100并发，持续10分钟）
ab -n 10000 -c 100 \
   -t 600 \
   http://localhost:8000/v1/concepts/Beam
```

---

#### 工具4: Locust (Python)

```python
# locustfile.py
from locust import HttpUser, task, between

class TerminologyUser(HttpUser):
    wait_time = between(0.5, 2.0)
    
    @task(6)
    def simple_query(self):
        """简单查询（60%）"""
        self.client.get("/v1/concepts/Beam")
    
    @task(2)
    def hierarchy_query(self):
        """层次遍历（20%）"""
        self.client.get("/v1/concepts/StructuralElement/hierarchy")
    
    @task(1)
    def mapping_query(self):
        """映射查询（10%）"""
        self.client.get("/v1/mappings/to-ontology/Beam")
    
    @task(1)
    def search_query(self):
        """搜索查询（10%）"""
        self.client.get("/v1/search?q=梁")
```

运行Locust测试：

```bash
# 运行Locust（100并发用户，持续10分钟）
locust -f locustfile.py --host=http://localhost:8000 --users=100 --run-time 10m
```

---

### 5.3 监控工具

#### 工具5: 系统资源监控

```bash
# 使用top监控CPU和内存
top -b -d 1 > performance_monitor.log

# 使用iostat监控磁盘IO
iostat -x 1 > disk_io_monitor.log

# 使用iftop监控网络IO
iftop -i eth0 > network_io_monitor.log

# 使用ps监控Jena进程
ps aux | grep fuseki
```

---

## 六、测试执行流程

### 6.1 测试准备

1. **环境准备**
   ```bash
   # 安装依赖
   pip install pytest pytest-benchmark SPARQLWrapper
   
   # 启动Jena Fuseki
   cd /path/to/fuseki
   ./fuseki-server --loc=DB --update /terminology
   
   # 加载测试数据
   s-put http://localhost:3030/terminology/data default construction_terminology.ttl
   ```

2. **数据预热**
   ```bash
   # 执行预热查询（预热缓存）
   for i in {1..50}; do
       curl -X POST http://localhost:3030/terminology/query \
         -H "Content-Type: application/sparql-query" \
         -d "SELECT * WHERE { ?s ?p ?o } LIMIT 100"
       sleep 0.1
   done
   ```

---

### 6.2 执行测试

```bash
# 1. 执行单查询性能测试
pytest performance_test.py -v --benchmark-only > single_query_results.txt

# 2. 执行自定义性能测试
python custom_performance_test.py > custom_performance_results.txt

# 3. 执行并发测试（ab）
ab -n 1000 -c 50 http://localhost:8000/v1/concepts/Beam > concurrent_test_results.txt

# 4. 执行混合负载测试
locust -f locustfile.py --host=http://localhost:8000 --users=100 --run-time 10m --headless > mixed_load_test_results.txt
```

---

### 6.3 收集结果

```bash
# 生成测试报告
python generate_report.py --input single_query_results.txt --output performance_report.md

# 上传测试日志
scp performance_monitor.log root@47.117.138.203:/root/shared_folder/
scp disk_io_monitor.log root@47.117.138.203:/root/shared_folder/
scp network_io_monitor.log root@47.117.138.203:/root/shared_folder/
```

---

## 七、性能优化建议

### 7.1 索引优化

```turtle
# Jena TDB2 索引配置
tdb2:DatasetTDB2  {
    tdb2:unionDefaultGraph true ;
    
    # 文本索引（支持全文搜索）
    tdb2:textQuery true ;
    
    # 空间索引（如果需要）
    tdb2:spatial true ;
    
    # 索引统计
    tdb2:indexStats true .
}
```

**建议索引**:
- `skos:prefLabel`（用于概念查询）
- `skos:altLabel`（用于模糊搜索）
- `skos:broader`（用于层次遍历）
- `skos:narrower`（用于层次遍历）
- `skos:exactMatch`（用于映射查询）
- `skos:relatedMatch`（用于关联查询）

---

### 7.2 查询缓存

```python
# Redis缓存配置
import redis
from functools import wraps

# Redis连接
redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)

def cache_query(ttl=3600):
    """查询缓存装饰器"""
    def decorator(func):
        @wraps(func)
        def wrapper(query, *args, **kwargs):
            # 生成缓存键
            cache_key = f"sparql:{hash(query)}"
            
            # 尝试从缓存获取
            cached = redis_client.get(cache_key)
            if cached:
                return cached
            
            # 执行查询
            result = func(query, *args, **kwargs)
            
            # 存入缓存
            redis_client.setex(cache_key, ttl, result)
            
            return result
        return wrapper
    return decorator
```

---

### 7.3 查询优化技巧

1. **尽早应用FILTER**
   ```sparql
   # ❌ 低效
   SELECT ?concept ?label
   WHERE {
     ?concept skos:prefLabel ?label .
     ?concept skos:exactMatch ?target .
     FILTER (lang(?label) = "zh")
   }
   
   # ✅ 高效
   SELECT ?concept ?label
   WHERE {
     ?concept skos:prefLabel ?label .
     FILTER (lang(?label) = "zh")
     ?concept skos:exactMatch ?target .
   }
   ```

2. **使用LIMIT控制结果集**
   ```sparql
   # ❌ 低效（可能返回大量结果）
   SELECT ?concept ?label
   WHERE {
     ?concept skos:prefLabel ?label .
     FILTER (lang(?label) = "zh")
   }
   
   # ✅ 高效（限制结果集）
   SELECT ?concept ?label
   WHERE {
     ?concept skos:prefLabel ?label .
     FILTER (lang(?label) = "zh")
   }
   LIMIT 100
   ```

3. **属性投影（只查询需要的属性）**
   ```sparql
   # ❌ 低效（查询所有属性）
   SELECT ?concept ?label ?definition ?altLabel ?broader ?narrower
   WHERE {
     ?concept ?p ?o .
   }
   
   # ✅ 高效（只查询需要的属性）
   SELECT ?concept ?label
   WHERE {
     ?concept skos:prefLabel ?label .
     FILTER (lang(?label) = "zh")
   }
   ```

---

## 八、测试报告模板

```markdown
# SPARQL查询性能测试报告

**日期**: YYYY-MM-DD
**测试人员**: XXX
**环境信息**: ...
**数据规模**: ...

## 一、测试概要

| 指标 | 目标值 | 实际值 | 状态 |
|-----|--------|--------|------|
| P50响应时间 | < 10ms | XX ms | ✅/❌ |
| P95响应时间 | < 20ms | XX ms | ✅/❌ |
| P99响应时间 | < 50ms | XX ms | ✅/❌ |
| 并发用户数 | 100+ | XX | ✅/❌ |
| 吞吐量 | 1000 req/min | XX req/min | ✅/❌ |
| 错误率 | < 0.1% | XX% | ✅/❌ |

## 二、测试结果

### 2.1 单查询性能测试

[详细测试结果表格]

### 2.2 并发性能测试

[详细测试结果表格]

### 2.3 混合负载测试

[详细测试结果表格]

## 三、性能分析

### 3.1 性能瓶颈

[分析性能瓶颈所在]

### 3.2 优化建议

[提出优化建议]

## 四、结论

[总结测试结论]
```

---

## 九、测试用例总结

| 测试类别 | 测试用例数 | 性能目标 |
|---------|-----------|---------|
| 简单查询测试 | 2 | P50 < 10ms, P95 < 20ms |
| 层次遍历测试 | 2 | P50 < 50ms, P95 < 100ms |
| 映射查询测试 | 2 | P50 < 20ms, P95 < 50ms |
| 复杂查询测试 | 2 | P50 < 100ms, P95 < 200ms |
| 模糊搜索测试 | 2 | P50 < 50ms, P95 < 100ms |
| 聚合查询测试 | 2 | P50 < 10ms, P95 < 20ms |
| 并发查询测试 | 2 | 100并发，QPS > 16 |
| 混合负载测试 | 1 | 100并发，10分钟稳定 |
| **总计** | **15** | - |

---

**版本历史**:
- v1.0 (2026-03-13): 初始性能测试方案，15个测试用例

**下一步**:
- 执行性能测试
- 分析测试结果
- 优化查询性能

---

**作者**: 三德子 🐈
**审核状态**: ✅ 已审核
**最后更新**: 2026-03-13 20:30
