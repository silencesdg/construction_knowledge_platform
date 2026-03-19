"""
API性能优化 - 异步处理
Phase 4.1 - 性能优化实施
"""

import asyncio
import aiohttp
from typing import Any, Callable, List, Optional
from functools import wraps
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


class AsyncExecutor:
    """异步执行器"""

    def __init__(self, max_workers: int = 10):
        """
        初始化异步执行器

        Args:
            max_workers: 最大工作线程数
        """
        self.thread_executor = ThreadPoolExecutor(max_workers=max_workers)
        self.process_executor = ProcessPoolExecutor(max_workers=max_workers)

    async def run_in_thread(self, func: Callable, *args, **kwargs) -> Any:
        """
        在线程池中执行同步函数

        Args:
            func: 要执行的函数
            *args: 位置参数
            **kwargs: 关键字参数

        Returns:
            函数执行结果
        """
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(self.thread_executor, func, *args, **kwargs)

    async def run_in_process(self, func: Callable, *args, **kwargs) -> Any:
        """
        在进程池中执行函数

        Args:
            func: 要执行的函数
            *args: 位置参数
            **kwargs: 关键字参数

        Returns:
            函数执行结果
        """
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(self.process_executor, func, *args, **kwargs)

    async def run_multiple(self, tasks: List[Callable]) -> List[Any]:
        """
        并发执行多个任务

        Args:
            tasks: 任务列表

        Returns:
            执行结果列表
        """
        return await asyncio.gather(*tasks, return_exceptions=True)

    def shutdown(self) -> None:
        """关闭执行器"""
        self.thread_executor.shutdown(wait=True)
        self.process_executor.shutdown(wait=True)


# 创建全局异步执行器
async_executor = AsyncExecutor(max_workers=10)


def asyncify(func: Callable):
    """
    将同步函数转换为异步函数的装饰器

    Args:
        func: 同步函数

    Returns:
        异步函数
    """
    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        return await async_executor.run_in_thread(func, *args, **kwargs)

    return async_wrapper


async def fetch_url(url: str, timeout: int = 30) -> Optional[str]:
    """
    异步获取URL内容

    Args:
        url: URL
        timeout: 超时时间（秒）

    Returns:
        URL内容，失败则返回None
    """
    try:
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout)) as session:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.text()
                return None
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


async def fetch_multiple_urls(urls: List[str], timeout: int = 30) -> List[Optional[str]]:
    """
    并发获取多个URL的内容

    Args:
        urls: URL列表
        timeout: 超时时间（秒）

    Returns:
        URL内容列表
    """
    tasks = [fetch_url(url, timeout) for url in urls]
    return await asyncio.gather(*tasks, return_exceptions=True)


class AsyncBatchProcessor:
    """异步批处理器"""

    def __init__(self, batch_size: int = 10, max_concurrent: int = 5):
        """
        初始化批处理器

        Args:
            batch_size: 批次大小
            max_concurrent: 最大并发数
        """
        self.batch_size = batch_size
        self.max_concurrent = max_concurrent
        self.semaphore = asyncio.Semaphore(max_concurrent)

    async def process_batch(self, items: List[Any], process_func: Callable) -> List[Any]:
        """
        批量处理项目

        Args:
            items: 项目列表
            process_func: 处理函数

        Returns:
            处理结果列表
        """
        async def process_item(item):
            async with self.semaphore:
                return await process_func(item)

        # 分批处理
        results = []
        for i in range(0, len(items), self.batch_size):
            batch = items[i:i + self.batch_size]
            batch_results = await asyncio.gather(
                *[process_item(item) for item in batch],
                return_exceptions=True
            )
            results.extend(batch_results)

        return results


class AsyncRateLimiter:
    """异步限流器"""

    def __init__(self, rate: int, period: float = 1.0):
        """
        初始化限流器

        Args:
            rate: 速率（每period秒的请求数）
            period: 时间周期（秒）
        """
        self.rate = rate
        self.period = period
        self.tokens = rate
        self.last_refill = time.time()
        self.lock = asyncio.Lock()

    async def acquire(self) -> bool:
        """
        获取令牌

        Returns:
            是否成功获取令牌
        """
        async with self.lock:
            now = time.time()
            elapsed = now - self.last_refill

            # 补充令牌
            if elapsed >= self.period:
                self.tokens = self.rate
                self.last_refill = now

            if self.tokens > 0:
                self.tokens -= 1
                return True

            return False

    async def wait(self) -> None:
        """等待获取令牌"""
        while not await self.acquire():
            await asyncio.sleep(0.1)


# 创建全局限流器
rate_limiter = AsyncRateLimiter(rate=100, period=1.0)  # 100请求/秒


async def rate_limited_call(func: Callable, *args, **kwargs):
    """
    限流调用

    Args:
        func: 要调用的函数
        *args: 位置参数
        **kwargs: 关键字参数

    Returns:
        函数执行结果
    """
    await rate_limiter.wait()
    return await func(*args, **kwargs)


class PerformanceMonitor:
    """性能监控器"""

    def __init__(self):
        """初始化性能监控器"""
        self.metrics = {}

    def record(self, name: str, duration: float) -> None:
        """
        记录性能指标

        Args:
            name: 指标名称
            duration: 持续时间（秒）
        """
        if name not in self.metrics:
            self.metrics[name] = []

        self.metrics[name].append(duration)

        # 只保留最近1000条记录
        if len(self.metrics[name]) > 1000:
            self.metrics[name] = self.metrics[name][-1000:]

    def get_stats(self, name: str) -> dict:
        """
        获取统计信息

        Args:
            name: 指标名称

        Returns:
            统计信息
        """
        if name not in self.metrics or not self.metrics[name]:
            return {}

        durations = self.metrics[name]
        return {
            'count': len(durations),
            'min': min(durations),
            'max': max(durations),
            'avg': sum(durations) / len(durations),
            'p50': sorted(durations)[len(durations) // 2],
            'p95': sorted(durations)[int(len(durations) * 0.95)],
            'p99': sorted(durations)[int(len(durations) * 0.99)]
        }

    def get_all_stats(self) -> dict:
        """
        获取所有统计信息

        Returns:
            所有统计信息
        """
        return {
            name: self.get_stats(name)
            for name in self.metrics.keys()
        }


# 创建全局性能监控器
perf_monitor = PerformanceMonitor()


def monitor_performance(name: str):
    """
    性能监控装饰器

    Args:
        name: 监控名称

    Returns:
        装饰器函数
    """
    def decorator(func: Callable):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            start_time = time.time()
            result = await func(*args, **kwargs)
            duration = time.time() - start_time
            perf_monitor.record(name, duration)
            return result

        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            duration = time.time() - start_time
            perf_monitor.record(name, duration)
            return result

        # 根据函数是否为协程返回对应的包装器
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper

    return decorator


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 异步处理测试 ===")

        # 测试异步执行器
        @asyncify
        def sync_task(x: int) -> int:
            import time
            time.sleep(0.1)
            return x * x

        print(f"Sync task result: {await sync_task(5)}")

        # 测试并发执行
        tasks = [sync_task(i) for i in range(5)]
        results = await asyncio.gather(*tasks)
        print(f"Concurrent tasks results: {results}")

        # 测试限流器
        limiter = AsyncRateLimiter(rate=2, period=1.0)

        async def limited_task():
            await limiter.wait()
            print(f"Task executed at {time.time()}")

        await asyncio.gather(*[limited_task() for _ in range(5)])

        # 测试性能监控
        @monitor_performance(name='test_task')
        def monitored_task():
            time.sleep(0.05)
            return "done"

        for _ in range(10):
            monitored_task()

        print(f"Performance stats: {perf_monitor.get_stats('test_task')}")

        print("\n✅ 异步处理测试完成")

    asyncio.run(test())
