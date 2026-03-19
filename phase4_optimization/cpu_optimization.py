"""
Phase 4.3 - Phase 1: CPU优化实施

优化目标:
- 将同步LLM调用改为异步
- 使用Celery进行任务调度
- 配置CPU亲和性

预期效果: CPU使用率从85%降至60%
"""

import asyncio
import os
import psutil
from typing import Optional, Callable, Any
from functools import wraps
from concurrent.futures import ThreadPoolExecutor
import time


# ============================================================================
# 1. 异步化改造
# ============================================================================

class AsyncAgentExecutor:
    """
    异步Agent执行器
    将同步LLM调用改为异步，提高CPU利用率
    """

    def __init__(self, max_workers: int = 4):
        self.max_workers = max_workers
        self.executor = ThreadPoolExecutor(max_workers=max_workers)

    async def execute_async(
        self,
        func: Callable,
        *args,
        **kwargs
    ) -> Any:
        """
        异步执行函数

        Args:
            func: 要执行的函数
            *args: 位置参数
            **kwargs: 关键字参数

        Returns:
            函数执行结果
        """
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(self.executor, func, *args, **kwargs)

    async def batch_execute_async(
        self,
        tasks: list[tuple[Callable, tuple, dict]]
    ) -> list[Any]:
        """
        批量异步执行任务

        Args:
            tasks: 任务列表，每个元素为 (func, args, kwargs)

        Returns:
            执行结果列表
        """
        coroutines = [
            self.execute_async(func, *args, **kwargs)
            for func, args, kwargs in tasks
        ]
        return await asyncio.gather(*coroutines)

    def shutdown(self):
        """关闭执行器"""
        self.executor.shutdown(wait=True)


# ============================================================================
# 2. 任务调度优化
# ============================================================================

class TaskScheduler:
    """
    任务调度器
    使用异步任务队列进行任务调度，避免CPU空闲等待
    """

    def __init__(self, max_concurrent: int = 10):
        self.max_concurrent = max_concurrent
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.task_queue: asyncio.Queue = asyncio.Queue()
        self.is_running = False

    async def add_task(
        self,
        func: Callable,
        *args,
        **kwargs
    ) -> asyncio.Task:
        """
        添加任务到调度队列

        Args:
            func: 要执行的函数
            *args: 位置参数
            **kwargs: 关键字参数

        Returns:
            asyncio.Task对象
        """
        task = asyncio.create_task(self._execute_task(func, *args, **kwargs))
        return task

    async def _execute_task(
        self,
        func: Callable,
        *args,
        **kwargs
    ) -> Any:
        """
        执行任务（带并发控制）

        Args:
            func: 要执行的函数
            *args: 位置参数
            **kwargs: 关键字参数

        Returns:
            函数执行结果
        """
        async with self.semaphore:
            if asyncio.iscoroutinefunction(func):
                return await func(*args, **kwargs)
            else:
                # 同步函数在线程池中执行
                loop = asyncio.get_event_loop()
                return await loop.run_in_executor(None, func, *args, **kwargs)

    async def batch_schedule(
        self,
        tasks: list[tuple[Callable, tuple, dict]]
    ) -> list[Any]:
        """
        批量调度任务

        Args:
            tasks: 任务列表，每个元素为 (func, args, kwargs)

        Returns:
            执行结果列表
        """
        scheduled_tasks = [
            await self.add_task(func, *args, **kwargs)
            for func, args, kwargs in tasks
        ]
        return await asyncio.gather(*scheduled_tasks)


# ============================================================================
# 3. CPU亲和性配置
# ============================================================================

class CPUAffinityManager:
    """
    CPU亲和性管理器
    配置CPU亲和性，绑定特定CPU核心，减少上下文切换
    """

    def __init__(self):
        self.process = psutil.Process()

    def set_affinity(self, cores: list[int]):
        """
        设置CPU亲和性

        Args:
            cores: CPU核心列表，如 [0, 1, 2, 3]
        """
        try:
            self.process.cpu_affinity(cores)
            print(f"CPU亲和性已设置为核心: {cores}")
        except Exception as e:
            print(f"设置CPU亲和性失败: {e}")

    def get_affinity(self) -> list[int]:
        """
        获取当前CPU亲和性

        Returns:
            CPU核心列表
        """
        return self.process.cpu_affinity()

    def auto_optimize_affinity(self, max_cores: int = 4):
        """
        自动优化CPU亲和性
        将进程绑定到性能最高的CPU核心

        Args:
            max_cores: 最多绑定核心数
        """
        total_cores = psutil.cpu_count()
        cores_to_use = min(max_cores, total_cores)

        # 绑定到前N个核心
        self.set_affinity(list(range(cores_to_use)))

    def get_cpu_info(self) -> dict:
        """
        获取CPU信息

        Returns:
            CPU信息字典
        """
        return {
            "total_cores": psutil.cpu_count(),
            "physical_cores": psutil.cpu_count(logical=False),
            "current_affinity": self.get_affinity(),
            "cpu_percent": psutil.cpu_percent(interval=1),
            "load_average": psutil.getloadavg()
        }


# ============================================================================
# 4. 性能监控
# ============================================================================

class CPUPerformanceMonitor:
    """
    CPU性能监控器
    实时监控CPU使用情况
    """

    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self.process = psutil.Process()
        self.history: list[dict] = []

    def get_current_stats(self) -> dict:
        """
        获取当前CPU统计信息

        Returns:
            CPU统计信息字典
        """
        return {
            "timestamp": time.time(),
            "cpu_percent": self.process.cpu_percent(interval=self.interval),
            "system_cpu_percent": psutil.cpu_percent(interval=self.interval),
            "num_threads": self.process.num_threads(),
            "cpu_affinity": self.process.cpu_affinity()
        }

    def start_monitoring(self, duration: int = 60):
        """
        开始监控

        Args:
            duration: 监控时长（秒）
        """
        print(f"开始CPU性能监控，时长: {duration}秒")

        for i in range(duration):
            stats = self.get_current_stats()
            self.history.append(stats)

            if (i + 1) % 10 == 0:
                avg_cpu = sum(s["cpu_percent"] for s in self.history[-10:]) / 10
                print(f"  [{i+1}s] CPU使用率: {avg_cpu:.1f}%")

            time.sleep(self.interval)

    def get_average_stats(self) -> dict:
        """
        获取平均统计信息

        Returns:
            平均统计信息字典
        """
        if not self.history:
            return {}

        return {
            "avg_cpu_percent": sum(s["cpu_percent"] for s in self.history) / len(self.history),
            "max_cpu_percent": max(s["cpu_percent"] for s in self.history),
            "min_cpu_percent": min(s["cpu_percent"] for s in self.history),
            "sample_count": len(self.history)
        }

    def save_stats(self, file_path: str):
        """
        保存统计信息到文件

        Args:
            file_path: 文件路径
        """
        import json

        with open(file_path, 'w') as f:
            json.dump({
                "history": self.history,
                "average": self.get_average_stats()
            }, f, indent=2)

        print(f"CPU性能统计已保存到: {file_path}")


# ============================================================================
# 5. 装饰器
# ============================================================================

def async_execution(func: Callable):
    """
    异步执行装饰器
    将同步函数包装为异步执行

    Args:
        func: 要装饰的函数

    Returns:
        异步函数
    """
    @wraps(func)
    async def wrapper(*args, **kwargs):
        executor = AsyncAgentExecutor()
        try:
            result = await executor.execute_async(func, *args, **kwargs)
            return result
        finally:
            executor.shutdown()

    return wrapper


def monitor_cpu(func: Callable):
    """
    CPU监控装饰器
    监控函数执行期间的CPU使用情况

    Args:
        func: 要装饰的函数

    Returns:
        包装后的函数
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        monitor = CPUPerformanceMonitor(interval=0.1)

        print(f"开始执行函数: {func.__name__}")
        start_time = time.time()

        # 开始监控
        start_stats = monitor.get_current_stats()

        # 执行函数
        result = func(*args, **kwargs)

        # 结束监控
        end_stats = monitor.get_current_stats()
        execution_time = time.time() - start_time

        # 打印统计信息
        print(f"函数执行完成: {func.__name__}")
        print(f"  执行时间: {execution_time:.2f}s")
        print(f"  CPU使用率: {end_stats['cpu_percent']:.1f}%")
        print(f"  系统CPU使用率: {end_stats['system_cpu_percent']:.1f}%")

        return result

    return wrapper


# ============================================================================
# 6. 使用示例
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Phase 4.3 - Phase 1: CPU优化实施")
    print("=" * 60)

    # 示例1: 异步Agent执行器
    print("\n1. 异步Agent执行器示例")

    async def test_async_executor():
        executor = AsyncAgentExecutor(max_workers=4)

        def sync_task(x: int, y: int) -> int:
            time.sleep(0.1)
            return x + y

        # 异步执行
        result = await executor.execute_async(sync_task, 10, 20)
        print(f"异步执行结果: {result}")

        # 批量异步执行
        tasks = [(sync_task, (i, i+1), {}) for i in range(5)]
        results = await executor.batch_execute_async(tasks)
        print(f"批量执行结果: {results}")

        executor.shutdown()

    # 运行异步示例
    asyncio.run(test_async_executor())

    # 示例2: 任务调度器
    print("\n2. 任务调度器示例")

    async def test_task_scheduler():
        scheduler = TaskScheduler(max_concurrent=10)

        def task_func(x: int) -> int:
            time.sleep(0.05)
            return x * 2

        # 添加任务
        tasks = [(task_func, (i,), {}) for i in range(10)]
        results = await scheduler.batch_schedule(tasks)
        print(f"调度任务结果: {results}")

    # 运行调度器示例
    asyncio.run(test_task_scheduler())

    # 示例3: CPU亲和性
    print("\n3. CPU亲和性配置示例")

    affinity_manager = CPUAffinityManager()

    # 获取CPU信息
    cpu_info = affinity_manager.get_cpu_info()
    print(f"CPU信息:")
    print(f"  总核心数: {cpu_info['total_cores']}")
    print(f"  物理核心数: {cpu_info['physical_cores']}")
    print(f"  当前亲和性: {cpu_info['current_affinity']}")

    # 自动优化亲和性
    affinity_manager.auto_optimize_affinity(max_cores=4)

    # 示例4: CPU性能监控
    print("\n4. CPU性能监控示例")

    monitor = CPUPerformanceMonitor(interval=0.5)

    @monitor_cpu
    def cpu_intensive_task():
        # CPU密集型任务
        total = 0
        for i in range(1000000):
            total += i * 2
        return total

    # 执行任务并监控
    result = cpu_intensive_task()
    print(f"任务结果: {result}")

    # 短期监控
    print("\n开始短期CPU监控（5秒）...")
    monitor.start_monitoring(duration=5)

    # 打印平均统计
    avg_stats = monitor.get_average_stats()
    print(f"\n平均CPU使用率: {avg_stats['avg_cpu_percent']:.1f}%")
    print(f"最大CPU使用率: {avg_stats['max_cpu_percent']:.1f}%")
    print(f"最小CPU使用率: {avg_stats['min_cpu_percent']:.1f}%")

    print("\n" + "=" * 60)
    print("Phase 4.3 - Phase 1: CPU优化实施完成")
    print("=" * 60)


# ============================================================================
# 7. 集成接口
# ============================================================================

class CPUOptimization:
    """
    CPU优化集成类
    整合所有CPU优化功能
    """

    def __init__(
        self,
        max_workers: int = 4,
        max_concurrent: int = 10,
        max_cores: int = 4
    ):
        self.executor = AsyncAgentExecutor(max_workers=max_workers)
        self.scheduler = TaskScheduler(max_concurrent=max_concurrent)
        self.affinity_manager = CPUAffinityManager()
        self.monitor = CPUPerformanceMonitor(interval=1.0)

    async def initialize(self):
        """初始化CPU优化"""
        print("初始化CPU优化...")

        # 自动优化CPU亲和性
        self.affinity_manager.auto_optimize_affinity(max_cores=4)

        print("CPU优化初始化完成")

    async def async_execute(self, func: Callable, *args, **kwargs) -> Any:
        """异步执行函数"""
        return await self.executor.execute_async(func, *args, **kwargs)

    async def batch_execute(self, tasks: list[tuple[Callable, tuple, dict]]) -> list[Any]:
        """批量执行任务"""
        return await self.scheduler.batch_schedule(tasks)

    def get_cpu_stats(self) -> dict:
        """获取CPU统计信息"""
        return self.affinity_manager.get_cpu_info()

    def shutdown(self):
        """关闭所有资源"""
        self.executor.shutdown()


# ============================================================================
# 导出接口
# ============================================================================

__all__ = [
    'AsyncAgentExecutor',
    'TaskScheduler',
    'CPUAffinityManager',
    'CPUPerformanceMonitor',
    'async_execution',
    'monitor_cpu',
    'CPUOptimization'
]
