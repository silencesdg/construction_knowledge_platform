"""
Agent执行优化 - CrewAI优化
Phase 4.1 - 性能优化实施
"""

from typing import List, Dict, Any, Optional
from crewai import Agent, Task, Crew, Process
import asyncio
from functools import wraps
import time


class CrewAIOptimizer:
    """CrewAI执行优化器"""

    def __init__(self):
        """初始化CrewAI优化器"""
        self.agents_cache: Dict[str, Agent] = {}
        self.tasks_cache: Dict[str, Task] = {}
        self.crew_cache: Dict[str, Crew] = {}
        self.execution_stats: Dict[str, List[float]] = {}

    def cache_agent(self, agent_id: str, agent: Agent) -> None:
        """
        缓存Agent

        Args:
            agent_id: Agent ID
            agent: Agent实例
        """
        self.agents_cache[agent_id] = agent

    def get_agent(self, agent_id: str) -> Optional[Agent]:
        """
        获取缓存的Agent

        Args:
            agent_id: Agent ID

        Returns:
            Agent实例，不存在则返回None
        """
        return self.agents_cache.get(agent_id)

    def cache_task(self, task_id: str, task: Task) -> None:
        """
        缓存Task

        Args:
            task_id: Task ID
            task: Task实例
        """
        self.tasks_cache[task_id] = task

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        获取缓存的Task

        Args:
            task_id: Task ID

        Returns:
            Task实例，不存在则返回None
        """
        return self.tasks_cache.get(task_id)

    def cache_crew(self, crew_id: str, crew: Crew) -> None:
        """
        缓存Crew

        Args:
            crew_id: Crew ID
            crew: Crew实例
        """
        self.crew_cache[crew_id] = crew

    def get_crew(self, crew_id: str) -> Optional[Crew]:
        """
        获取缓存的Crew

        Args:
            crew_id: Crew ID

        Returns:
            Crew实例，不存在则返回None
        """
        return self.crew_cache.get(crew_id)

    async def execute_crew_async(self, crew_id: str, inputs: Dict[str, Any]) -> str:
        """
        异步执行Crew

        Args:
            crew_id: Crew ID
            inputs: 输入参数

        Returns:
            执行结果
        """
        crew = self.get_crew(crew_id)
        if not crew:
            raise ValueError(f"Crew {crew_id} not found")

        start_time = time.time()

        # 在线程池中执行
        loop = asyncio.get_event_loop()
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=1) as executor:
            result = await loop.run_in_executor(executor, crew.kickoff, inputs)

        duration = time.time() - start_time

        # 记录统计信息
        if crew_id not in self.execution_stats:
            self.execution_stats[crew_id] = []
        self.execution_stats[crew_id].append(duration)

        return result

    def get_stats(self, crew_id: Optional[str] = None) -> Dict[str, Any]:
        """
        获取执行统计信息

        Args:
            crew_id: Crew ID，如果为None则返回所有Crew的统计信息

        Returns:
            统计信息
        """
        if crew_id:
            if crew_id not in self.execution_stats or not self.execution_stats[crew_id]:
                return {}

            durations = self.execution_stats[crew_id]
            return {
                'crew_id': crew_id,
                'count': len(durations),
                'min': min(durations),
                'max': max(durations),
                'avg': sum(durations) / len(durations),
                'p50': sorted(durations)[len(durations) // 2],
                'p95': sorted(durations)[int(len(durations) * 0.95)],
                'p99': sorted(durations)[int(len(durations) * 0.99)]
            }
        else:
            return {
                crew_id: self.get_stats(crew_id)
                for crew_id in self.execution_stats.keys()
            }


# 创建全局CrewAI优化器
crewai_optimizer = CrewAIOptimizer()


def parallel_execution(func: Callable):
    """
    并行执行装饰器

    Args:
        func: 要执行的函数

    Returns:
        装饰后的函数
    """
    @wraps(func)
    async def async_wrapper(*args, **kwargs):
        # 异步执行
        return await func(*args, **kwargs)

    @wraps(func)
    def sync_wrapper(*args, **kwargs):
        # 同步执行
        return func(*args, **kwargs)

    # 根据函数类型返回对应的包装器
    if asyncio.iscoroutinefunction(func):
        return async_wrapper
    else:
        return sync_wrapper


class AgentTaskScheduler:
    """Agent任务调度器"""

    def __init__(self, max_workers: int = 5):
        """
        初始化任务调度器

        Args:
            max_workers: 最大工作线程数
        """
        self.max_workers = max_workers
        self.pending_tasks: List[Task] = []
        self.running_tasks: List[Task] = []
        self.completed_tasks: List[Task] = []

    def schedule_task(self, task: Task) -> None:
        """
        调度任务

        Args:
            task: 任务
        """
        self.pending_tasks.append(task)

    async def execute_tasks(self) -> List[Any]:
        """
        执行所有待执行的任务

        Returns:
            执行结果列表
        """
        results = []

        while self.pending_tasks:
            # 获取可执行的任务数
            available_slots = self.max_workers - len(self.running_tasks)
            tasks_to_execute = self.pending_tasks[:available_slots]

            # 移动到执行队列
            for task in tasks_to_execute:
                self.pending_tasks.remove(task)
                self.running_tasks.append(task)

            # 并发执行任务
            if tasks_to_execute:
                from concurrent.futures import ThreadPoolExecutor
                loop = asyncio.get_event_loop()
                with ThreadPoolExecutor(max_workers=available_slots) as executor:
                    task_results = await asyncio.gather(
                        *[loop.run_in_executor(executor, self._execute_task, task) for task in tasks_to_execute],
                        return_exceptions=True
                    )

                # 处理结果
                for task, result in zip(tasks_to_execute, task_results):
                    self.running_tasks.remove(task)
                    self.completed_tasks.append(task)
                    results.append(result)

        return results

    def _execute_task(self, task: Task) -> str:
        """
        执行单个任务

        Args:
            task: 任务

        Returns:
            执行结果
        """
        return task.execute()

    def get_stats(self) -> Dict[str, int]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'pending': len(self.pending_tasks),
            'running': len(self.running_tasks),
            'completed': len(self.completed_tasks)
        }


class CrewAIParallelExecutor:
    """CrewAI并行执行器"""

    def __init__(self, max_concurrent_crews: int = 3):
        """
        初始化并行执行器

        Args:
            max_concurrent_crews: 最大并发Crew数
        """
        self.max_concurrent_crews = max_concurrent_crews
        self.semaphore = asyncio.Semaphore(max_concurrent_crews)

    async def execute_multiple_crews(self, crew_requests: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        并发执行多个Crew

        Args:
            crew_requests: Crew请求列表

        Returns:
            执行结果列表
        """
        async def execute_single_crew(crew_request: Dict[str, Any]) -> Dict[str, Any]:
            async with self.semaphore:
                crew_id = crew_request['crew_id']
                inputs = crew_request['inputs']

                try:
                    result = await crewai_optimizer.execute_crew_async(crew_id, inputs)
                    return {
                        'crew_id': crew_id,
                        'status': 'success',
                        'result': result
                    }
                except Exception as e:
                    return {
                        'crew_id': crew_id,
                        'status': 'error',
                        'error': str(e)
                    }

        # 并发执行
        results = await asyncio.gather(
            *[execute_single_crew(req) for req in crew_requests],
            return_exceptions=True
        )

        return results


# 创建全局并行执行器
crew_parallel_executor = CrewAIParallelExecutor(max_concurrent_crews=3)


async def execute_parallel_agents(agent_requests: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    并行执行多个Agent

    Args:
        agent_requests: Agent请求列表

    Returns:
        执行结果列表
    """
    return await crew_parallel_executor.execute_multiple_crews(agent_requests)


class AgentResultCache:
    """Agent结果缓存"""

    def __init__(self, maxsize: int = 100, ttl: int = 3600):
        """
        初始化结果缓存

        Args:
            maxsize: 最大缓存条目数
            ttl: 缓存过期时间（秒）
        """
        from phase4_optimization.api_optimization.cache_layer import TTLCache
        self.cache = TTLCache(maxsize=maxsize, ttl=ttl)

    def get_result(self, cache_key: str) -> Optional[Any]:
        """
        获取缓存结果

        Args:
            cache_key: 缓存键

        Returns:
            缓存结果，不存在则返回None
        """
        return self.cache.get(cache_key)

    def set_result(self, cache_key: str, result: Any) -> None:
        """
        设置缓存结果

        Args:
            cache_key: 缓存键
            result: 结果
        """
        self.cache.set(cache_key, result)

    def generate_cache_key(self, crew_id: str, inputs: Dict[str, Any]) -> str:
        """
        生成缓存键

        Args:
            crew_id: Crew ID
            inputs: 输入参数

        Returns:
            缓存键
        """
        import json
        import hashlib
        inputs_str = json.dumps(inputs, sort_keys=True)
        key_str = f"{crew_id}:{inputs_str}"
        return hashlib.md5(key_str.encode()).hexdigest()


# 创建全局结果缓存
agent_result_cache = AgentResultCache(maxsize=100, ttl=3600)


async def execute_agent_with_cache(crew_id: str, inputs: Dict[str, Any]) -> str:
    """
    带缓存的Agent执行

    Args:
        crew_id: Crew ID
        inputs: 输入参数

    Returns:
        执行结果
    """
    # 生成缓存键
    cache_key = agent_result_cache.generate_cache_key(crew_id, inputs)

    # 尝试从缓存获取
    cached_result = agent_result_cache.get_result(cache_key)
    if cached_result is not None:
        return cached_result

    # 执行Agent
    result = await crewai_optimizer.execute_crew_async(crew_id, inputs)

    # 缓存结果
    agent_result_cache.set_result(cache_key, result)

    return result


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== CrewAI优化测试 ===")

        # 测试任务调度器
        scheduler = AgentTaskScheduler(max_workers=3)

        # 创建测试任务
        for i in range(5):
            class MockTask:
                def __init__(self, task_id):
                    self.task_id = task_id

                def execute(self):
                    import time
                    time.sleep(0.1)
                    return f"Task {self.task_id} completed"

            scheduler.schedule_task(MockTask(f"task_{i}"))

        print(f"Stats: {scheduler.get_stats()}")

        # 测试并行执行
        crew_requests = [
            {'crew_id': 'project', 'inputs': {'query': f'query_{i}'}}
            for i in range(5)
        ]

        results = await execute_parallel_agents(crew_requests)
        print(f"Parallel execution: {len(results)} crews executed")

        print("\n✅ CrewAI优化测试完成")

    asyncio.run(test())
