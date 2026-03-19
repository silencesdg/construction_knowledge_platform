"""
Agent执行优化 - LangGraph优化
Phase 4.1 - 性能优化实施
"""

from typing import Dict, Any, Optional, List
import asyncio
import time
from functools import wraps
from collections import defaultdict


class LangGraphOptimizer:
    """LangGraph执行优化器"""

    def __init__(self):
        """初始化LangGraph优化器"""
        self.graphs_cache: Dict[str, Any] = {}
        self.state_cache: Dict[str, Any] = {}
        self.execution_stats: Dict[str, List[float]] = {}

    def cache_graph(self, graph_id: str, graph: Any) -> None:
        """
        缓存Graph

        Args:
            graph_id: Graph ID
            graph: Graph实例
        """
        self.graphs_cache[graph_id] = graph

    def get_graph(self, graph_id: str) -> Optional[Any]:
        """
        获取缓存的Graph

        Args:
            graph_id: Graph ID

        Returns:
            Graph实例，不存在则返回None
        """
        return self.graphs_cache.get(graph_id)

    def cache_state(self, state_id: str, state: Any) -> None:
        """
        缓存State

        Args:
            state_id: State ID
            state: State实例
        """
        self.state_cache[state_id] = state

    def get_state(self, state_id: str) -> Optional[Any]:
        """
        获取缓存的State

        Args:
            state_id: State ID

        Returns:
            State实例，不存在则返回None
        """
        return self.state_cache.get(state_id)

    async def execute_graph_async(self, graph_id: str, initial_state: Dict[str, Any]) -> Dict[str, Any]:
        """
        异步执行Graph

        Args:
            graph_id: Graph ID
            initial_state: 初始状态

        Returns:
            执行结果
        """
        graph = self.get_graph(graph_id)
        if not graph:
            raise ValueError(f"Graph {graph_id} not found")

        start_time = time.time()

        # 在线程池中执行
        loop = asyncio.get_event_loop()
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=1) as executor:
            # LangGraph的异步执行
            if hasattr(graph, 'ainvoke'):
                result = await graph.ainvoke(initial_state)
            else:
                result = await loop.run_in_executor(executor, graph.invoke, initial_state)

        duration = time.time() - start_time

        # 记录统计信息
        if graph_id not in self.execution_stats:
            self.execution_stats[graph_id] = []
        self.execution_stats[graph_id].append(duration)

        return result

    def get_stats(self, graph_id: Optional[str] = None) -> Dict[str, Any]:
        """
        获取执行统计信息

        Args:
            graph_id: Graph ID，如果为None则返回所有Graph的统计信息

        Returns:
            统计信息
        """
        if graph_id:
            if graph_id not in self.execution_stats or not self.execution_stats[graph_id]:
                return {}

            durations = self.execution_stats[graph_id]
            return {
                'graph_id': graph_id,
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
                graph_id: self.get_stats(graph_id)
                for graph_id in self.execution_stats.keys()
            }


# 创建全局LangGraph优化器
langgraph_optimizer = LangGraphOptimizer()


class StateCheckpointCache:
    """状态检查点缓存"""

    def __init__(self, maxsize: int = 100, ttl: int = 3600):
        """
        初始化检查点缓存

        Args:
            maxsize: 最大缓存条目数
            ttl: 缓存过期时间（秒）
        """
        from phase4_optimization.api_optimization.cache_layer import TTLCache
        self.cache = TTLCache(maxsize=maxsize, ttl=ttl)
        self.checkpoints: Dict[str, List[Dict[str, Any]]] = defaultdict(list)

    def get_checkpoint(self, checkpoint_id: str) -> Optional[Dict[str, Any]]:
        """
        获取检查点

        Args:
            checkpoint_id: 检查点ID

        Returns:
            检查点数据，不存在则返回None
        """
        return self.cache.get(checkpoint_id)

    def save_checkpoint(self, checkpoint_id: str, state: Dict[str, Any], metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        保存检查点

        Args:
            checkpoint_id: 检查点ID
            state: 状态
            metadata: 元数据
        """
        checkpoint = {
            'state': state,
            'metadata': metadata or {},
            'timestamp': time.time()
        }
        self.cache.set(checkpoint_id, checkpoint)

    def restore_from_checkpoint(self, checkpoint_id: str) -> Optional[Dict[str, Any]]:
        """
        从检查点恢复

        Args:
            checkpoint_id: 检查点ID

        Returns:
            状态，不存在则返回None
        """
        checkpoint = self.get_checkpoint(checkpoint_id)
        if checkpoint:
            return checkpoint['state']
        return None

    def add_checkpoint_to_history(self, graph_id: str, checkpoint_id: str) -> None:
        """
        添加检查点到历史记录

        Args:
            graph_id: Graph ID
            checkpoint_id: 检查点ID
        """
        self.checkpoints[graph_id].append({
            'checkpoint_id': checkpoint_id,
            'timestamp': time.time()
        })

    def get_checkpoint_history(self, graph_id: str) -> List[Dict[str, Any]]:
        """
        获取检查点历史

        Args:
            graph_id: Graph ID

        Returns:
            检查点历史列表
        """
        return self.checkpoints.get(graph_id, [])


# 创建全局检查点缓存
checkpoint_cache = StateCheckpointCache(maxsize=100, ttl=3600)


class LangGraphParallelExecutor:
    """LangGraph并行执行器"""

    def __init__(self, max_concurrent_graphs: int = 3):
        """
        初始化并行执行器

        Args:
            max_concurrent_graphs: 最大并发Graph数
        """
        self.max_concurrent_graphs = max_concurrent_graphs
        self.semaphore = asyncio.Semaphore(max_concurrent_graphs)

    async def execute_multiple_graphs(self, graph_requests: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        并发执行多个Graph

        Args:
            graph_requests: Graph请求列表

        Returns:
            执行结果列表
        """
        async def execute_single_graph(graph_request: Dict[str, Any]) -> Dict[str, Any]:
            async with self.semaphore:
                graph_id = graph_request['graph_id']
                initial_state = graph_request['initial_state']

                try:
                    result = await langgraph_optimizer.execute_graph_async(graph_id, initial_state)
                    return {
                        'graph_id': graph_id,
                        'status': 'success',
                        'result': result
                    }
                except Exception as e:
                    return {
                        'graph_id': graph_id,
                        'status': 'error',
                        'error': str(e)
                    }

        # 并发执行
        results = await asyncio.gather(
            *[execute_single_graph(req) for req in graph_requests],
            return_exceptions=True
        )

        return results


# 创建全局并行执行器
langgraph_parallel_executor = LangGraphParallelExecutor(max_concurrent_graphs=3)


async def execute_parallel_graphs(graph_requests: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    并行执行多个Graph

    Args:
        graph_requests: Graph请求列表

    Returns:
        执行结果列表
    """
    return await langgraph_parallel_executor.execute_multiple_graphs(graph_requests)


class GraphStreamExecutor:
    """Graph流式执行器"""

    def __init__(self):
        """初始化流式执行器"""
        self.streams: Dict[str, List[Any]] = {}

    async def execute_stream(self, graph_id: str, initial_state: Dict[str, Any]) -> List[Any]:
        """
        流式执行Graph

        Args:
            graph_id: Graph ID
            initial_state: 初始状态

        Returns:
            流式结果列表
        """
        graph = langgraph_optimizer.get_graph(graph_id)
        if not graph:
            raise ValueError(f"Graph {graph_id} not found")

        results = []

        # 在线程池中执行
        loop = asyncio.get_event_loop()
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=1) as executor:
            # LangGraph的流式执行
            if hasattr(graph, 'astream'):
                async for chunk in graph.astream(initial_state):
                    results.append(chunk)
            else:
                # 同步流式执行
                def sync_stream():
                    return list(graph.stream(initial_state))
                results = await loop.run_in_executor(executor, sync_stream)

        return results

    def create_stream(self, stream_id: str) -> None:
        """
        创建流

        Args:
            stream_id: 流ID
        """
        self.streams[stream_id] = []

    def add_to_stream(self, stream_id: str, chunk: Any) -> None:
        """
        添加到流

        Args:
            stream_id: 流ID
            chunk: 数据块
        """
        if stream_id in self.streams:
            self.streams[stream_id].append(chunk)

    def get_stream(self, stream_id: str) -> Optional[List[Any]]:
        """
        获取流

        Args:
            stream_id: 流ID

        Returns:
            流数据，不存在则返回None
        """
        return self.streams.get(stream_id)

    def clear_stream(self, stream_id: str) -> None:
        """
        清除流

        Args:
            stream_id: 流ID
        """
        if stream_id in self.streams:
            self.streams[stream_id] = []


# 创建全局流式执行器
stream_executor = GraphStreamExecutor()


class NodeResultCache:
    """节点结果缓存"""

    def __init__(self):
        """初始化节点结果缓存"""
        self.node_cache: Dict[str, Dict[str, Any]] = {}

    def get_node_result(self, graph_id: str, node_name: str) -> Optional[Dict[str, Any]]:
        """
        获取节点结果

        Args:
            graph_id: Graph ID
            node_name: 节点名称

        Returns:
            节点结果，不存在则返回None
        """
        cache_key = f"{graph_id}:{node_name}"
        return self.node_cache.get(cache_key)

    def set_node_result(self, graph_id: str, node_name: str, result: Dict[str, Any]) -> None:
        """
        设置节点结果

        Args:
            graph_id: Graph ID
            node_name: 节点名称
            result: 结果
        """
        cache_key = f"{graph_id}:{node_name}"
        self.node_cache[cache_key] = result

    def clear_graph_cache(self, graph_id: str) -> None:
        """
        清除Graph的缓存

        Args:
            graph_id: Graph ID
        """
        # 清除该Graph的所有节点缓存
        keys_to_delete = [k for k in self.node_cache.keys() if k.startswith(f"{graph_id}:")]
        for key in keys_to_delete:
            del self.node_cache[key]


# 创建全局节点结果缓存
node_result_cache = NodeResultCache()


async def execute_graph_with_cache(graph_id: str, initial_state: Dict[str, Any], use_cache: bool = True) -> Dict[str, Any]:
    """
    带缓存的Graph执行

    Args:
        graph_id: Graph ID
        initial_state: 初始状态
        use_cache: 是否使用缓存

    Returns:
        执行结果
    """
    if use_cache:
        # 尝试从缓存获取
        cached_state = checkpoint_cache.restore_from_checkpoint(graph_id)
        if cached_state:
            return cached_state

    # 执行Graph
    result = await langgraph_optimizer.execute_graph_async(graph_id, initial_state)

    if use_cache:
        # 保存到缓存
        checkpoint_cache.save_checkpoint(graph_id, result)

    return result


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== LangGraph优化测试 ===")

        # 测试并行执行
        graph_requests = [
            {'graph_id': 'quality_check', 'initial_state': {'input': f'input_{i}'}}
            for i in range(5)
        ]

        results = await execute_parallel_graphs(graph_requests)
        print(f"Parallel execution: {len(results)} graphs executed")

        # 测试检查点缓存
        checkpoint_cache.save_checkpoint('test_graph', {'key': 'value'})
        restored = checkpoint_cache.restore_from_checkpoint('test_graph')
        print(f"Checkpoint restore: {restored}")

        # 测试节点结果缓存
        node_result_cache.set_node_result('test_graph', 'node_1', {'result': 'success'})
        result = node_result_cache.get_node_result('test_graph', 'node_1')
        print(f"Node result: {result}")

        print("\n✅ LangGraph优化测试完成")

    asyncio.run(test())
