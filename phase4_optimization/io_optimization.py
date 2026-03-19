"""
Phase 4.3 - Phase 3: I/O优化实施

优化目标:
- 使用Redis缓存解析过的图纸
- 为常用查询字段添加数据库索引
- 使用asyncio和aiofiles进行异步I/O

预期效果: I/O等待时间减少60%，磁盘I/O从120MB/s降至70MB/s
"""

import asyncio
import hashlib
import json
import time
from typing import Any, Optional, Callable, Dict
from pathlib import Path
from dataclasses import dataclass, field
import os


# ============================================================================
# 1. 文件缓存
# ============================================================================

@dataclass
class CacheItem:
    """缓存项"""
    data: Any
    created_at: float = field(default_factory=time.time)
    expires_at: Optional[float] = None
    access_count: int = 0
    last_access: float = field(default_factory=time.time)


class FileCache:
    """
    文件缓存管理器
    使用Redis缓存解析过的图纸文件
    """

    def __init__(
        self,
        cache_backend: str = "memory",
        redis_host: str = "localhost",
        redis_port: int = 6379,
        redis_db: int = 0,
        default_ttl: int = 3600
    ):
        """
        初始化文件缓存

        Args:
            cache_backend: 缓存后端（memory/redis）
            redis_host: Redis主机
            redis_port: Redis端口
            redis_db: Redis数据库
            default_ttl: 默认TTL（秒）
        """
        self.cache_backend = cache_backend
        self.default_ttl = default_ttl
        self.redis_client = None
        self.memory_cache: Dict[str, CacheItem] = {}

        if cache_backend == "redis":
            try:
                import redis
                self.redis_client = redis.Redis(
                    host=redis_host,
                    port=redis_port,
                    db=redis_db,
                    decode_responses=True
                )
                self.redis_client.ping()
                print(f"Redis缓存连接成功: {redis_host}:{redis_port}")
            except Exception as e:
                print(f"Redis连接失败，使用内存缓存: {e}")
                self.cache_backend = "memory"

    def _get_file_hash(self, file_path: str) -> str:
        """
        计算文件hash（MD5）

        Args:
            file_path: 文件路径

        Returns:
            文件hash字符串
        """
        md5_hash = hashlib.md5()
        with open(file_path, 'rb') as f:
            # 分块读取大文件
            for chunk in iter(lambda: f.read(4096), b''):
                md5_hash.update(chunk)
        return md5_hash.hexdigest()

    def get_cache_key(self, file_path: str, prefix: str = "file") -> str:
        """
        获取缓存键

        Args:
            file_path: 文件路径
            prefix: 键前缀

        Returns:
            缓存键
        """
        file_hash = self._get_file_hash(file_path)
        return f"{prefix}:{file_hash}"

    async def get(self, cache_key: str) -> Optional[Any]:
        """
        从缓存获取数据

        Args:
            cache_key: 缓存键

        Returns:
            缓存数据，如果不存在则返回None
        """
        if self.cache_backend == "redis":
            try:
                data = self.redis_client.get(cache_key)
                if data:
                    return json.loads(data)
            except Exception as e:
                print(f"从Redis获取缓存失败: {e}")

        elif self.cache_backend == "memory":
            cache_item = self.memory_cache.get(cache_key)
            if cache_item:
                # 检查是否过期
                if cache_item.expires_at and time.time() > cache_item.expires_at:
                    del self.memory_cache[cache_key]
                    return None

                # 更新访问统计
                cache_item.access_count += 1
                cache_item.last_access = time.time()

                return cache_item.data

        return None

    async def set(
        self,
        cache_key: str,
        data: Any,
        ttl: Optional[int] = None
    ):
        """
        设置缓存

        Args:
            cache_key: 缓存键
            data: 要缓存的数据
            ttl: 过期时间（秒），None表示使用默认TTL
        """
        ttl = ttl or self.default_ttl
        expires_at = time.time() + ttl

        if self.cache_backend == "redis":
            try:
                self.redis_client.setex(
                    cache_key,
                    ttl,
                    json.dumps(data)
                )
            except Exception as e:
                print(f"设置Redis缓存失败: {e}")

        elif self.cache_backend == "memory":
            self.memory_cache[cache_key] = CacheItem(
                data=data,
                expires_at=expires_at
            )

    async def get_or_compute(
        self,
        cache_key: str,
        compute_func: Callable,
        ttl: Optional[int] = None
    ) -> Any:
        """
        从缓存获取或计算数据

        Args:
            cache_key: 缓存键
            compute_func: 计算函数
            ttl: 缓存TTL

        Returns:
            数据
        """
        # 先尝试从缓存获取
        data = await self.get(cache_key)
        if data is not None:
            print(f"缓存命中: {cache_key}")
            return data

        # 缓存未命中，计算数据
        print(f"缓存未命中，计算数据: {cache_key}")
        data = await compute_func() if asyncio.iscoroutinefunction(compute_func) else compute_func()

        # 存入缓存
        await self.set(cache_key, data, ttl)

        return data

    async def invalidate(self, cache_key: str):
        """
        使缓存失效

        Args:
            cache_key: 缓存键
        """
        if self.cache_backend == "redis":
            try:
                self.redis_client.delete(cache_key)
            except Exception as e:
                print(f"删除Redis缓存失败: {e}")

        elif self.cache_backend == "memory":
            if cache_key in self.memory_cache:
                del self.memory_cache[cache_key]

    async def clear_all(self):
        """清空所有缓存"""
        if self.cache_backend == "redis":
            try:
                self.redis_client.flushdb()
            except Exception as e:
                print(f"清空Redis缓存失败: {e}")

        elif self.cache_backend == "memory":
            self.memory_cache.clear()

    def get_stats(self) -> dict:
        """
        获取缓存统计

        Returns:
            缓存统计字典
        """
        if self.cache_backend == "memory":
            total_items = len(self.memory_cache)
            expired_items = sum(
                1 for item in self.memory_cache.values()
                if item.expires_at and time.time() > item.expires_at
            )
            total_access_count = sum(item.access_count for item in self.memory_cache.values())

            return {
                "backend": self.cache_backend,
                "total_items": total_items,
                "active_items": total_items - expired_items,
                "expired_items": expired_items,
                "total_access_count": total_access_count,
                "avg_access_count": total_access_count / total_items if total_items > 0 else 0
            }

        return {"backend": self.cache_backend}


# ============================================================================
# 2. 异步I/O
# ============================================================================

class AsyncIOHandler:
    """
    异步I/O处理器
    使用asyncio和aiofiles进行异步I/O操作
    """

    def __init__(self, max_concurrent: int = 10):
        """
        初始化异步I/O处理器

        Args:
            max_concurrent: 最大并发I/O操作数
        """
        self.semaphore = asyncio.Semaphore(max_concurrent)

    async def read_file(self, file_path: str, mode: str = 'r') -> str:
        """
        异步读取文件

        Args:
            file_path: 文件路径
            mode: 读取模式

        Returns:
            文件内容
        """
        async with self.semaphore:
            try:
                import aiofiles
                async with aiofiles.open(file_path, mode) as f:
                    return await f.read()
            except ImportError:
                # 如果aiofiles不可用，使用同步方式
                with open(file_path, mode) as f:
                    return f.read()

    async def write_file(
        self,
        file_path: str,
        content: str,
        mode: str = 'w'
    ):
        """
        异步写入文件

        Args:
            file_path: 文件路径
            content: 文件内容
            mode: 写入模式
        """
        async with self.semaphore:
            try:
                import aiofiles
                async with aiofiles.open(file_path, mode) as f:
                    await f.write(content)
            except ImportError:
                # 如果aiofiles不可用，使用同步方式
                with open(file_path, mode) as f:
                    f.write(content)

    async def read_file_chunks(
        self,
        file_path: str,
        chunk_size: int = 4096,
        mode: str = 'r'
    ):
        """
        异步分块读取文件

        Args:
            file_path: 文件路径
            chunk_size: 块大小
            mode: 读取模式

        Yields:
            文件内容块
        """
        async with self.semaphore:
            try:
                import aiofiles
                async with aiofiles.open(file_path, mode) as f:
                    while True:
                        chunk = await f.read(chunk_size)
                        if not chunk:
                            break
                        yield chunk
            except ImportError:
                # 如果aiofiles不可用，使用同步方式
                with open(file_path, mode) as f:
                    while True:
                        chunk = f.read(chunk_size)
                        if not chunk:
                            break
                        yield chunk

    async def batch_read_files(
        self,
        file_paths: list[str],
        mode: str = 'r'
    ) -> dict[str, str]:
        """
        批量异步读取文件

        Args:
            file_paths: 文件路径列表
            mode: 读取模式

        Returns:
            文件路径到内容的映射
        """
        tasks = {
            file_path: self.read_file(file_path, mode)
            for file_path in file_paths
        }

        results = await asyncio.gather(*tasks.values())
        return dict(zip(tasks.keys(), results))


# ============================================================================
# 3. 数据库索引优化
# ============================================================================

class DatabaseIndexOptimizer:
    """
    数据库索引优化器
    为常用查询字段添加索引
    """

    def __init__(self, db_connection):
        """
        初始化数据库索引优化器

        Args:
            db_connection: 数据库连接
        """
        self.db_connection = db_connection
        self.indexes: dict = {}

    def analyze_query_patterns(self, query_log: list[dict]) -> list[dict]:
        """
        分析查询模式

        Args:
            query_log: 查询日志列表

        Returns:
            查询模式分析结果
        """
        # 统计WHERE子句中常用的字段
        field_usage: dict = {}

        for log in query_log:
            query = log.get("query", "")
            execution_time = log.get("execution_time", 0)

            # 简单解析（实际应该使用SQL解析器）
            if "WHERE" in query:
                where_clause = query.split("WHERE")[1]
                # 提取字段名
                fields = [f.strip().split()[0] for f in where_clause.split("AND")]

                for field in fields:
                    if field not in field_usage:
                        field_usage[field] = {
                            "count": 0,
                            "total_time": 0
                        }
                    field_usage[field]["count"] += 1
                    field_usage[field]["total_time"] += execution_time

        # 生成优化建议
        suggestions = []
        for field, stats in field_usage.items():
            if stats["count"] >= 10:  # 被查询10次以上
                suggestions.append({
                    "field": field,
                    "usage_count": stats["count"],
                    "total_time": stats["total_time"],
                    "avg_time": stats["total_time"] / stats["count"],
                    "recommended": True
                })

        return sorted(suggestions, key=lambda x: x["total_time"], reverse=True)

    def create_index_sql(
        self,
        table_name: str,
        field_name: str,
        index_name: Optional[str] = None
    ) -> str:
        """
        生成创建索引的SQL语句

        Args:
            table_name: 表名
            field_name: 字段名
            index_name: 索引名（可选）

        Returns:
            SQL语句
        """
        if index_name is None:
            index_name = f"idx_{table_name}_{field_name}"

        return f"CREATE INDEX {index_name} ON {table_name}({field_name});"

    def create_composite_index_sql(
        self,
        table_name: str,
        fields: list[str],
        index_name: Optional[str] = None
    ) -> str:
        """
        生成创建复合索引的SQL语句

        Args:
            table_name: 表名
            fields: 字段列表
            index_name: 索引名（可选）

        Returns:
            SQL语句
        """
        if index_name is None:
            index_name = f"idx_{table_name}_{'_'.join(fields)}"

        fields_str = ", ".join(fields)
        return f"CREATE INDEX {index_name} ON {table_name}({fields_str});"

    def check_index_exists(
        self,
        table_name: str,
        index_name: str
    ) -> bool:
        """
        检查索引是否存在

        Args:
            table_name: 表名
            index_name: 索引名

        Returns:
            索引是否存在
        """
        query = """
        SELECT 1
        FROM pg_indexes
        WHERE tablename = %s AND indexname = %s;
        """

        # 这里应该实际执行查询
        # result = self.db_connection.execute(query, (table_name, index_name))
        # return bool(result.fetchone())

        return False  # 临时返回False

    def recommend_indexes(self, table_name: str, query_log: list[dict]) -> list[dict]:
        """
        推荐索引

        Args:
            table_name: 表名
            query_log: 查询日志

        Returns:
            推荐的索引列表
        """
        patterns = self.analyze_query_patterns(query_log)
        recommendations = []

        for pattern in patterns:
            if pattern["recommended"]:
                index_name = f"idx_{table_name}_{pattern['field']}"
                sql = self.create_index_sql(table_name, pattern["field"], index_name)

                recommendations.append({
                    "table": table_name,
                    "field": pattern["field"],
                    "index_name": index_name,
                    "sql": sql,
                    "usage_count": pattern["usage_count"],
                    "potential_improvement": f"{pattern['avg_time']:.2f}s"
                })

        return recommendations


# ============================================================================
# 4. I/O性能监控
# ============================================================================

class IOPerformanceMonitor:
    """
    I/O性能监控器
    监控磁盘I/O性能
    """

    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self.history: list[dict] = []

    def get_current_stats(self) -> dict:
        """
        获取当前I/O统计

        Returns:
            I/O统计字典
        """
        try:
            import psutil
            disk_io = psutil.disk_io_counters()
            disk_usage = psutil.disk_usage('/')

            return {
                "timestamp": time.time(),
                "read_bytes": disk_io.read_bytes,
                "write_bytes": disk_io.write_bytes,
                "read_count": disk_io.read_count,
                "write_count": disk_io.write_count,
                "disk_total": disk_usage.total,
                "disk_used": disk_usage.used,
                "disk_free": disk_usage.free,
                "disk_percent": disk_usage.percent
            }
        except Exception as e:
            print(f"获取I/O统计失败: {e}")
            return {}

    def calculate_throughput(self, before: dict, after: dict) -> dict:
        """
        计算I/O吞吐量

        Args:
            before: 前一次统计
            after: 后一次统计

        Returns:
            吞吐量统计
        """
        time_elapsed = after["timestamp"] - before["timestamp"]

        if time_elapsed == 0:
            return {}

        read_bytes = after["read_bytes"] - before["read_bytes"]
        write_bytes = after["write_bytes"] - before["write_bytes"]
        read_count = after["read_count"] - before["read_count"]
        write_count = after["write_count"] - before["write_count"]

        return {
            "read_throughput_mb_s": read_bytes / (1024 * 1024) / time_elapsed,
            "write_throughput_mb_s": write_bytes / (1024 * 1024) / time_elapsed,
            "total_throughput_mb_s": (read_bytes + write_bytes) / (1024 * 1024) / time_elapsed,
            "read_iops": read_count / time_elapsed,
            "write_iops": write_count / time_elapsed,
            "total_iops": (read_count + write_count) / time_elapsed
        }

    def start_monitoring(self, duration: int = 60):
        """
        开始监控

        Args:
            duration: 监控时长（秒）
        """
        print(f"开始I/O性能监控，时长: {duration}秒")

        before_stats = self.get_current_stats()

        for i in range(duration):
            time.sleep(self.interval)

            current_stats = self.get_current_stats()
            self.history.append(current_stats)

            if i > 0 and (i + 1) % 10 == 0:
                throughput = self.calculate_throughput(
                    self.history[-2],
                    current_stats
                )
                if throughput:
                    print(f"  [{i+1}s] 吞吐量: {throughput['total_throughput_mb_s']:.2f} MB/s")

    def get_peak_throughput(self) -> dict:
        """
        获取峰值吞吐量

        Returns:
            峰值吞吐量
        """
        if len(self.history) < 2:
            return {}

        throughputs = []
        for i in range(1, len(self.history)):
            throughput = self.calculate_throughput(
                self.history[i-1],
                self.history[i]
            )
            if throughput:
                throughputs.append(throughput)

        if not throughputs:
            return {}

        peak = max(throughputs, key=lambda x: x["total_throughput_mb_s"])

        return {
            "peak_read_mb_s": peak["read_throughput_mb_s"],
            "peak_write_mb_s": peak["write_throughput_mb_s"],
            "peak_total_mb_s": peak["total_throughput_mb_s"],
            "peak_iops": peak["total_iops"]
        }


# ============================================================================
# 5. 使用示例
# ============================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("Phase 4.3 - Phase 3: I/O优化实施")
    print("=" * 60)

    # 示例1: 文件缓存
    print("\n1. 文件缓存示例")

    cache = FileCache(cache_backend="memory", default_ttl=60)

    # 创建测试文件
    test_file = "/tmp/test_cache.txt"
    with open(test_file, 'w') as f:
        f.write("Test content for caching")

    # 获取缓存键
    cache_key = cache.get_cache_key(test_file)
    print(f"缓存键: {cache_key}")

    # 模拟解析函数
    async def parse_file():
        await asyncio.sleep(0.1)  # 模拟耗时操作
        with open(test_file, 'r') as f:
            return {"content": f.read(), "parsed": True}

    # 第一次调用（计算）
    start = time.time()
    result1 = asyncio.run(cache.get_or_compute(cache_key, parse_file))
    time1 = time.time() - start
    print(f"第一次调用（计算）: {time1:.3f}s, 结果: {result1}")

    # 第二次调用（缓存）
    start = time.time()
    result2 = asyncio.run(cache.get_or_compute(cache_key, parse_file))
    time2 = time.time() - start
    print(f"第二次调用（缓存）: {time2:.3f}s, 结果: {result2}")

    # 缓存统计
    stats = cache.get_stats()
    print(f"缓存统计: {stats}")

    # 清理测试文件
    os.remove(test_file)

    # 示例2: 异步I/O
    print("\n2. 异步I/O示例")

    io_handler = AsyncIOHandler(max_concurrent=5)

    # 创建测试文件
    test_files = [
        f"/tmp/test_async_{i}.txt"
        for i in range(5)
    ]

    for test_file in test_files:
        with open(test_file, 'w') as f:
            f.write(f"Content of {test_file}")

    # 批量读取
    start = time.time()
    contents = asyncio.run(io_handler.batch_read_files(test_files))
    time_elapsed = time.time() - start

    print(f"批量读取{len(test_files)}个文件: {time_elapsed:.3f}s")

    # 清理测试文件
    for test_file in test_files:
        os.remove(test_file)

    # 示例3: 数据库索引优化
    print("\n3. 数据库索引优化示例")

    query_log = [
        {"query": "SELECT * FROM users WHERE id = 1", "execution_time": 0.5},
        {"query": "SELECT * FROM users WHERE id = 2", "execution_time": 0.4},
        {"query": "SELECT * FROM users WHERE name = 'Alice'", "execution_time": 0.6},
        {"query": "SELECT * FROM users WHERE id = 3", "execution_time": 0.5},
    ]

    optimizer = DatabaseIndexOptimizer(None)  # 实际使用时传入数据库连接
    recommendations = optimizer.recommend_indexes("users", query_log)

    print(f"推荐的索引: {len(recommendations)}")
    for rec in recommendations[:3]:
        print(f"  - {rec['field']}: {rec['sql']}")
        print(f"    使用次数: {rec['usage_count']}, 潜在改进: {rec['potential_improvement']}")

    # 示例4: I/O性能监控
    print("\n4. I/O性能监控示例")

    monitor = IOPerformanceMonitor(interval=0.5)

    # 模拟一些I/O操作
    def simulate_io():
        for i in range(10):
            with open(f"/tmp/test_io_{i}.txt", 'w') as f:
                f.write("X" * 1024)  # 写入1KB

    simulate_io()

    # 短期监控
    print("开始短期I/O监控（5秒）...")
    monitor.start_monitoring(duration=5)

    # 打印峰值吞吐量
    peak = monitor.get_peak_throughput()
    if peak:
        print(f"\n峰值吞吐量:")
        print(f"  读取: {peak['peak_read_mb_s']:.2f} MB/s")
        print(f"  写入: {peak['peak_write_mb_s']:.2f} MB/s")
        print(f"  总计: {peak['peak_total_mb_s']:.2f} MB/s")
        print(f"  IOPS: {peak['peak_iops']:.1f}")

    # 清理测试文件
    for i in range(10):
        test_file = f"/tmp/test_io_{i}.txt"
        if os.path.exists(test_file):
            os.remove(test_file)

    print("\n" + "=" * 60)
    print("Phase 4.3 - Phase 3: I/O优化实施完成")
    print("=" * 60)


# ============================================================================
# 6. 集成接口
# ============================================================================

class IOOptimization:
    """
    I/O优化集成类
    整合所有I/O优化功能
    """

    def __init__(
        self,
        cache_backend: str = "memory",
        redis_host: str = "localhost",
        redis_port: int = 6379,
        max_concurrent_io: int = 10,
        default_ttl: int = 3600
    ):
        self.file_cache = FileCache(
            cache_backend=cache_backend,
            redis_host=redis_host,
            redis_port=redis_port,
            default_ttl=default_ttl
        )
        self.io_handler = AsyncIOHandler(max_concurrent=max_concurrent_io)
        self.io_monitor = IOPerformanceMonitor()

    def create_index_optimizer(self, db_connection) -> DatabaseIndexOptimizer:
        """创建索引优化器"""
        return DatabaseIndexOptimizer(db_connection)

    async def cached_file_operation(
        self,
        file_path: str,
        operation: Callable,
        ttl: Optional[int] = None
    ) -> Any:
        """
        带缓存的文件操作

        Args:
            file_path: 文件路径
            operation: 操作函数
            ttl: 缓存TTL

        Returns:
            操作结果
        """
        cache_key = self.file_cache.get_cache_key(file_path)
        return await self.file_cache.get_or_compute(cache_key, operation, ttl)

    def get_io_stats(self) -> dict:
        """获取I/O统计"""
        return self.io_monitor.get_current_stats()


# ============================================================================
# 导出接口
# ============================================================================

__all__ = [
    'FileCache',
    'AsyncIOHandler',
    'DatabaseIndexOptimizer',
    'IOPerformanceMonitor',
    'IOOptimization'
]
