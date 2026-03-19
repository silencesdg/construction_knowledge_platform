"""
并发优化 - 资源管理
Phase 4.1 - 性能优化实施
"""

from typing import Dict, List, Any, Optional, Callable
import asyncio
import time
import psutil
import resource
from dataclasses import dataclass
from collections import deque


@dataclass
class ResourceUsage:
    """资源使用情况"""
    cpu_percent: float
    memory_percent: float
    memory_mb: float
    disk_io: Dict[str, float]
    network_io: Dict[str, float]
    timestamp: float


class ResourceMonitor:
    """资源监控器"""

    def __init__(self, interval: float = 1.0):
        """
        初始化资源监控器

        Args:
            interval: 监控间隔（秒）
        """
        self.interval = interval
        self.history: deque = deque(maxlen=1000)
        self.thresholds = {
            'cpu_percent': 80.0,
            'memory_percent': 80.0
        }

    def get_current_usage(self) -> ResourceUsage:
        """
        获取当前资源使用情况

        Returns:
            资源使用情况
        """
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory = psutil.virtual_memory()

        # 磁盘IO
        disk_io = psutil.disk_io_counters()
        disk_io_stats = {
            'read_bytes': disk_io.read_bytes if disk_io else 0,
            'write_bytes': disk_io.write_bytes if disk_io else 0
        }

        # 网络IO
        network_io = psutil.net_io_counters()
        network_io_stats = {
            'bytes_sent': network_io.bytes_sent if network_io else 0,
            'bytes_recv': network_io.bytes_recv if network_io else 0
        }

        usage = ResourceUsage(
            cpu_percent=cpu_percent,
            memory_percent=memory.percent,
            memory_mb=memory.used / (1024 * 1024),
            disk_io=disk_io_stats,
            network_io=network_io_stats,
            timestamp=time.time()
        )

        self.history.append(usage)
        return usage

    def get_average_usage(self, duration: float = 60.0) -> Optional[ResourceUsage]:
        """
        获取平均资源使用情况

        Args:
            duration: 时间窗口（秒）

        Returns:
            平均资源使用情况
        """
        now = time.time()
        recent_usage = [
            u for u in self.history
            if now - u.timestamp <= duration
        ]

        if not recent_usage:
            return None

        return ResourceUsage(
            cpu_percent=sum(u.cpu_percent for u in recent_usage) / len(recent_usage),
            memory_percent=sum(u.memory_percent for u in recent_usage) / len(recent_usage),
            memory_mb=sum(u.memory_mb for u in recent_usage) / len(recent_usage),
            disk_io={},
            network_io={},
            timestamp=now
        )

    def check_thresholds(self, usage: Optional[ResourceUsage] = None) -> Dict[str, bool]:
        """
        检查资源使用是否超过阈值

        Args:
            usage: 资源使用情况，不指定则使用当前值

        Returns:
            阈值检查结果
        """
        if usage is None:
            usage = self.get_current_usage()

        return {
            'cpu_exceeded': usage.cpu_percent > self.thresholds['cpu_percent'],
            'memory_exceeded': usage.memory_percent > self.thresholds['memory_percent']
        }

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        avg_usage = self.get_average_usage()

        return {
            'history_size': len(self.history),
            'current_usage': self.get_current_usage().__dict__,
            'average_usage': avg_usage.__dict__ if avg_usage else None,
            'thresholds': self.thresholds
        }


class ConnectionPool:
    """连接池"""

    def __init__(self, pool_size: int = 10, timeout: float = 30.0):
        """
        初始化连接池

        Args:
            pool_size: 池大小
            timeout: 超时时间
        """
        self.pool_size = pool_size
        self.timeout = timeout
        self.available: deque = deque()
        self.in_use: Dict[str, Any] = {}
        self.stats: Dict[str, int] = {
            'total_created': 0,
            'total_acquired': 0,
            'total_released': 0,
            'total_errors': 0
        }
        self.factory: Optional[Callable] = None

    def set_factory(self, factory: Callable) -> None:
        """
        设置连接工厂函数

        Args:
            factory: 工厂函数
        """
        self.factory = factory

    async def acquire(self) -> Any:
        """
        获取连接

        Returns:
            连接对象
        """
        # 尝试从可用池获取
        if self.available:
            conn = self.available.popleft()
            self.in_use[id(conn)] = conn
            self.stats['total_acquired'] += 1
            return conn

        # 创建新连接
        if len(self.in_use) < self.pool_size:
            if self.factory is None:
                raise ValueError("Factory not set")

            try:
                if asyncio.iscoroutinefunction(self.factory):
                    conn = await self.factory()
                else:
                    loop = asyncio.get_event_loop()
                    from concurrent.futures import ThreadPoolExecutor
                    with ThreadPoolExecutor() as executor:
                        conn = await asyncio.wait_for(
                            loop.run_in_executor(executor, self.factory),
                            timeout=self.timeout
                        )

                self.in_use[id(conn)] = conn
                self.stats['total_created'] += 1
                self.stats['total_acquired'] += 1
                return conn
            except Exception as e:
                self.stats['total_errors'] += 1
                raise

        # 等待连接释放
        while not self.available:
            await asyncio.sleep(0.01)

        return await self.acquire()

    async def release(self, conn: Any) -> None:
        """
        释放连接

        Args:
            conn: 连接对象
        """
        conn_id = id(conn)

        if conn_id in self.in_use:
            del self.in_use[conn_id]
            self.available.append(conn)
            self.stats['total_released'] += 1

    async def close_all(self) -> None:
        """关闭所有连接"""
        # 关闭使用中的连接
        for conn in self.in_use.values():
            try:
                if hasattr(conn, 'close'):
                    await conn.close()
            except Exception:
                pass

        # 关闭可用连接
        while self.available:
            conn = self.available.popleft()
            try:
                if hasattr(conn, 'close'):
                    await conn.close()
            except Exception:
                pass

        self.in_use.clear()
        self.available.clear()

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            **self.stats,
            'pool_size': self.pool_size,
            'available': len(self.available),
            'in_use': len(self.in_use),
            'utilization': len(self.in_use) / self.pool_size if self.pool_size > 0 else 0
        }


class ResourceManager:
    """资源管理器"""

    def __init__(self):
        """初始化资源管理器"""
        self.resource_monitor = ResourceMonitor()
        self.pools: Dict[str, ConnectionPool] = {}
        self.limits: Dict[str, float] = {
            'max_memory_mb': 1024.0,
            'max_cpu_percent': 80.0
        }

    def register_pool(self, pool_name: str, pool: ConnectionPool) -> None:
        """
        注册连接池

        Args:
            pool_name: 池名称
            pool: 连接池
        """
        self.pools[pool_name] = pool

    async def get_pool(self, pool_name: str) -> ConnectionPool:
        """
        获取连接池

        Args:
            pool_name: 池名称

        Returns:
            连接池
        """
        if pool_name not in self.pools:
            raise ValueError(f"Pool {pool_name} not found")

        return self.pools[pool_name]

    async def check_resources(self) -> Dict[str, Any]:
        """
        检查资源使用情况

        Returns:
            资源检查结果
        """
        current_usage = self.resource_monitor.get_current_usage()
        threshold_check = self.resource_monitor.check_thresholds(current_usage)

        return {
            'current_usage': current_usage.__dict__,
            'threshold_check': threshold_check,
            'limits': self.limits,
            'within_limits': not any(threshold_check.values())
        }

    async def optimize_resources(self) -> Dict[str, Any]:
        """
        优化资源使用

        Returns:
            优化结果
        """
        # 获取当前资源使用
        resource_check = await self.check_resources()

        optimizations = []

        # 如果CPU过高
        if resource_check['threshold_check']['cpu_exceeded']:
            optimizations.append({
                'type': 'cpu',
                'action': 'reduce_concurrency',
                'description': 'Reduce concurrency to lower CPU usage'
            })

        # 如果内存过高
        if resource_check['threshold_check']['memory_exceeded']:
            optimizations.append({
                'type': 'memory',
                'action': 'clear_cache',
                'description': 'Clear cache to reduce memory usage'
            })

        return {
            'resource_check': resource_check,
            'optimizations': optimizations
        }

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'resource_monitor': self.resource_monitor.get_stats(),
            'pools': {
                name: pool.get_stats()
                for name, pool in self.pools.items()
            },
            'limits': self.limits
        }


# 创建全局资源管理器
resource_manager = ResourceManager()


class MemoryCache:
    """内存缓存"""

    def __init__(self, max_size: int = 1000, ttl: int = 3600):
        """
        初始化内存缓存

        Args:
            max_size: 最大缓存条目数
            ttl: 缓存过期时间（秒）
        """
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.max_size = max_size
        self.ttl = ttl
        self.stats: Dict[str, int] = {
            'hits': 0,
            'misses': 0,
            'evictions': 0
        }

    def get(self, key: str) -> Optional[Any]:
        """
        获取缓存

        Args:
            key: 缓存键

        Returns:
            缓存值，不存在则返回None
        """
        if key not in self.cache:
            self.stats['misses'] += 1
            return None

        entry = self.cache[key]

        # 检查是否过期
        if time.time() - entry['timestamp'] > self.ttl:
            del self.cache[key]
            self.stats['misses'] += 1
            return None

        self.stats['hits'] += 1
        return entry['value']

    def set(self, key: str, value: Any) -> None:
        """
        设置缓存

        Args:
            key: 缓存键
            value: 缓存值
        """
        # 检查缓存大小
        if len(self.cache) >= self.max_size:
            # 简单的LRU策略：删除最早的条目
            oldest_key = min(self.cache.keys(),
                             key=lambda k: self.cache[k]['timestamp'])
            del self.cache[oldest_key]
            self.stats['evictions'] += 1

        self.cache[key] = {
            'value': value,
            'timestamp': time.time()
        }

    def clear(self) -> None:
        """清空缓存"""
        self.cache.clear()

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        total_requests = self.stats['hits'] + self.stats['misses']

        return {
            **self.stats,
            'current_size': len(self.cache),
            'hit_rate': self.stats['hits'] / total_requests if total_requests > 0 else 0
        }


# 创建全局内存缓存
memory_cache = MemoryCache(max_size=1000, ttl=3600)


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 资源管理测试 ===")

        # 测试资源监控器
        monitor = ResourceMonitor()
        usage = monitor.get_current_usage()

        print(f"CPU: {usage.cpu_percent}%")
        print(f"Memory: {usage.memory_percent}% ({usage.memory_mb}MB)")

        avg_usage = monitor.get_average_usage(duration=10.0)
        print(f"Average CPU: {avg_usage.cpu_percent if avg_usage else 0}%")

        # 测试连接池
        pool = ConnectionPool(pool_size=5)

        async def create_conn():
            await asyncio.sleep(0.01)
            return f"Connection_{time.time()}"

        pool.set_factory(create_conn)

        # 获取连接
        conn1 = await pool.acquire()
        conn2 = await pool.acquire()

        print(f"Acquired connections")

        # 释放连接
        await pool.release(conn1)
        await pool.release(conn2)

        stats = pool.get_stats()
        print(f"Pool stats: {stats}")

        # 测试内存缓存
        cache = MemoryCache(max_size=10)

        cache.set('key1', 'value1')
        cache.set('key2', 'value2')

        value1 = cache.get('key1')
        value2 = cache.get('key2')
        value3 = cache.get('key3')

        print(f"Cache values: {value1}, {value2}, {value3}")

        stats = cache.get_stats()
        print(f"Cache stats: {stats}")

        print("\n✅ 资源管理测试完成")

    asyncio.run(test())
