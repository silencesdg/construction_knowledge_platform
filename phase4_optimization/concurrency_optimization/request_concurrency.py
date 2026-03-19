"""
并发优化 - 请求并发控制
Phase 4.1 - 性能优化实施
"""

from typing import Dict, List, Any, Optional, Callable
import asyncio
import time
from dataclasses import dataclass
from collections import deque


@dataclass
class RequestConfig:
    """请求配置"""
    endpoint: str
    method: str = "GET"
    timeout: float = 30.0
    retries: int = 3
    priority: int = 0


class RequestQueue:
    """请求队列"""

    def __init__(self, max_size: int = 1000):
        """
        初始化请求队列

        Args:
            max_size: 最大队列大小
        """
        self.queue: deque = deque()
        self.max_size = max_size
        self.stats: Dict[str, int] = {
            'total_queued': 0,
            'total_processed': 0,
            'total_failed': 0
        }

    def enqueue(self, config: RequestConfig) -> bool:
        """
        加入队列

        Args:
            config: 请求配置

        Returns:
            是否成功加入
        """
        if len(self.queue) >= self.max_size:
            return False

        self.queue.append(config)
        self.stats['total_queued'] += 1
        return True

    def dequeue(self) -> Optional[RequestConfig]:
        """
        从队列取出

        Returns:
            请求配置，队列为空则返回None
        """
        if not self.queue:
            return None

        config = self.queue.popleft()
        return config

    def get_size(self) -> int:
        """
        获取队列大小

        Returns:
            队列大小
        """
        return len(self.queue)

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            **self.stats,
            'current_size': len(self.queue),
            'utilization': len(self.queue) / self.max_size if self.max_size > 0 else 0
        }


class RateLimiter:
    """速率限制器"""

    def __init__(self, max_requests: int, time_window: float):
        """
        初始化速率限制器

        Args:
            max_requests: 最大请求数
            time_window: 时间窗口（秒）
        """
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests: List[float] = []

    async def acquire(self) -> bool:
        """
        获取请求许可

        Returns:
            是否成功获取
        """
        now = time.time()

        # 清理过期的请求记录
        self.requests = [req_time for req_time in self.requests
                          if now - req_time < self.time_window]

        # 检查是否超过限制
        if len(self.requests) >= self.max_requests:
            return False

        self.requests.append(now)
        return True

    async def wait_for_permission(self) -> None:
        """等待获取许可"""
        while not await self.acquire():
            # 计算需要等待的时间
            now = time.time()
            oldest_request = self.requests[0] if self.requests else now
            wait_time = self.time_window - (now - oldest_request)

            if wait_time > 0:
                await asyncio.sleep(wait_time)

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        now = time.time()
        active_requests = [req_time for req_time in self.requests
                           if now - req_time < self.time_window]

        return {
            'max_requests': self.max_requests,
            'time_window': self.time_window,
            'current_requests': len(active_requests),
            'utilization': len(active_requests) / self.max_requests if self.max_requests > 0 else 0
        }


class ConcurrencyController:
    """并发控制器"""

    def __init__(self, max_concurrent: int = 10, max_queue_size: int = 100):
        """
        初始化并发控制器

        Args:
            max_concurrent: 最大并发数
            max_queue_size: 最大队列大小
        """
        self.max_concurrent = max_concurrent
        self.semaphore = asyncio.Semaphore(max_concurrent)
        self.request_queue = RequestQueue(max_size=max_queue_size)
        self.active_tasks: Dict[str, asyncio.Task] = {}
        self.stats: Dict[str, Any] = {
            'total_submitted': 0,
            'total_completed': 0,
            'total_failed': 0,
            'total_retried': 0
        }

    async def execute_request(
        self,
        config: RequestConfig,
        handler: Callable,
        on_success: Optional[Callable] = None,
        on_failure: Optional[Callable] = None
    ) -> Any:
        """
        执行请求

        Args:
            config: 请求配置
            handler: 请求处理函数
            on_success: 成功回调
            on_failure: 失败回调

        Returns:
            请求结果
        """
        self.stats['total_submitted'] += 1

        async with self.semaphore:
            retry_count = 0
            last_error = None

            while retry_count <= config.retries:
                try:
                    # 执行请求
                    if asyncio.iscoroutinefunction(handler):
                        result = await handler(config)
                    else:
                        loop = asyncio.get_event_loop()
                        from concurrent.futures import ThreadPoolExecutor
                        with ThreadPoolExecutor() as executor:
                            result = await asyncio.wait_for(
                                loop.run_in_executor(executor, handler, config),
                                timeout=config.timeout
                            )

                    # 成功
                    self.stats['total_completed'] += 1

                    if on_success:
                        await on_success(config, result)

                    return result

                except asyncio.TimeoutError as e:
                    last_error = e
                    retry_count += 1
                    self.stats['total_retried'] += 1
                except Exception as e:
                    last_error = e
                    retry_count += 1
                    self.stats['total_retried'] += 1

            # 失败
            self.stats['total_failed'] += 1

            if on_failure:
                await on_failure(config, last_error)

            raise last_error

    async def execute_batch(
        self,
        configs: List[RequestConfig],
        handler: Callable,
        on_success: Optional[Callable] = None,
        on_failure: Optional[Callable] = None
    ) -> List[Any]:
        """
        批量执行请求

        Args:
            configs: 请求配置列表
            handler: 请求处理函数
            on_success: 成功回调
            on_failure: 失败回调

        Returns:
            请求结果列表
        """
        tasks = [
            self.execute_request(config, handler, on_success, on_failure)
            for config in configs
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        return results

    async def submit_request(
        self,
        config: RequestConfig,
        handler: Callable,
        on_success: Optional[Callable] = None,
        on_failure: Optional[Callable] = None
    ) -> asyncio.Task:
        """
        提交请求（异步执行）

        Args:
            config: 请求配置
            handler: 请求处理函数
            on_success: 成功回调
            on_failure: 失败回调

        Returns:
            异步任务
        """
        task_id = f"task_{int(time.time() * 1000)}"

        async def wrapper():
            try:
                result = await self.execute_request(config, handler, on_success, on_failure)
                del self.active_tasks[task_id]
                return result
            except Exception:
                del self.active_tasks[task_id]
                raise

        task = asyncio.create_task(wrapper())
        self.active_tasks[task_id] = task

        return task

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            **self.stats,
            'max_concurrent': self.max_concurrent,
            'active_tasks': len(self.active_tasks),
            'queue_size': self.request_queue.get_size(),
            'success_rate': self.stats['total_completed'] / self.stats['total_submitted']
            if self.stats['total_submitted'] > 0 else 0
        }


# 创建全局并发控制器
concurrency_controller = ConcurrencyController(max_concurrent=10, max_queue_size=100)


class PriorityScheduler:
    """优先级调度器"""

    def __init__(self, num_workers: int = 5):
        """
        初始化优先级调度器

        Args:
            num_workers: 工作线程数
        """
        self.num_workers = num_workers
        self.semaphore = asyncio.Semaphore(num_workers)
        self.queues: Dict[int, asyncio.Queue] = {}
        self.stats: Dict[str, Any] = {}

        # 初始化优先级队列
        for priority in range(10):
            self.queues[priority] = asyncio.Queue()
            self.stats[f'priority_{priority}'] = 0

    async def submit(
        self,
        task_id: str,
        func: Callable,
        priority: int = 5,
        *args,
        **kwargs
    ) -> asyncio.Task:
        """
        提交任务

        Args:
            task_id: 任务ID
            func: 任务函数
            priority: 优先级（0-10，0最高）
            *args: 函数参数
            **kwargs: 函数关键字参数

        Returns:
            异步任务
        """
        # 限制优先级范围
        priority = max(0, min(10, priority))

        self.stats[f'priority_{priority}'] += 1

        async def worker():
            async with self.semaphore:
                if asyncio.iscoroutinefunction(func):
                    return await func(*args, **kwargs)
                else:
                    loop = asyncio.get_event_loop()
                    from concurrent.futures import ThreadPoolExecutor
                    with ThreadPoolExecutor() as executor:
                        return await loop.run_in_executor(executor, func, *args, **kwargs)

        task = asyncio.create_task(worker())
        return task

    async def submit_priority(
        self,
        tasks: List[Dict[str, Any]]
    ) -> List[Any]:
        """
        按优先级提交任务

        Args:
            tasks: 任务列表，每个任务包含task_id, func, priority, args, kwargs

        Returns:
            任务结果列表
        """
        # 按优先级排序
        sorted_tasks = sorted(tasks, key=lambda t: t.get('priority', 5))

        # 创建任务
        async def execute_task(task):
            return await self.submit(
                task['task_id'],
                task['func'],
                task.get('priority', 5),
                *task.get('args', []),
                **task.get('kwargs', {})
            )

        # 执行任务
        results = await asyncio.gather(
            *[execute_task(task) for task in sorted_tasks],
            return_exceptions=True
        )

        return results

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'num_workers': self.num_workers,
            'queue_stats': self.stats
        }


# 创建全局优先级调度器
priority_scheduler = PriorityScheduler(num_workers=5)


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 并发优化测试 ===")

        # 测试并发控制器
        controller = ConcurrencyController(max_concurrent=3)

        async def mock_request(config):
            await asyncio.sleep(0.1)
            return f"Response for {config.endpoint}"

        configs = [
            RequestConfig(f"api_{i}", priority=i) for i in range(5)
        ]

        results = await controller.execute_batch(configs, mock_request)
        print(f"Batch results: {len(results)}")

        stats = controller.get_stats()
        print(f"Controller stats: {stats}")

        # 测试速率限制器
        limiter = RateLimiter(max_requests=3, time_window=1.0)

        # 尝试获取许可
        success1 = await limiter.acquire()
        success2 = await limiter.acquire()
        success3 = await limiter.acquire()
        success4 = await limiter.acquire()

        print(f"Rate limiter: {success1}, {success2}, {success3}, {success4}")

        stats = limiter.get_stats()
        print(f"Rate limiter stats: {stats}")

        # 测试优先级调度器
        scheduler = PriorityScheduler(num_workers=3)

        tasks = [
            {
                'task_id': f'task_{i}',
                'func': lambda x: x * 2,
                'priority': i % 3,
                'args': [i]
            }
            for i in range(6)
        ]

        results = await scheduler.submit_priority(tasks)
        print(f"Priority results: {results}")

        stats = scheduler.get_stats()
        print(f"Scheduler stats: {stats}")

        print("\n✅ 并发优化测试完成")

    asyncio.run(test())
