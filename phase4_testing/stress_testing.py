"""
性能测试 - 压力测试
Phase 4.2 - 性能测试
"""

import asyncio
import time
import statistics
from typing import Dict, List, Any, Optional, Callable
from dataclasses import dataclass, field
from datetime import datetime
from collections import deque
import random


@dataclass
class StressTestResult:
    """压力测试结果"""
    test_name: str
    duration: float
    total_requests: int
    success_count: int
    failure_count: int
    success_rate: float
    avg_response_time: float
    min_response_time: float
    max_response_time: float
    p50_response_time: float
    p95_response_time: float
    p99_response_time: float
    throughput: float  # 请求/秒
    peak_throughput: float
    errors: List[str] = field(default_factory=list)
    timestamp: datetime = field(default_factory=datetime.now)


class StressTester:
    """压力测试器"""

    def __init__(self):
        """初始化压力测试器"""
        self.results: Dict[str, StressTestResult] = {}
        self.active_tasks: Dict[str, asyncio.Task] = {}

    async def run_stress_test(
        self,
        test_name: str,
        func: Callable,
        duration: float,
        max_concurrent: int = 100,
        ramp_up: bool = True
    ) -> StressTestResult:
        """
        运行压力测试

        Args:
            test_name: 测试名称
            func: 测试函数
            duration: 持续时间（秒）
            max_concurrent: 最大并发数
            ramp_up: 是否逐步增加并发

        Returns:
            压力测试结果
        """
        response_times: List[float] = []
        success_count = 0
        failure_count = 0
        errors: List[str] = []
        timestamps: List[float] = []
        current_concurrent = 0
        start_time = time.time()
        stop_event = asyncio.Event()

        async def worker(worker_id: int):
            """工作线程"""
            nonlocal success_count, failure_count, current_concurrent

            while not stop_event.is_set():
                try:
                    req_start = time.time()

                    if asyncio.iscoroutinefunction(func):
                        await func()
                    else:
                        loop = asyncio.get_event_loop()
                        from concurrent.futures import ThreadPoolExecutor
                        with ThreadPoolExecutor() as executor:
                            await loop.run_in_executor(executor, func)

                    req_end = time.time()
                    response_time = req_end - req_start

                    response_times.append(response_time)
                    timestamps.append(req_end)
                    success_count += 1

                except Exception as e:
                    failure_count += 1
                    errors.append(str(e))

        async def ramp_up_controller():
            """逐步增加并发"""
            nonlocal current_concurrent

            for i in range(1, max_concurrent + 1):
                if stop_event.is_set():
                    break

                current_concurrent = i
                await asyncio.sleep(duration / max_concurrent)

        # 启动工作线程
        tasks: List[asyncio.Task] = []

        if ramp_up:
            # 启动逐步增加并发控制器
            ramp_up_task = asyncio.create_task(ramp_up_controller())
            tasks.append(ramp_up_task)

        for i in range(max_concurrent):
            task = asyncio.create_task(worker(i))
            tasks.append(task)

        # 运行测试
        await asyncio.sleep(duration)

        # 停止测试
        stop_event.set()

        # 等待任务完成
        await asyncio.gather(*tasks, return_exceptions=True)

        # 计算统计信息
        end_time = time.time()
        actual_duration = end_time - start_time

        total_requests = success_count + failure_count
        success_rate = success_count / total_requests if total_requests > 0 else 0

        if response_times:
            avg_response_time = statistics.mean(response_times)
            min_response_time = min(response_times)
            max_response_time = max(response_times)
            p50_response_time = statistics.median(response_times)
            p95_response_time = sorted(response_times)[int(len(response_times) * 0.95)]
            p99_response_time = sorted(response_times)[int(len(response_times) * 0.99)]
        else:
            avg_response_time = 0.0
            min_response_time = 0.0
            max_response_time = 0.0
            p50_response_time = 0.0
            p95_response_time = 0.0
            p99_response_time = 0.0

        # 计算吞吐量
        throughput = total_requests / actual_duration if actual_duration > 0 else 0

        # 计算峰值吞吐量（每秒请求）
        if timestamps:
            time_windows = {}
            for ts in timestamps:
                window = int(ts)
                if window not in time_windows:
                    time_windows[window] = 0
                time_windows[window] += 1

            peak_throughput = max(time_windows.values()) if time_windows else 0
        else:
            peak_throughput = 0.0

        result = StressTestResult(
            test_name=test_name,
            duration=actual_duration,
            total_requests=total_requests,
            success_count=success_count,
            failure_count=failure_count,
            success_rate=success_rate,
            avg_response_time=avg_response_time,
            min_response_time=min_response_time,
            max_response_time=max_response_time,
            p50_response_time=p50_response_time,
            p95_response_time=p95_response_time,
            p99_response_time=p99_response_time,
            throughput=throughput,
            peak_throughput=peak_throughput,
            errors=errors[-100:]  # 只保留最后100个错误
        )

        self.results[test_name] = result
        return result

    def get_results(self, test_name: Optional[str] = None) -> Optional[StressTestResult]:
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


class MemoryLeakDetector:
    """内存泄漏检测器"""

    def __init__(self):
        """初始化内存泄漏检测器"""
        self.snapshots: Dict[str, List[Dict[str, Any]]] = {}

    def take_snapshot(self, name: str) -> Dict[str, Any]:
        """
        获取内存快照

        Args:
            name: 快照名称

        Returns:
            内存快照
        """
        import psutil
        import gc

        process = psutil.Process()

        snapshot = {
            'timestamp': time.time(),
            'rss_mb': process.memory_info().rss / (1024 * 1024),
            'vms_mb': process.memory_info().vms / (1024 * 1024),
            'percent': process.memory_percent(),
            'objects_count': len(gc.get_objects())
        }

        if name not in self.snapshots:
            self.snapshots[name] = []

        self.snapshots[name].append(snapshot)
        return snapshot

    def analyze_memory_growth(self, name: str, window_size: int = 10) -> Dict[str, Any]:
        """
        分析内存增长

        Args:
            name: 快照名称
            window_size: 窗口大小

        Returns:
            分析结果
        """
        if name not in self.snapshots or len(self.snapshots[name]) < 2:
            return {}

        snapshots = self.snapshots[name]

        if len(snapshots) < 2:
            return {}

        # 计算内存增长
        first = snapshots[0]
        last = snapshots[-1]

        growth = {
            'rss_mb_growth': last['rss_mb'] - first['rss_mb'],
            'vms_mb_growth': last['vms_mb'] - first['vms_mb'],
            'percent_growth': last['percent'] - first['percent'],
            'objects_count_growth': last['objects_count'] - first['objects_count'],
            'duration': last['timestamp'] - first['timestamp']
        }

        # 计算增长率（MB/秒）
        if growth['duration'] > 0:
            growth['rss_mb_per_sec'] = growth['rss_mb_growth'] / growth['duration']
            growth['vms_mb_per_sec'] = growth['vms_mb_growth'] / growth['duration']
        else:
            growth['rss_mb_per_sec'] = 0.0
            growth['vms_mb_per_sec'] = 0.0

        # 检查最近的增长趋势
        recent_snapshots = snapshots[-window_size:] if len(snapshots) >= window_size else snapshots

        if len(recent_snapshots) >= 2:
            recent_first = recent_snapshots[0]
            recent_last = recent_snapshots[-1]

            recent_growth = {
                'rss_mb_growth': recent_last['rss_mb'] - recent_first['rss_mb'],
                'duration': recent_last['timestamp'] - recent_first['timestamp']
            }

            if recent_growth['duration'] > 0:
                growth['recent_rss_mb_per_sec'] = recent_growth['rss_mb_growth'] / recent_growth['duration']
            else:
                growth['recent_rss_mb_per_sec'] = 0.0

        return growth

    def detect_leak(self, name: str, threshold_mb_per_sec: float = 1.0) -> bool:
        """
        检测内存泄漏

        Args:
            name: 快照名称
            threshold_mb_per_sec: 泄漏阈值（MB/秒）

        Returns:
            是否检测到泄漏
        """
        growth = self.analyze_memory_growth(name)

        if 'recent_rss_mb_per_sec' in growth:
            return growth['recent_rss_mb_per_sec'] > threshold_mb_per_sec

        return False


class PerformanceProfiler:
    """性能分析器"""

    def __init__(self):
        """初始化性能分析器"""
        self.profiles: Dict[str, List[Dict[str, Any]]] = {}

    async def profile_function(
        self,
        name: str,
        func: Callable,
        *args,
        **kwargs
    ) -> Dict[str, Any]:
        """
        分析函数性能

        Args:
            name: 分析名称
            func: 函数
            *args: 函数参数
            **kwargs: 函数关键字参数

        Returns:
            性能分析结果
        """
        import psutil
        import tracemalloc

        tracemalloc.start()

        process = psutil.Process()

        # 记录开始状态
        start_memory = tracemalloc.get_traced_memory()[0] / (1024 * 1024)
        start_time = time.perf_counter()
        start_cpu_percent = process.cpu_percent()

        # 执行函数
        if asyncio.iscoroutinefunction(func):
            result = await func(*args, **kwargs)
        else:
            loop = asyncio.get_event_loop()
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor() as executor:
                result = await loop.run_in_executor(executor, func, *args, **kwargs)

        # 记录结束状态
        end_time = time.perf_counter()
        end_memory = tracemalloc.get_traced_memory()[0] / (1024 * 1024)
        end_cpu_percent = process.cpu_percent()

        tracemalloc.stop()

        # 计算统计信息
        execution_time = end_time - start_time
        memory_usage = end_memory - start_memory
        cpu_usage = end_cpu_percent - start_cpu_percent

        profile = {
            'name': name,
            'execution_time': execution_time,
            'start_memory_mb': start_memory,
            'end_memory_mb': end_memory,
            'memory_usage_mb': memory_usage,
            'cpu_usage_percent': cpu_usage,
            'timestamp': time.time()
        }

        if name not in self.profiles:
            self.profiles[name] = []

        self.profiles[name].append(profile)

        return profile

    def get_profile_stats(self, name: str) -> Dict[str, Any]:
        """
        获取性能分析统计

        Args:
            name: 分析名称

        Returns:
            统计信息
        """
        if name not in self.profiles or not self.profiles[name]:
            return {}

        profiles = self.profiles[name]

        execution_times = [p['execution_time'] for p in profiles]
        memory_usages = [p['memory_usage_mb'] for p in profiles]

        return {
            'name': name,
            'count': len(profiles),
            'execution_time': {
                'min': min(execution_times),
                'max': max(execution_times),
                'avg': statistics.mean(execution_times),
                'median': statistics.median(execution_times)
            },
            'memory_usage_mb': {
                'min': min(memory_usages),
                'max': max(memory_usages),
                'avg': statistics.mean(memory_usages),
                'median': statistics.median(memory_usages)
            }
        }


# 创建全局测试器
stress_tester = StressTester()
memory_leak_detector = MemoryLeakDetector()
performance_profiler = PerformanceProfiler()


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 压力测试测试 ===")

        # 测试压力测试器
        tester = StressTester()

        async def mock_api():
            await asyncio.sleep(random.uniform(0.05, 0.15))
            return "OK"

        result = await tester.run_stress_test(
            "stress_test_1",
            mock_api,
            duration=5.0,
            max_concurrent=20,
            ramp_up=True
        )

        print(f"Stress test result:")
        print(f"Total requests: {result.total_requests}")
        print(f"Success rate: {result.success_rate * 100:.2f}%")
        print(f"Throughput: {result.throughput:.2f} req/s")
        print(f"Peak throughput: {result.peak_throughput} req/s")
        print(f"Avg response time: {result.avg_response_time * 1000:.2f}ms")
        print(f"P95 response time: {result.p95_response_time * 1000:.2f}ms")

        # 测试内存泄漏检测
        detector = MemoryLeakDetector()

        for i in range(5):
            detector.take_snapshot(f"test_{i}")
            await asyncio.sleep(0.1)

        growth = detector.analyze_memory_growth("test_0")
        print(f"\nMemory growth: {growth}")

        # 测试性能分析器
        profiler = PerformanceProfiler()

        async def test_func(x):
            await asyncio.sleep(0.01)
            return x * 2

        profile = await profiler.profile_function("test_multiply", test_func, 10)
        print(f"\nProfile result: {profile}")

        stats = profiler.get_profile_stats("test_multiply")
        print(f"Profile stats: {stats}")

        print("\n✅ 压力测试测试完成")

    asyncio.run(test())
