"""
API性能优化 - 缓存层
Phase 4.1 - 性能优化实施
"""

import json
import hashlib
import time
from functools import lru_cache, wraps
from typing import Any, Callable, Optional
from datetime import datetime, timedelta
import asyncio
from collections import OrderedDict


class TTLCache:
    """带TTL的缓存类"""

    def __init__(self, maxsize: int = 128, ttl: int = 3600):
        """
        初始化TTL缓存

        Args:
            maxsize: 最大缓存条目数
            ttl: 缓存过期时间（秒）
        """
        self.maxsize = maxsize
        self.ttl = ttl
        self.cache: OrderedDict[str, tuple[Any, float]] = OrderedDict()

    def get(self, key: str) -> Optional[Any]:
        """
        获取缓存值

        Args:
            key: 缓存键

        Returns:
            缓存值，如果不存在或过期则返回None
        """
        if key not in self.cache:
            return None

        value, expire_time = self.cache[key]

        # 检查是否过期
        if time.time() > expire_time:
            del self.cache[key]
            return None

        # 移到最后（最近使用）
        self.cache.move_to_end(key)
        return value

    def set(self, key: str, value: Any) -> None:
        """
        设置缓存值

        Args:
            key: 缓存键
            value: 缓存值
        """
        # 如果已存在，删除旧的
        if key in self.cache:
            del self.cache[key]

        # 如果已满，删除最老的
        elif len(self.cache) >= self.maxsize:
            self.cache.popitem(last=False)

        # 设置新值
        self.cache[key] = (value, time.time() + self.ttl)
        self.cache.move_to_end(key)

    def clear(self) -> None:
        """清空缓存"""
        self.cache.clear()

    def get_stats(self) -> dict:
        """
        获取缓存统计信息

        Returns:
            缓存统计信息
        """
        return {
            'size': len(self.cache),
            'maxsize': self.maxsize,
            'ttl': self.ttl,
            'usage_rate': len(self.cache) / self.maxsize if self.maxsize > 0 else 0
        }


# 创建全局缓存实例
agent_cache = TTLCache(maxsize=128, ttl=3600)  # Agent缓存，1小时过期
ontology_cache = TTLCache(maxsize=256, ttl=7200)  # 本体缓存，2小时过期
chat_cache = TTLCache(maxsize=512, ttl=300)  # 聊天缓存，5分钟过期


def cache_response(cache_key_prefix: str, ttl: int = 3600):
    """
    响应缓存装饰器

    Args:
        cache_key_prefix: 缓存键前缀
        ttl: 缓存过期时间（秒）

    Returns:
        装饰器函数
    """
    def decorator(func: Callable):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            # 生成缓存键
            cache_key = _generate_cache_key(cache_key_prefix, *args, **kwargs)

            # 尝试从缓存获取
            cached = agent_cache.get(cache_key)
            if cached is not None:
                return cached

            # 执行函数
            result = await func(*args, **kwargs)

            # 缓存结果
            agent_cache.set(cache_key, result)

            return result

        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            # 生成缓存键
            cache_key = _generate_cache_key(cache_key_prefix, *args, **kwargs)

            # 尝试从缓存获取
            cached = agent_cache.get(cache_key)
            if cached is not None:
                return cached

            # 执行函数
            result = func(*args, **kwargs)

            # 缓存结果
            agent_cache.set(cache_key, result)

            return result

        # 根据函数是否为协程返回对应的包装器
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper

    return decorator


def _generate_cache_key(prefix: str, *args, **kwargs) -> str:
    """
    生成缓存键

    Args:
        prefix: 缓存键前缀
        *args: 位置参数
        **kwargs: 关键字参数

    Returns:
        缓存键
    """
    # 将参数序列化为字符串
    args_str = json.dumps([str(arg) for arg in args], sort_keys=True)
    kwargs_str = json.dumps(kwargs, sort_keys=True)

    # 生成哈希
    key_str = f"{prefix}:{args_str}:{kwargs_str}"
    key_hash = hashlib.md5(key_str.encode()).hexdigest()

    return key_hash


# 使用LRU缓存优化常用函数
@lru_cache(maxsize=128)
def get_agent_info_cached(agent_id: str) -> dict:
    """
    获取Agent信息（带缓存）

    Args:
        agent_id: Agent ID

    Returns:
        Agent信息
    """
    # 这里应该是从数据库或配置文件加载
    # 暂时返回示例数据
    agents = {
        'project': {
            'id': 'project',
            'name': '项目管理Agent',
            'description': '负责项目管理相关任务',
            'skills': ['项目规划', '进度管理', '资源协调', '风险控制'],
            'status': 'idle'
        },
        'process': {
            'id': 'process',
            'name': '施工流程Agent',
            'description': '负责施工流程相关任务',
            'skills': ['流程设计', '进度跟踪', '质量检查'],
            'status': 'idle'
        }
    }

    return agents.get(agent_id, {})


@lru_cache(maxsize=256)
def get_term_definition_cached(term: str) -> dict:
    """
    获取术语定义（带缓存）

    Args:
        term: 术语

    Returns:
        术语定义
    """
    # 这里应该是从本体数据库查询
    # 暂时返回示例数据
    terms = {
        '混凝土': {
            'term': '混凝土',
            'definition': '混凝土是指由胶凝材料、颗粒状集料、水以及需要加入的化学外加剂和矿物掺合料按适当比例拌制、成型、养护硬化而成的人造石材。',
            'category': '建筑材料'
        },
        '项目管理': {
            'term': '项目管理',
            'definition': '项目管理是指运用专门的知识、技能、工具和方法，使项目能够在有限资源限定条件下，实现或超过设定的需求和期望。',
            'category': '管理'
        }
    }

    return terms.get(term, {})


class CacheManager:
    """缓存管理器"""

    def __init__(self):
        """初始化缓存管理器"""
        self.caches = {
            'agent': agent_cache,
            'ontology': ontology_cache,
            'chat': chat_cache
        }

    def get_cache(self, cache_name: str) -> Optional[TTLCache]:
        """
        获取缓存实例

        Args:
            cache_name: 缓存名称

        Returns:
            缓存实例
        """
        return self.caches.get(cache_name)

    def clear_cache(self, cache_name: Optional[str] = None) -> None:
        """
        清空缓存

        Args:
            cache_name: 缓存名称，如果为None则清空所有缓存
        """
        if cache_name:
            cache = self.caches.get(cache_name)
            if cache:
                cache.clear()
        else:
            for cache in self.caches.values():
                cache.clear()

    def get_all_stats(self) -> dict:
        """
        获取所有缓存的统计信息

        Returns:
            缓存统计信息字典
        """
        return {
            name: cache.get_stats()
            for name, cache in self.caches.items()
        }


# 创建全局缓存管理器
cache_manager = CacheManager()


if __name__ == '__main__':
    # 测试代码
    print("=== 缓存测试 ===")

    # 测试TTLCache
    cache = TTLCache(maxsize=5, ttl=10)
    cache.set('key1', 'value1')
    cache.set('key2', 'value2')

    print(f"Get key1: {cache.get('key1')}")
    print(f"Cache stats: {cache.get_stats()}")

    # 测试缓存装饰器
    @cache_response(cache_key_prefix='test', ttl=60)
    def expensive_function(x: int) -> int:
        print(f"Computing for {x}")
        return x * x

    print(f"First call: {expensive_function(5)}")
    print(f"Second call: {expensive_function(5)}")

    # 测试LRU缓存
    print(f"Get agent info (first): {get_agent_info_cached('project')}")
    print(f"Get agent info (second): {get_agent_info_cached('project')}")

    # 测试缓存管理器
    print(f"All cache stats: {cache_manager.get_all_stats()}")

    print("\n✅ 缓存测试完成")
