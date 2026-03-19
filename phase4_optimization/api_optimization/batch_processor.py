"""
API性能优化 - 批量处理
Phase 4.1 - 性能优化实施
"""

from typing import Any, Callable, List, Dict, Optional
import asyncio
from dataclasses import dataclass
from enum import Enum


class BatchStatus(Enum):
    """批次状态"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class BatchRequest:
    """批次请求"""
    batch_id: str
    items: List[Any]
    process_func: Callable
    status: BatchStatus = BatchStatus.PENDING
    results: Optional[List[Any]] = None
    errors: Optional[List[Exception]] = None
    created_at: Optional[float] = None
    completed_at: Optional[float] = None

    def __post_init__(self):
        import time
        if self.created_at is None:
            self.created_at = time.time()


class BatchProcessor:
    """批处理器"""

    def __init__(self, max_batch_size: int = 100, max_concurrent: int = 5):
        """
        初始化批处理器

        Args:
            max_batch_size: 最大批次大小
            max_concurrent: 最大并发数
        """
        self.max_batch_size = max_batch_size
        self.max_concurrent = max_concurrent
        self.batches: Dict[str, BatchRequest] = {}
        self.semaphore = asyncio.Semaphore(max_concurrent)

    def create_batch(self, items: List[Any], process_func: Callable) -> str:
        """
        创建批次

        Args:
            items: 项目列表
            process_func: 处理函数

        Returns:
            批次ID
        """
        import uuid
        batch_id = str(uuid.uuid4())

        batch = BatchRequest(
            batch_id=batch_id,
            items=items,
            process_func=process_func
        )

        self.batches[batch_id] = batch
        return batch_id

    async def process_batch(self, batch_id: str) -> BatchRequest:
        """
        处理批次

        Args:
            batch_id: 批次ID

        Returns:
            批次请求
        """
        if batch_id not in self.batches:
            raise ValueError(f"Batch {batch_id} not found")

        batch = self.batches[batch_id]

        if batch.status != BatchStatus.PENDING:
            raise ValueError(f"Batch {batch_id} is not in PENDING state")

        batch.status = BatchStatus.PROCESSING

        try:
            # 分批处理
            results = []
            errors = []

            for i in range(0, len(batch.items), self.max_batch_size):
                sub_batch = batch.items[i:i + self.max_batch_size]
                sub_results = await self._process_sub_batch(sub_batch, batch.process_func)

                for sub_result in sub_results:
                    if isinstance(sub_result, Exception):
                        errors.append(sub_result)
                        results.append(None)
                    else:
                        results.append(sub_result)

            batch.results = results
            batch.errors = errors if errors else None
            batch.status = BatchStatus.COMPLETED

        except Exception as e:
            batch.status = BatchStatus.FAILED
            batch.errors = [e]

        finally:
            import time
            batch.completed_at = time.time()

        return batch

    async def _process_sub_batch(self, items: List[Any], process_func: Callable) -> List[Any]:
        """
        处理子批次

        Args:
            items: 项目列表
            process_func: 处理函数

        Returns:
            处理结果列表
        """
        async with self.semaphore:
            if asyncio.iscoroutinefunction(process_func):
                # 异步处理
                tasks = [process_func(item) for item in items]
                return await asyncio.gather(*tasks, return_exceptions=True)
            else:
                # 同步处理，在线程池中执行
                loop = asyncio.get_event_loop()
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor(max_workers=self.max_concurrent) as executor:
                    return await asyncio.gather(
                        *[loop.run_in_executor(executor, process_func, item) for item in items],
                        return_exceptions=True
                    )

    def get_batch(self, batch_id: str) -> Optional[BatchRequest]:
        """
        获取批次

        Args:
            batch_id: 批次ID

        Returns:
            批次请求
        """
        return self.batches.get(batch_id)

    def list_batches(self) -> List[BatchRequest]:
        """
        列出所有批次

        Returns:
            批次请求列表
        """
        return list(self.batches.values())

    def remove_batch(self, batch_id: str) -> None:
        """
        移除批次

        Args:
            batch_id: 批次ID
        """
        if batch_id in self.batches:
            del self.batches[batch_id]


class ChatBatchProcessor(BatchProcessor):
    """聊天批处理器"""

    def __init__(self, max_batch_size: int = 50, max_concurrent: int = 3):
        """
        初始化聊天批处理器

        Args:
            max_batch_size: 最大批次大小
            max_concurrent: 最大并发数
        """
        super().__init__(max_batch_size, max_concurrent)

    def create_chat_batch(self, chat_requests: List[Dict[str, Any]], chat_func: Callable) -> str:
        """
        创建聊天批次

        Args:
            chat_requests: 聊天请求列表
            chat_func: 聊天函数

        Returns:
            批次ID
        """
        return self.create_batch(chat_requests, chat_func)

    async def process_chat_batch(self, batch_id: str) -> Dict[str, Any]:
        """
        处理聊天批次

        Args:
            batch_id: 批次ID

        Returns:
            批次结果
        """
        batch = await self.process_batch(batch_id)

        return {
            'batch_id': batch_id,
            'status': batch.status.value,
            'results': batch.results,
            'errors': [str(e) for e in batch.errors] if batch.errors else None,
            'created_at': batch.created_at,
            'completed_at': batch.completed_at,
            'duration': batch.completed_at - batch.created_at if batch.completed_at else None
        }


class AgentBatchProcessor(BatchProcessor):
    """Agent批处理器"""

    def __init__(self, max_batch_size: int = 20, max_concurrent: int = 2):
        """
        初始化Agent批处理器

        Args:
            max_batch_size: 最大批次大小
            max_concurrent: 最大并发数
        """
        super().__init__(max_batch_size, max_concurrent)

    def create_agent_batch(self, agent_requests: List[Dict[str, Any]], agent_func: Callable) -> str:
        """
        创建Agent批次

        Args:
            agent_requests: Agent请求列表
            agent_func: Agent函数

        Returns:
            批次ID
        """
        return self.create_batch(agent_requests, agent_func)

    async def process_agent_batch(self, batch_id: str) -> Dict[str, Any]:
        """
        处理Agent批次

        Args:
            batch_id: 批次ID

        Returns:
            批次结果
        """
        batch = await self.process_batch(batch_id)

        return {
            'batch_id': batch_id,
            'status': batch.status.value,
            'results': batch.results,
            'errors': [str(e) for e in batch.errors] if batch.errors else None,
            'created_at': batch.created_at,
            'completed_at': batch.completed_at,
            'duration': batch.completed_at - batch.created_at if batch.completed_at else None
        }


class BatchingCache:
    """批处理缓存"""

    def __init__(self, batch_size: int = 10, flush_interval: float = 1.0):
        """
        初始化批处理缓存

        Args:
            batch_size: 批次大小
            flush_interval: 刷新间隔（秒）
        """
        self.batch_size = batch_size
        self.flush_interval = flush_interval
        self.current_batch: List[Any] = []
        self.last_flush = 0.0
        self.process_func: Optional[Callable] = None

    async def add(self, item: Any) -> Optional[List[Any]]:
        """
        添加项目到批次

        Args:
            item: 项目

        Returns:
            如果批次满了，返回批次结果，否则返回None
        """
        self.current_batch.append(item)

        import time
        if len(self.current_batch) >= self.batch_size or \
           (time.time() - self.last_flush >= self.flush_interval and self.current_batch):
            return await self.flush()

        return None

    async def flush(self) -> List[Any]:
        """
        刷新批次

        Returns:
            批次结果
        """
        if not self.current_batch or not self.process_func:
            return []

        items = self.current_batch[:]
        self.current_batch = []

        import time
        self.last_flush = time.time()

        # 处理批次
        if asyncio.iscoroutinefunction(self.process_func):
            results = await self.process_func(items)
        else:
            loop = asyncio.get_event_loop()
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor() as executor:
                results = await loop.run_in_executor(executor, self.process_func, items)

        return results

    def set_process_func(self, process_func: Callable) -> None:
        """
        设置处理函数

        Args:
            process_func: 处理函数
        """
        self.process_func = process_func


# 创建全局批处理器实例
chat_batch_processor = ChatBatchProcessor(max_batch_size=50, max_concurrent=3)
agent_batch_processor = AgentBatchProcessor(max_batch_size=20, max_concurrent=2)


async def batch_chat(chat_requests: List[Dict[str, Any]], chat_func: Callable) -> Dict[str, Any]:
    """
    批量聊天

    Args:
        chat_requests: 聊天请求列表
        chat_func: 聊天函数

    Returns:
        批次结果
    """
    batch_id = chat_batch_processor.create_chat_batch(chat_requests, chat_func)
    return await chat_batch_processor.process_chat_batch(batch_id)


async def batch_agent_call(agent_requests: List[Dict[str, Any]], agent_func: Callable) -> Dict[str, Any]:
    """
    批量Agent调用

    Args:
        agent_requests: Agent请求列表
        agent_func: Agent函数

    Returns:
        批次结果
    """
    batch_id = agent_batch_processor.create_agent_batch(agent_requests, agent_func)
    return await agent_batch_processor.process_agent_batch(batch_id)


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 批量处理测试 ===")

        # 测试批处理器
        processor = BatchProcessor(max_batch_size=3, max_concurrent=2)

        async def process_item(item):
            import asyncio
            await asyncio.sleep(0.1)
            return item * 2

        batch_id = processor.create_batch([1, 2, 3, 4, 5, 6], process_item)
        result = await processor.process_batch(batch_id)

        print(f"Batch result: {result}")
        print(f"Batch status: {result.status.value}")
        print(f"Batch results: {result.results}")

        # 测试聊天批处理
        async def chat_func(request):
            await asyncio.sleep(0.05)
            return f"Response to: {request['content']}"

        chat_requests = [
            {'agent_id': 'project', 'content': 'Hello 1'},
            {'agent_id': 'project', 'content': 'Hello 2'},
            {'agent_id': 'project', 'content': 'Hello 3'}
        ]

        chat_result = await batch_chat(chat_requests, chat_func)
        print(f"Chat batch result: {chat_result}")

        # 测试批处理缓存
        cache = BatchingCache(batch_size=3, flush_interval=0.5)

        async def process_batch(items):
            print(f"Processing batch: {items}")
            await asyncio.sleep(0.05)
            return [i * 10 for i in items]

        cache.set_process_func(process_batch)

        for i in range(5):
            result = await cache.add(i)
            if result:
                print(f"Batch flushed: {result}")

        # 刷新剩余
        result = await cache.flush()
        print(f"Final flush: {result}")

        print("\n✅ 批量处理测试完成")

    asyncio.run(test())
