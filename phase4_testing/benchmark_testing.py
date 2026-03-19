"""
性能测试 - 基准测试
Phase 4.2 - 性能测试
"""

import asyncio
import time
import statistics
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from datetime import datetime
import json


@dataclass
class BenchmarkResult:
    """基准测试结果"""
    test_name: str
    iterations: int
    total_time: float
    min_time: float
    max_time: float
    avg_time: float
    median_time: float
    p95_time: float
    p99_time: float
    std_dev: float
    ops_per_sec: float
    timestamp: datetime = field(default_factory=datetime.now)


@dataclass
class TestMetrics:
    """测试指标"""
    success_count: int = 0
    failure_count: int = 0
    total_requests: int = 0
    success_rate: float = 0.0
    avg_response_time: float = 0.0
    min_response_time: float = float('inf')
    max_response_time: float = 0.0
    p50_response_time: float = 0.0
    p95_response_time: float = 0.0
    p99_response_time: float = 0.0


class BenchmarkSuite:
    """基准测试套件"""

    def __init__(self, name: str = "Default Suite"):
        """
        初始化基准测试套件

        Args:
            name: 测试套件名称
        """
        self.name = name
        self.results: Dict[str, BenchmarkResult] = {}
        self.setup_func: Optional[Callable] = None
        self.teardown_func: Optional[Callable] = None

    def set_setup(self, setup_func: Callable) -> None:
        """
        设置测试前置函数

        Args:
            setup_func: 前置函数
        """
        self.setup_func = setup_func

    def set_teardown(self, teardown_func: Callable) -> None:
        """
        设置测试后置函数

        Args:
            teardown_func: 后置函数
        """
        self.teardown_func = teardown_func

    async def run_benchmark(
        self,
        test_name: str,
        func: Callable,
        iterations: int = 100,
        warmup: int = 10,
        *args,
        **kwargs
    ) -> BenchmarkResult:
        """
        运行基准测试

        Args:
            test_name: 测试名称
            func: 测试函数
            iterations: 迭代次数
            warmup: 预热次数
            *args: 函数参数
            **kwargs: 函数关键字参数

        Returns:
            基准测试结果
        """
        # 执行前置函数
        if self.setup_func:
            await self.setup_func()

        try:
            # 预热
            for _ in range(warmup):
                if asyncio.iscoroutinefunction(func):
                    await func(*args, **kwargs)
                else:
                    func(*args, **kwargs)

            # 执行基准测试
            execution_times = []

            for _ in range(iterations):
                start_time = time.perf_counter()

                if asyncio.iscoroutinefunction(func):
                    await func(*args, **kwargs)
                else:
                    func(*args, **kwargs)

                end_time = time.perf_counter()
                execution_times.append(end_time - start_time)

            # 计算统计信息
            total_time = sum(execution_times)
            min_time = min(execution_times)
            max_time = max(execution_times)
            avg_time = total_time / iterations
            median_time = statistics.median(execution_times)
            p95_time = sorted(execution_times)[int(iterations * 0.95)]
            p99_time = sorted(execution_times)[int(iterations * 0.99)]
            std_dev = statistics.stdev(execution_times)
            ops_per_sec = iterations / total_time if total_time > 0 else 0

            result = BenchmarkResult(
                test_name=test_name,
                iterations=iterations,
                total_time=total_time,
                min_time=min_time,
                max_time=max_time,
                avg_time=avg_time,
                median_time=median_time,
                p95_time=p95_time,
                p99_time=p99_time,
                std_dev=std_dev,
                ops_per_sec=ops_per_sec
            )

            self.results[test_name] = result
            return result

        finally:
            # 执行后置函数
            if self.teardown_func:
                await self.teardown_func()

    def get_results(self, test_name: Optional[str] = None) -> Optional[BenchmarkResult]:
        """
        获取测试结果

        Args:
            test_name: 测试名称，不指定则返回所有结果

        Returns:
            测试结果
        """
        if test_name:
            return self.results.get(test_name)
        return self.results

    def compare_results(
        self,
        test_name1: str,
        test_name2: str
    ) -> Dict[str, Any]:
        """
        比较两个测试结果

        Args:
            test_name1: 测试名称1
            test_name2: 测试名称2

        Returns:
            比较结果
        """
        result1 = self.results.get(test_name1)
        result2 = self.results.get(test_name2)

        if not result1 or not result2:
            raise ValueError("One or both test results not found")

        improvement = (result1.avg_time - result2.avg_time) / result1.avg_time * 100

        return {
            'test1': result1.__dict__,
            'test2': result2.__dict__,
            'improvement_percent': improvement,
            'faster': improvement > 0
        }

    def export_results(self, filepath: str) -> None:
        """
        导出测试结果

        Args:
            filepath: 文件路径
        """
        with open(filepath, 'w', encoding='utf-8') as f:
            results_data = {
                name: {
                    'test_name': result.test_name,
                    'iterations': result.iterations,
                    'total_time': result.total_time,
                    'min_time': result.min_time,
                    'max_time': result.max_time,
                    'avg_time': result.avg_time,
                    'median_time': result.median_time,
                    'p95_time': result.p95_time,
                    'p99_time': result.p99_time,
                    'std_dev': result.std_dev,
                    'ops_per_sec': result.ops_per_sec,
                    'timestamp': result.timestamp.isoformat()
                }
                for name, result in self.results.items()
            }

            json.dump(results_data, f, indent=2, ensure_ascii=False)


class LoadTester:
    """负载测试器"""

    def __init__(self):
        """初始化负载测试器"""
        self.metrics: TestMetrics = TestMetrics()
        self.response_times: List[float] = []

    async def run_load_test(
        self,
        func: Callable,
        concurrent_users: int,
        requests_per_user: int,
        ramp_up_time: float = 0.0
    ) -> TestMetrics:
        """
        运行负载测试

        Args:
            func: 测试函数
            concurrent_users: 并发用户数
            requests_per_user: 每个用户的请求数
            ramp_up_time: 启动时间（秒）

        Returns:
            测试指标
        """
        self.metrics = TestMetrics()
        self.response_times = []

        async def user_task(user_id: int):
            """用户任务"""
            # 启动延迟
            if ramp_up_time > 0:
                delay = (user_id / concurrent_users) * ramp_up_time
                await asyncio.sleep(delay)

            for _ in range(requests_per_user):
                try:
                    start_time = time.time()

                    if asyncio.iscoroutinefunction(func):
                        await func()
                    else:
                        loop = asyncio.get_event_loop()
                        from concurrent.futures import ThreadPoolExecutor
                        with ThreadPoolExecutor() as executor:
                            await loop.run_in_executor(executor, func)

                    end_time = time.time()
                    response_time = end_time - start_time

                    self.response_times.append(response_time)
                    self.metrics.success_count += 1

                except Exception as e:
                    self.metrics.failure_count += 1

        # 创建并发用户任务
        tasks = [user_task(i) for i in range(concurrent_users)]

        # 等待所有任务完成
        await asyncio.gather(*tasks, return_exceptions=True)

        # 计算指标
        self.metrics.total_requests = self.metrics.success_count + self.metrics.failure_count
        self.metrics.success_rate = self.metrics.success_count / self.metrics.total_requests if self.metrics.total_requests > 0 else 0

        if self.response_times:
            self.metrics.avg_response_time = statistics.mean(self.response_times)
            self.metrics.min_response_time = min(self.response_times)
            self.metrics.max_response_time = max(self.response_times)
            self.metrics.p50_response_time = statistics.median(self.response_times)
            self.metrics.p95_response_time = sorted(self.response_times)[int(len(self.response_times) * 0.95)]
            self.metrics.p99_response_time = sorted(self.response_times)[int(len(self.response_times) * 0.99)]

        return self.metrics

    def get_metrics(self) -> TestMetrics:
        """
        获取测试指标

        Returns:
            测试指标
        """
        return self.metrics

    def get_percentile(self, percentile: float) -> float:
        """
        获取指定百分位响应时间

        Args:
            percentile: 百分位（0-100）

        Returns:
            响应时间
        """
        if not self.response_times:
            return 0.0

        return sorted(self.response_times)[int(len(self.response_times) * percentile / 100)]


class APITester:
    """API测试器"""

    def __init__(self):
        """初始化API测试器"""
        self.results: Dict[str, TestMetrics] = {}

    async def test_endpoint(
        self,
        endpoint: str,
        method: str = "GET",
        data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: float = 30.0
    ) -> Dict[str, Any]:
        """
        测试API端点

        Args:
            endpoint: 端点URL
            method: HTTP方法
            data: 请求数据
            headers: 请求头
            timeout: 超时时间

        Returns:
            测试结果
        """
        import aiohttp

        start_time = time.time()
        status_code = None
        response_data = None
        error = None

        try:
            async with aiohttp.ClientSession() as session:
                async with session.request(
                    method=method,
                    url=endpoint,
                    json=data,
                    headers=headers,
                    timeout=aiohttp.ClientTimeout(total=timeout)
                ) as response:
                    status_code = response.status

                    if response.headers.get('Content-Type', '').startswith('application/json'):
                        response_data = await response.json()
                    else:
                        response_data = await response.text()

            response_time = time.time() - start_time
            success = 200 <= status_code < 300

            return {
                'endpoint': endpoint,
                'method': method,
                'status_code': status_code,
                'response_time': response_time,
                'success': success,
                'data': response_data,
                'error': None
            }

        except Exception as e:
            response_time = time.time() - start_time
            return {
                'endpoint': endpoint,
                'method': method,
                'status_code': None,
                'response_time': response_time,
                'success': False,
                'data': None,
                'error': str(e)
            }

    async def test_multiple_endpoints(
        self,
        endpoints: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        测试多个API端点

        Args:
            endpoints: 端点配置列表

        Returns:
            测试结果列表
        """
        tasks = [
            self.test_endpoint(
                endpoint=ep['url'],
                method=ep.get('method', 'GET'),
                data=ep.get('data'),
                headers=ep.get('headers'),
                timeout=ep.get('timeout', 30.0)
            )
            for ep in endpoints
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        return [
            result if not isinstance(result, Exception) else {
                'endpoint': endpoints[i]['url'],
                'success': False,
                'error': str(result)
            }
            for i, result in enumerate(results)
        ]


# 创建全局测试器
benchmark_suite = BenchmarkSuite(name="Construction Knowledge Base")
load_tester = LoadTester()
api_tester = APITester()


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 基准测试测试 ===")

        # 测试基准测试套件
        suite = BenchmarkSuite(name="Test Suite")

        async def test_function(x):
            await asyncio.sleep(0.01)
            return x * 2

        result = await suite.run_benchmark(
            "test_multiply",
            test_function,
            iterations=50,
            warmup=5,
            10
        )

        print(f"Benchmark result: {result.test_name}")
        print(f"Avg time: {result.avg_time * 1000:.2f}ms")
        print(f"Ops/sec: {result.ops_per_sec:.2f}")

        # 测试负载测试
        tester = LoadTester()

        async def mock_api_call():
            await asyncio.sleep(0.1)
            return "OK"

        metrics = await tester.run_load_test(
            mock_api_call,
            concurrent_users=10,
            requests_per_user=5
        )

        print(f"\nLoad test metrics:")
        print(f"Success rate: {metrics.success_rate * 100:.2f}%")
        print(f"Avg response time: {metrics.avg_response_time * 1000:.2f}ms")
        print(f"P95 response time: {metrics.p95_response_time * 1000:.2f}ms")

        print("\n✅ 基准测试测试完成")

    asyncio.run(test())
