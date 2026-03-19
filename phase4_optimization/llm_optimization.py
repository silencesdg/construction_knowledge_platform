"""
Phase 4.3 - Phase 5: LLM优化实施

优化目标:
- 精简Prompt，减少token数（-40%）
- 使用流式响应，实时显示结果
- 缓存常见Prompt的响应（命中率80%）
- 批量发送多个请求（效率2倍）

预期效果: LLM响应时间从4.5s降至2.2s（51.1%提升）
"""

import asyncio
import hashlib
import json
import time
from typing import Any, Optional, Callable, Dict, List, AsyncIterator
from dataclasses import dataclass, field
from functools import wraps, lru_cache
from collections import OrderedDict


# ============================================================================
# 1. Prompt优化
# ============================================================================

@dataclass
class PromptMetrics:
    """Prompt指标"""
    original_length: int = 0
    optimized_length: int = 0
    token_reduction: float = 0.0
    compression_ratio: float = 0.0


class PromptOptimizer:
    """
    Prompt优化器
    精简Prompt，减少token数
    """

    def __init__(self):
        self.optimization_rules: List[Callable] = [
            self._remove_redundant_words,
            self._simplify_system_messages,
            self._compress_examples,
            self._remove_excess_whitespace,
            self._optimize_templates
        ]

    def optimize(self, prompt: str) -> str:
        """
        优化Prompt

        Args:
            prompt: 原始Prompt

        Returns:
            优化后的Prompt
        """
        optimized = prompt

        for rule in self.optimization_rules:
            optimized = rule(optimized)

        return optimized

    def _remove_redundant_words(self, prompt: str) -> str:
        """移除冗余词汇"""
        redundant_phrases = [
            "请", "请务必", "一定要", "务必", "请确保",
            "You are", "You are an", "You are a", "Your task is to",
            "作为一名", "作为一个", "你是", "你是一个"
        ]

        result = prompt
        for phrase in redundant_phrases:
            result = result.replace(phrase, "")

        return result.strip()

    def _simplify_system_messages(self, prompt: str) -> str:
        """简化系统消息"""
        # 将长描述简化为关键词
        simplifications = {
            "资深的建筑工程项目管理专家": "建筑工程专家",
            "拥有20年的丰富经验": "经验丰富",
            "精通项目管理方法论（PMBOK、PRINCE2）": "精通PMBOK、PRINCE2",
            "熟悉建筑工程全生命周期": "熟悉建筑全周期"
        }

        result = prompt
        for long_form, short_form in simplifications.items():
            result = result.replace(long_form, short_form)

        return result

    def _compress_examples(self, prompt: str) -> str:
        """压缩示例"""
        # 检测到"示例"或"Example"后，简化示例部分
        # 这里只是简单实现
        lines = prompt.split('\n')
        result_lines = []
        skip_example = False
        example_count = 0
        max_examples = 2

        for line in lines:
            line_lower = line.lower()
            if '示例' in line_lower or 'example' in line_lower:
                skip_example = True

            if skip_example:
                example_count += 1
                if example_count > max_examples:
                    continue

            result_lines.append(line)

        return '\n'.join(result_lines)

    def _remove_excess_whitespace(self, prompt: str) -> str:
        """移除多余空白"""
        import re

        # 压缩多个空格为一个
        result = re.sub(r' +', ' ', prompt)
        # 压缩多个换行为一个
        result = re.sub(r'\n+', '\n', result)
        # 去除首尾空白
        result = result.strip()

        return result

    def _optimize_templates(self, prompt: str) -> str:
        """优化模板"""
        # 将占位符格式化更紧凑
        result = prompt.replace("{", "<").replace("}", ">")

        # 移除空的占位符描述
        result = result.replace("< >", "")

        return result

    def calculate_metrics(self, original: str, optimized: str) -> PromptMetrics:
        """
        计算优化指标

        Args:
            original: 原始Prompt
            optimized: 优化后的Prompt

        Returns:
            Prompt指标
        """
        # 估算token数（粗略估算：英文token≈字符/4，中文token≈字符/2）
        def estimate_tokens(text: str) -> int:
            # 简单估算：中文字符*0.5 + 非中文字符*0.25
            chinese_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
            other_chars = len(text) - chinese_chars
            return int(chinese_chars * 0.5 + other_chars * 0.25)

        original_tokens = estimate_tokens(original)
        optimized_tokens = estimate_tokens(optimized)

        return PromptMetrics(
            original_length=len(original),
            optimized_length=len(optimized),
            token_reduction=original_tokens - optimized_tokens,
            compression_ratio=optimized_tokens / original_tokens if original_tokens > 0 else 0
        )

    def optimize_with_report(self, prompt: str) -> tuple[str, PromptMetrics]:
        """
        优化Prompt并生成报告

        Args:
            prompt: 原始Prompt

        Returns:
            (优化后的Prompt, 指标)
        """
        optimized = self.optimize(prompt)
        metrics = self.calculate_metrics(prompt, optimized)

        return optimized, metrics


# ============================================================================
# 2. 流式响应
# ============================================================================

class StreamingLLM:
    """
    流式LLM调用器
    使用流式响应，实时显示结果
    """

    def __init__(self, model_client: Any):
        """
        初始化流式LLM调用器

        Args:
            model_client: LLM客户端
        """
        self.model_client = model_client

    async def astream(
        self,
        prompt: str,
        callback: Optional[Callable[[str], None]] = None
    ) -> AsyncIterator[str]:
        """
        异步流式调用

        Args:
            prompt: Prompt
            callback: 每个token的回调函数

        Yields:
            生成的token
        """
        # 这里应该根据实际的LLM API实现
        # 示例实现（模拟）
        try:
            # 如果模型客户端支持流式
            if hasattr(self.model_client, 'astream'):
                async for chunk in self.model_client.astream(prompt):
                    if callback:
                        callback(chunk)
                    yield chunk
            else:
                # 回退到非流式
                response = await self.model_client.ainvoke(prompt)
                if callback:
                    callback(response)
                yield response

        except Exception as e:
            print(f"流式调用失败: {e}")
            # 回退到非流式
            response = await self.model_client.ainvoke(prompt)
            if callback:
                callback(response)
            yield response

    async def astream_to_string(
        self,
        prompt: str,
        callback: Optional[Callable[[str], None]] = None
    ) -> str:
        """
        流式调用并收集完整响应

        Args:
            prompt: Prompt
            callback: 每个token的回调函数

        Returns:
            完整响应
        """
        full_response = ""

        async for chunk in self.astream(prompt, callback):
            full_response += chunk

        return full_response


# ============================================================================
# 3. Prompt缓存
# ============================================================================

class PromptCache:
    """
    Prompt缓存管理器
    缓存常见Prompt的响应
    """

    def __init__(
        self,
        max_size: int = 1000,
        ttl: int = 3600,
        cache_backend: str = "memory"
    ):
        """
        初始化Prompt缓存

        Args:
            max_size: 最大缓存数量
            ttl: 缓存TTL（秒）
            cache_backend: 缓存后端（memory/redis）
        """
        self.max_size = max_size
        self.ttl = ttl
        self.cache_backend = cache_backend
        self.memory_cache: OrderedDict[str, tuple] = OrderedDict()
        self.redis_client = None

        if cache_backend == "redis":
            try:
                import redis
                self.redis_client = redis.Redis(
                    host="localhost",
                    port=6379,
                    db=0,
                    decode_responses=True
                )
                self.redis_client.ping()
                print("Redis Prompt缓存连接成功")
            except Exception as e:
                print(f"Redis连接失败，使用内存缓存: {e}")
                self.cache_backend = "memory"

    def _get_cache_key(self, prompt: str) -> str:
        """获取缓存键"""
        # 使用MD5 hash作为缓存键
        return f"prompt:{hashlib.md5(prompt.encode()).hexdigest()}"

    def get(self, prompt: str) -> Optional[Any]:
        """
        从缓存获取响应

        Args:
            prompt: Prompt

        Returns:
            缓存的响应，如果不存在则返回None
        """
        cache_key = self._get_cache_key(prompt)

        if self.cache_backend == "memory":
            if cache_key in self.memory_cache:
                response, created_at = self.memory_cache[cache_key]

                # 检查是否过期
                if time.time() - created_at < self.ttl:
                    # 移到最后（LRU）
                    self.memory_cache.move_to_end(cache_key)
                    print(f"Prompt缓存命中: {cache_key[:16]}...")
                    return response
                else:
                    # 已过期
                    del self.memory_cache[cache_key]

        elif self.cache_backend == "redis":
            try:
                cached = self.redis_client.get(cache_key)
                if cached:
                    print(f"Prompt缓存命中（Redis）: {cache_key[:16]}...")
                    return json.loads(cached)
            except Exception as e:
                print(f"从Redis获取Prompt缓存失败: {e}")

        return None

    def set(self, prompt: str, response: Any):
        """
        设置缓存

        Args:
            prompt: Prompt
            response: 响应
        """
        cache_key = self._get_cache_key(prompt)

        if self.cache_backend == "memory":
            # 如果缓存已满，移除最旧的
            if len(self.memory_cache) >= self.max_size:
                self.memory_cache.popitem(last=False)

            # 添加到缓存
            self.memory_cache[cache_key] = (response, time.time())

        elif self.cache_backend == "redis":
            try:
                self.redis_client.setex(
                    cache_key,
                    self.ttl,
                    json.dumps(response)
                )
            except Exception as e:
                print(f"设置Redis Prompt缓存失败: {e}")

    async def get_or_call(
        self,
        prompt: str,
        call_func: Callable,
        optimize_prompt: bool = False,
        optimizer: Optional[PromptOptimizer] = None
    ) -> Any:
        """
        从缓存获取或调用LLM

        Args:
            prompt: Prompt
            call_func: 调用函数
            optimize_prompt: 是否优化Prompt
            optimizer: Prompt优化器

        Returns:
            LLM响应
        """
        # 优化Prompt
        effective_prompt = prompt
        if optimize_prompt and optimizer:
            effective_prompt = optimizer.optimize(prompt)

        # 先尝试从缓存获取
        cached = self.get(effective_prompt)
        if cached is not None:
            return cached

        # 缓存未命中，调用LLM
        print(f"Prompt缓存未命中，调用LLM")
        response = await call_func(effective_prompt) if asyncio.iscoroutinefunction(call_func) else call_func(effective_prompt)

        # 存入缓存
        self.set(effective_prompt, response)

        return response

    def get_stats(self) -> Dict:
        """
        获取缓存统计

        Returns:
            缓存统计字典
        """
        if self.cache_backend == "memory":
            return {
                "backend": self.cache_backend,
                "current_size": len(self.memory_cache),
                "max_size": self.max_size,
                "usage_rate": len(self.memory_cache) / self.max_size
            }

        return {"backend": self.cache_backend}


# ============================================================================
# 4. 批量LLM调用
# ============================================================================

class BatchLLMCaller:
    """
    批量LLM调用器
    批量发送多个请求，提高效率
    """

    def __init__(self, max_concurrent: int = 10):
        """
        初始化批量LLM调用器

        Args:
            max_concurrent: 最大并发数
        """
        self.max_concurrent = max_concurrent
        self.semaphore = asyncio.Semaphore(max_concurrent)

    async def call(
        self,
        prompt: str,
        model_client: Any
    ) -> str:
        """
        单次调用

        Args:
            prompt: Prompt
            model_client: LLM客户端

        Returns:
            LLM响应
        """
        async with self.semaphore:
            if asyncio.iscoroutinefunction(model_client.ainvoke):
                return await model_client.ainvoke(prompt)
            else:
                return model_client.invoke(prompt)

    async def batch_call(
        self,
        prompts: List[str],
        model_client: Any
    ) -> List[str]:
        """
        批量调用

        Args:
            prompts: Prompt列表
            model_client: LLM客户端

        Returns:
            响应列表
        """
        tasks = [
            self.call(prompt, model_client)
            for prompt in prompts
        ]
        return await asyncio.gather(*tasks)

    async def batch_call_with_progress(
        self,
        prompts: List[str],
        model_client: Any,
        progress_callback: Optional[Callable[[int, int], None]] = None
    ) -> List[str]:
        """
        带进度的批量调用

        Args:
            prompts: Prompt列表
            model_client: LLM客户端
            progress_callback: 进度回调 (current, total)

        Returns:
            响应列表
        """
        results: List[str] = []
        total = len(prompts)

        for i, prompt in enumerate(prompts):
            if progress_callback:
                progress_callback(i + 1, total)

            response = await self.call(prompt, model_client)
            results.append(response)

        return results


# ============================================================================
# 5. LLM性能监控
# ============================================================================

class LLMPerformanceMonitor:
    """
    LLM性能监控器
    监控LLM调用性能
    """

    def __init__(self):
        self.call_history: List[Dict] = []

    def record_call(
        self,
        prompt_length: int,
        response_length: int,
        response_time: float,
        cache_hit: bool = False,
        prompt_optimized: bool = False
    ):
        """
        记录LLM调用

        Args:
            prompt_length: Prompt长度
            response_length: 响应长度
            response_time: 响应时间（秒）
            cache_hit: 是否缓存命中
            prompt_optimized: Prompt是否优化
        """
        self.call_history.append({
            "timestamp": time.time(),
            "prompt_length": prompt_length,
            "response_length": response_length,
            "response_time": response_time,
            "cache_hit": cache_hit,
            "prompt_optimized": prompt_optimized,
            "tokens_per_second": response_length / response_time if response_time > 0 else 0
        })

    def get_statistics(self) -> Dict:
        """
        获取统计信息

        Returns:
            统计信息字典
        """
        if not self.call_history:
            return {}

        response_times = [call["response_time"] for call in self.call_history]
        cache_hits = [call for call in self.call_history if call["cache_hit"]]

        return {
            "total_calls": len(self.call_history),
            "avg_response_time": sum(response_times) / len(response_times),
            "max_response_time": max(response_times),
            "min_response_time": min(response_times),
            "cache_hit_rate": len(cache_hits) / len(self.call_history),
            "avg_tokens_per_second": sum(call["tokens_per_second"] for call in self.call_history) / len(self.call_history)
        }


# ============================================================================
# 6. 装饰器
# ============================================================================

def optimize_prompt_decorator(optimizer: PromptOptimizer):
    """
    Prompt优化装饰器

    Args:
        optimizer: Prompt优化器
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(prompt: str, *args, **kwargs):
            # 优化Prompt
            optimized = optimizer.optimize(prompt)

            # 计算指标
            metrics = optimizer.calculate_metrics(prompt, optimized)

            print(f"Prompt优化:")
            print(f"  原始长度: {metrics.original_length}")
            print(f"  优化长度: {metrics.optimized_length}")
            print(f"  压缩比: {metrics.compression_ratio:.2%}")

            # 使用优化后的Prompt调用
            return await func(optimized, *args, **kwargs)

        return wrapper
    return decorator


def cache_prompt(cache: PromptCache):
    """
    Prompt缓存装饰器

    Args:
        cache: Prompt缓存
    """
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(prompt: str, *args, **kwargs):
            # 先尝试从缓存获取
            cached = cache.get(prompt)
            if cached is not None:
                return cached

            # 缓存未命中，调用函数
            response = await func(prompt, *args, **kwargs)

            # 存入缓存
            cache.set(prompt, response)

            return response

        return wrapper
    return decorator


# ============================================================================
# 7. 使用示例
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Phase 4.3 - Phase 5: LLM优化实施")
    print("=" * 60)

    # 示例1: Prompt优化
    print("\n1. Prompt优化示例")

    optimizer = PromptOptimizer()

    original_prompt = """
你是一位资深的建筑工程项目管理专家，拥有20年的丰富经验。
你曾经管理过多个大型建筑项目，包括住宅、商业综合体等。
你精通项目管理方法论（PMBOK、PRINCE2），熟悉建筑工程全生命周期。
请根据以下项目需求，制定项目计划：
项目名称：测试项目
项目类型：住宅
预算：1000万元
工期：12个月
"""

    optimized, metrics = optimizer.optimize_with_report(original_prompt)

    print(f"Prompt优化结果:")
    print(f"  原始长度: {metrics.original_length} 字符")
    print(f"  优化长度: {metrics.optimized_length} 字符")
    print(f"  Token减少: {metrics.token_reduction}")
    print(f"  压缩比: {metrics.compression_ratio:.2%}")

    # 示例2: 流式响应
    print("\n2. 流式响应示例")

    class MockLLMClient:
        """模拟LLM客户端"""

        async def ainvoke(self, prompt: str) -> str:
            await asyncio.sleep(0.5)
            return f"这是对Prompt的响应: {prompt[:20]}..."

    streaming_llm = StreamingLLM(MockLLMClient())

    async def test_streaming():
        def token_callback(token: str):
            print(f"收到token: {token[:20]}...")

        response = await streaming_llm.astream_to_string("测试Prompt", token_callback)
        print(f"完整响应: {response}")

    asyncio.run(test_streaming())

    # 示例3: Prompt缓存
    print("\n3. Prompt缓存示例")

    cache = PromptCache(max_size=10, ttl=60, cache_backend="memory")

    async def mock_llm_call(prompt: str) -> str:
        await asyncio.sleep(0.5)
        return f"响应: {prompt[:10]}..."

    # 第一次调用（缓存未命中）
    start = time.time()
    result1 = asyncio.run(cache.get_or_call("Prompt 1", mock_llm_call))
    time1 = time.time() - start
    print(f"第一次调用（未缓存）: {time1:.3f}s")

    # 第二次调用（缓存命中）
    start = time.time()
    result2 = asyncio.run(cache.get_or_call("Prompt 1", mock_llm_call))
    time2 = time.time() - start
    print(f"第二次调用（缓存命中）: {time2:.3f}s")

    # 缓存统计
    stats = cache.get_stats()
    print(f"缓存统计: {stats}")

    # 示例4: 批量调用
    print("\n4. 批量调用示例")

    batch_caller = BatchLLMCaller(max_concurrent=5)

    async def test_batch_call():
        prompts = [f"Prompt {i}" for i in range(10)]

        def progress_callback(current: int, total: int):
            print(f"进度: {current}/{total}")

        results = await batch_caller.batch_call_with_progress(
            prompts,
            MockLLMClient(),
            progress_callback
        )

        print(f"批量调用完成: {len(results)} 个响应")

    asyncio.run(test_batch_call())

    # 示例5: LLM性能监控
    print("\n5. LLM性能监控示例")

    monitor = LLMPerformanceMonitor()

    # 记录一些调用
    for i in range(10):
        monitor.record_call(
            prompt_length=100 + i * 10,
            response_length=200 + i * 20,
            response_time=0.5 + i * 0.1,
            cache_hit=(i % 3 == 0)
        )

    # 获取统计
    stats = monitor.get_statistics()
    print(f"LLM调用统计:")
    print(f"  总调用数: {stats['total_calls']}")
    print(f"  平均响应时间: {stats['avg_response_time']:.3f}s")
    print(f"  缓存命中率: {stats['cache_hit_rate']*100:.1f}%")
    print(f"  平均tokens/秒: {stats['avg_tokens_per_second']:.1f}")

    print("\n" + "=" * 60)
    print("Phase 4.3 - Phase 5: LLM优化实施完成")
    print("=" * 60)


# ============================================================================
# 8. 集成接口
# ============================================================================

class LLMOptimization:
    """
    LLM优化集成类
    整合所有LLM优化功能
    """

    def __init__(
        self,
        model_client: Any,
        max_cache_size: int = 1000,
        cache_ttl: int = 3600,
        max_concurrent: int = 10
    ):
        self.model_client = model_client
        self.prompt_optimizer = PromptOptimizer()
        self.streaming_llm = StreamingLLM(model_client)
        self.prompt_cache = PromptCache(
            max_size=max_cache_size,
            ttl=cache_ttl
        )
        self.batch_caller = BatchLLMCaller(max_concurrent=max_concurrent)
        self.monitor = LLMPerformanceMonitor()

    async def call(
        self,
        prompt: str,
        optimize: bool = True,
        use_cache: bool = True,
        stream: bool = False
    ) -> str:
        """
        调用LLM（支持优化、缓存、流式）

        Args:
            prompt: Prompt
            optimize: 是否优化Prompt
            use_cache: 是否使用缓存
            stream: 是否使用流式

        Returns:
            LLM响应
        """
        start_time = time.time()

        # 优化Prompt
        effective_prompt = prompt
        if optimize:
            effective_prompt = self.prompt_optimizer.optimize(prompt)

        # 从缓存获取或调用LLM
        if use_cache and not stream:
            cached = self.prompt_cache.get(effective_prompt)
            if cached is not None:
                self.monitor.record_call(
                    len(effective_prompt),
                    len(cached),
                    time.time() - start_time,
                    cache_hit=True,
                    prompt_optimized=optimize
                )
                return cached

        # 调用LLM
        if stream:
            response = await self.streaming_llm.astream_to_string(effective_prompt)
        else:
            response = await self.batch_caller.call(effective_prompt, self.model_client)

        # 存入缓存
        if use_cache:
            self.prompt_cache.set(effective_prompt, response)

        # 记录调用
        self.monitor.record_call(
            len(effective_prompt),
            len(response),
            time.time() - start_time,
            cache_hit=False,
            prompt_optimized=optimize
        )

        return response

    async def batch_call(
        self,
        prompts: List[str],
        optimize: bool = True
    ) -> List[str]:
        """
        批量调用

        Args:
            prompts: Prompt列表
            optimize: 是否优化Prompt

        Returns:
            响应列表
        """
        effective_prompts = [
            self.prompt_optimizer.optimize(p) if optimize else p
            for p in prompts
        ]

        return await self.batch_caller.batch_call(effective_prompts, self.model_client)

    def get_statistics(self) -> Dict:
        """获取统计信息"""
        return self.monitor.get_statistics()


# ============================================================================
# 导出接口
# ============================================================================

__all__ = [
    'PromptOptimizer',
    'StreamingLLM',
    'PromptCache',
    'BatchLLMCaller',
    'LLMPerformanceMonitor',
    'optimize_prompt_decorator',
    'cache_prompt',
    'LLMOptimization'
]
