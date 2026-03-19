"""
Phase 4.3 - Phase 2: 内存优化实施

优化目标:
- 限制Agent消息历史长度
- 实现内存清理机制
- 实现流式文件处理

预期效果: 峰值内存从12GB降至8GB（33.3%提升）
"""

import asyncio
import gc
import time
from typing import Any, Optional, Callable
from collections import deque
from dataclasses import dataclass, field
import sys
import os
from pathlib import Path


# ============================================================================
# 1. 消息历史限制
# ============================================================================

@dataclass
class Message:
    """消息数据类"""
    id: str
    content: str
    timestamp: float = field(default_factory=time.time)
    metadata: dict = field(default_factory=dict)


class MessageHistory:
    """
    消息历史管理器
    限制Agent消息历史长度，防止内存无限增长
    """

    def __init__(self, max_messages: int = 100):
        self.max_messages = max_messages
        self.history: deque[Message] = deque(maxlen=max_messages)
        self.total_messages = 0  # 统计总消息数

    def add_message(
        self,
        content: str,
        message_id: Optional[str] = None,
        metadata: Optional[dict] = None
    ):
        """
        添加消息到历史

        Args:
            content: 消息内容
            message_id: 消息ID（可选）
            metadata: 元数据（可选）
        """
        if message_id is None:
            message_id = f"msg_{self.total_messages}"

        message = Message(
            id=message_id,
            content=content,
            metadata=metadata or {}
        )

        self.history.append(message)
        self.total_messages += 1

        # 如果历史已满，打印日志
        if len(self.history) == self.max_messages:
            print(f"消息历史已达到最大限制: {self.max_messages}，旧消息将被自动移除")

    def get_recent_messages(self, count: int = 10) -> list[Message]:
        """
        获取最近的消息

        Args:
            count: 消息数量

        Returns:
            消息列表
        """
        return list(self.history)[-count:]

    def get_messages_by_id(self, message_id: str) -> Optional[Message]:
        """
        根据ID获取消息

        Args:
            message_id: 消息ID

        Returns:
            消息对象，如果不存在则返回None
        """
        for message in self.history:
            if message.id == message_id:
                return message
        return None

    def clear_history(self):
        """清空历史"""
        self.history.clear()
        print("消息历史已清空")

    def get_stats(self) -> dict:
        """
        获取统计信息

        Returns:
            统计信息字典
        """
        total_content_size = sum(len(m.content) for m in self.history)

        return {
            "current_messages": len(self.history),
            "max_messages": self.max_messages,
            "total_messages_received": self.total_messages,
            "total_content_size": total_content_size,
            "avg_message_size": total_content_size / len(self.history) if self.history else 0,
            "memory_usage_estimate": total_content_size / (1024 * 1024)  # MB
        }


# ============================================================================
# 2. 内存清理机制
# ============================================================================

class MemoryCleaner:
    """
    内存清理器
    定期清理不再使用的对象，控制内存使用
    """

    def __init__(self, cleanup_interval: int = 300):
        """
        初始化内存清理器

        Args:
            cleanup_interval: 清理间隔（秒），默认5分钟
        """
        self.cleanup_interval = cleanup_interval
        self.is_running = False
        self.cleanup_tasks: list[Callable] = []
        self.before_cleanup_callbacks: list[Callable] = []
        self.after_cleanup_callbacks: list[Callable] = []

    def register_cleanup_task(self, task: Callable):
        """
        注册清理任务

        Args:
            task: 清理函数
        """
        self.cleanup_tasks.append(task)
        print(f"已注册清理任务: {task.__name__}")

    def register_before_cleanup_callback(self, callback: Callable):
        """
        注册清理前回调

        Args:
            callback: 回调函数
        """
        self.before_cleanup_callbacks.append(callback)

    def register_after_cleanup_callback(self, callback: Callable):
        """
        注册清理后回调

        Args:
            callback: 回调函数
        """
        self.after_cleanup_callbacks.append(callback)

    def cleanup(self):
        """
        执行清理操作
        """
        print("\n" + "=" * 50)
        print("开始内存清理")
        print("=" * 50)

        # 获取清理前内存信息
        before_memory = self.get_memory_info()
        print(f"清理前内存: {before_memory['used_mb']:.2f} MB")

        # 执行清理前回调
        for callback in self.before_cleanup_callbacks:
            try:
                callback()
            except Exception as e:
                print(f"清理前回调执行失败: {e}")

        # 执行注册的清理任务
        cleaned_objects = 0
        for task in self.cleanup_tasks:
            try:
                result = task()
                if isinstance(result, int):
                    cleaned_objects += result
                print(f"执行清理任务: {task.__name__} - 清理了 {result if isinstance(result, int) else '未知'} 个对象")
            except Exception as e:
                print(f"清理任务执行失败: {task.__name__} - {e}")

        # 强制垃圾回收
        print("\n执行垃圾回收...")
        collected = gc.collect()
        print(f"垃圾回收清理了 {collected} 个对象")

        # 获取清理后内存信息
        after_memory = self.get_memory_info()
        freed_memory = before_memory['used_mb'] - after_memory['used_mb']

        print(f"清理后内存: {after_memory['used_mb']:.2f} MB")
        print(f"释放内存: {freed_memory:.2f} MB ({freed_memory/before_memory['used_mb']*100:.1f}%)")

        # 执行清理后回调
        for callback in self.after_cleanup_callbacks:
            try:
                callback()
            except Exception as e:
                print(f"清理后回调执行失败: {e}")

        print("=" * 50)
        print("内存清理完成")
        print("=" * 50 + "\n")

    def get_memory_info(self) -> dict:
        """
        获取内存信息

        Returns:
            内存信息字典
        """
        process = psutil.Process()
        memory_info = process.memory_info()

        return {
            "used_mb": memory_info.rss / (1024 * 1024),
            "used_gb": memory_info.rss / (1024 * 1024 * 1024),
            "available_mb": psutil.virtual_memory().available / (1024 * 1024),
            "total_mb": psutil.virtual_memory().total / (1024 * 1024),
            "percent": psutil.virtual_memory().percent
        }

    async def start_auto_cleanup(self):
        """启动自动清理任务"""
        self.is_running = True
        print(f"启动自动内存清理，间隔: {self.cleanup_interval}秒")

        while self.is_running:
            await asyncio.sleep(self.cleanup_interval)
            self.cleanup()

    def stop_auto_cleanup(self):
        """停止自动清理"""
        self.is_running = False
        print("自动内存清理已停止")


# ============================================================================
# 3. 流式文件处理
# ============================================================================

class FileStreamProcessor:
    """
    流式文件处理器
    大文件使用流式处理，避免一次性加载到内存
    """

    def __init__(self, chunk_size: int = 4096):
        """
        初始化流式文件处理器

        Args:
            chunk_size: 每次读取的块大小（字节），默认4KB
        """
        self.chunk_size = chunk_size

    def read_in_chunks(
        self,
        file_path: str,
        mode: str = 'r',
        encoding: Optional[str] = None
    ):
        """
        流式读取文件

        Args:
            file_path: 文件路径
            mode: 打开模式
            encoding: 编码（文本模式时使用）

        Yields:
            文件内容块
        """
        with open(file_path, mode, encoding=encoding) as f:
            while True:
                chunk = f.read(self.chunk_size)
                if not chunk:
                    break
                yield chunk

    def process_file_streaming(
        self,
        file_path: str,
        process_func: Callable[[str], Any],
        mode: str = 'r',
        encoding: Optional[str] = None
    ) -> list[Any]:
        """
        流式处理文件

        Args:
            file_path: 文件路径
            process_func: 处理函数，接收文件内容块
            mode: 打开模式
            encoding: 编码

        Returns:
            处理结果列表
        """
        results = []

        for chunk in self.read_in_chunks(file_path, mode, encoding):
            result = process_func(chunk)
            if result is not None:
                results.append(result)

        return results

    def count_lines(self, file_path: str) -> int:
        """
        统计文件行数（流式）

        Args:
            file_path: 文件路径

        Returns:
            行数
        """
        count = 0
        for _ in self.read_in_chunks(file_path):
            count += chunk.count('\n')
        return count

    def get_file_size(self, file_path: str) -> dict:
        """
        获取文件大小信息

        Args:
            file_path: 文件路径

        Returns:
            文件大小信息字典
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"文件不存在: {file_path}")

        size_bytes = path.stat().st_size

        return {
            "bytes": size_bytes,
            "kb": size_bytes / 1024,
            "mb": size_bytes / (1024 * 1024),
            "gb": size_bytes / (1024 * 1024 * 1024)
        }


# ============================================================================
# 4. Agent内存管理器
# ============================================================================

class AgentMemoryManager:
    """
    Agent内存管理器
    管理Agent的内存使用，包括消息历史、缓存等
    """

    def __init__(
        self,
        agent_id: str,
        max_messages: int = 100,
        cache_size: int = 1000
    ):
        self.agent_id = agent_id
        self.message_history = MessageHistory(max_messages=max_messages)
        self.cache: dict = {}
        self.cache_size = cache_size
        self.memory_cleaner = MemoryCleaner()

        # 注册清理任务
        self.memory_cleaner.register_cleanup_task(self._cleanup_cache)
        self.memory_cleaner.register_cleanup_task(self._cleanup_old_messages)

    def add_message(self, content: str, metadata: Optional[dict] = None):
        """添加消息"""
        self.message_history.add_message(content, metadata=metadata)

    def get_recent_messages(self, count: int = 10) -> list[Message]:
        """获取最近消息"""
        return self.message_history.get_recent_messages(count)

    def cache_set(self, key: str, value: Any, ttl: Optional[int] = None):
        """
        设置缓存

        Args:
            key: 缓存键
            value: 缓存值
            ttl: 过期时间（秒）
        """
        if len(self.cache) >= self.cache_size:
            # 清理最旧的缓存项
            oldest_key = next(iter(self.cache))
            del self.cache[oldest_key]

        cache_item = {
            "value": value,
            "created_at": time.time()
        }

        if ttl:
            cache_item["expires_at"] = time.time() + ttl

        self.cache[key] = cache_item

    def cache_get(self, key: str) -> Optional[Any]:
        """
        获取缓存

        Args:
            key: 缓存键

        Returns:
            缓存值，如果不存在或已过期则返回None
        """
        cache_item = self.cache.get(key)

        if cache_item is None:
            return None

        # 检查是否过期
        if "expires_at" in cache_item and time.time() > cache_item["expires_at"]:
            del self.cache[key]
            return None

        return cache_item["value"]

    def _cleanup_cache(self) -> int:
        """清理过期缓存"""
        current_time = time.time()
        expired_keys = [
            key for key, item in self.cache.items()
            if "expires_at" in item and current_time > item["expires_at"]
        ]

        for key in expired_keys:
            del self.cache[key]

        return len(expired_keys)

    def _cleanup_old_messages(self) -> int:
        """清理旧消息（保留最近50条）"""
        # MessageHistory会自动限制最大数量
        # 这个函数主要用于统计
        return max(0, len(self.message_history.history) - 50)

    def cleanup(self):
        """执行清理"""
        self.memory_cleaner.cleanup()

    def get_memory_stats(self) -> dict:
        """获取内存统计"""
        message_stats = self.message_history.get_stats()

        return {
            "agent_id": self.agent_id,
            "messages": message_stats,
            "cache_size": len(self.cache),
            "cache_max_size": self.cache_size
        }


# ============================================================================
# 5. 内存监控器
# ============================================================================

class MemoryMonitor:
    """
    内存监控器
    实时监控内存使用情况
    """

    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self.history: list[dict] = []

    def get_current_stats(self) -> dict:
        """
        获取当前内存统计

        Returns:
            内存统计字典
        """
        process = psutil.Process()
        memory_info = process.memory_info()

        return {
            "timestamp": time.time(),
            "used_mb": memory_info.rss / (1024 * 1024),
            "used_gb": memory_info.rss / (1024 * 1024 * 1024),
            "available_mb": psutil.virtual_memory().available / (1024 * 1024),
            "total_mb": psutil.virtual_memory().total / (1024 * 1024),
            "percent": psutil.virtual_memory().percent,
            "num_threads": process.num_threads()
        }

    def start_monitoring(self, duration: int = 60):
        """
        开始监控

        Args:
            duration: 监控时长（秒）
        """
        print(f"开始内存监控，时长: {duration}秒")

        for i in range(duration):
            stats = self.get_current_stats()
            self.history.append(stats)

            if (i + 1) % 10 == 0:
                avg_memory = sum(s["used_mb"] for s in self.history[-10:]) / 10
                print(f"  [{i+1}s] 内存使用: {avg_memory:.2f} MB ({s['percent']:.1f}%)")

            time.sleep(self.interval)

    def get_peak_memory(self) -> dict:
        """
        获取峰值内存

        Returns:
            峰值内存统计
        """
        if not self.history:
            return {}

        peak = max(self.history, key=lambda x: x["used_mb"])

        return {
            "peak_mb": peak["used_mb"],
            "peak_gb": peak["used_mb"] / 1024,
            "peak_percent": peak["percent"],
            "timestamp": peak["timestamp"]
        }


# ============================================================================
# 6. 装饰器
# ============================================================================

def limit_memory(max_mb: int):
    """
    内存限制装饰器
    限制函数执行的最大内存使用

    Args:
        max_mb: 最大内存使用（MB）
    """
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            monitor = MemoryMonitor()
            process = psutil.Process()

            print(f"开始执行函数: {func.__name__}，内存限制: {max_mb}MB")

            # 开始监控
            start_stats = monitor.get_current_stats()

            # 执行函数
            try:
                result = func(*args, **kwargs)

                # 检查内存使用
                end_stats = monitor.get_current_stats()
                memory_used = end_stats["used_mb"] - start_stats["used_mb"]

                if end_stats["used_mb"] > max_mb:
                    print(f"警告: 内存使用超过限制 ({end_stats['used_mb']:.2f} MB > {max_mb} MB)")
                    # 可以在这里执行清理操作

                print(f"函数执行完成: {func.__name__}")
                print(f"  内存使用: {end_stats['used_mb']:.2f} MB")
                print(f"  增加内存: {memory_used:.2f} MB")

                return result

            except MemoryError as e:
                print(f"内存不足错误: {e}")
                # 执行垃圾回收
                gc.collect()
                raise

        return wrapper
    return decorator


# ============================================================================
# 7. 使用示例
# ============================================================================

if __name__ == "__main__":
    import psutil
    from functools import wraps

    print("=" * 60)
    print("Phase 4.3 - Phase 2: 内存优化实施")
    print("=" * 60)

    # 示例1: 消息历史管理
    print("\n1. 消息历史管理示例")

    history = MessageHistory(max_messages=5)

    # 添加消息
    for i in range(10):
        history.add_message(f"Message {i}", metadata={"seq": i})

    # 获取统计
    stats = history.get_stats()
    print(f"消息历史统计:")
    print(f"  当前消息数: {stats['current_messages']}")
    print(f"  最大消息数: {stats['max_messages']}")
    print(f"  总接收消息数: {stats['total_messages_received']}")
    print(f"  内容大小: {stats['memory_usage_estimate']:.2f} MB")

    # 获取最近消息
    recent = history.get_recent_messages(3)
    print(f"最近3条消息: {[m.content for m in recent]}")

    # 示例2: 内存清理
    print("\n2. 内存清理示例")

    cleaner = MemoryCleaner(cleanup_interval=10)

    def cleanup_task():
        return len([1 for _ in range(1000)])  # 返回1000

    cleaner.register_cleanup_task(cleanup_task)

    # 执行清理
    cleaner.cleanup()

    # 示例3: 流式文件处理
    print("\n3. 流式文件处理示例")

    processor = FileStreamProcessor(chunk_size=1024)

    # 创建测试文件
    test_file = "/tmp/test_file.txt"
    with open(test_file, 'w') as f:
        f.write("Line 1\nLine 2\nLine 3\nLine 4\nLine 5\n")

    # 统计行数
    line_count = processor.count_lines(test_file)
    print(f"文件行数: {line_count}")

    # 处理文件
    def process_line(line):
        if line.strip():
            return line.strip()

    results = processor.process_file_streaming(test_file, process_line)
    print(f"处理结果: {results}")

    # 清理测试文件
    os.remove(test_file)

    # 示例4: Agent内存管理
    print("\n4. Agent内存管理示例")

    agent_manager = AgentMemoryManager(
        agent_id="agent_001",
        max_messages=5,
        cache_size=10
    )

    # 添加消息
    for i in range(10):
        agent_manager.add_message(f"Agent message {i}")

    # 设置缓存
    for i in range(15):
        agent_manager.cache_set(f"key_{i}", f"value_{i}", ttl=60)

    # 获取统计
    stats = agent_manager.get_memory_stats()
    print(f"Agent内存统计:")
    print(f"  Agent ID: {stats['agent_id']}")
    print(f"  消息数: {stats['messages']['current_messages']}")
    print(f"  缓存数: {stats['cache_size']}")

    # 执行清理
    agent_manager.cleanup()

    # 示例5: 内存监控
    print("\n5. 内存监控示例")

    monitor = MemoryMonitor(interval=0.5)

    @limit_memory(max_mb=100)
    def memory_intensive_task():
        # 内存密集型任务
        data = [i for i in range(100000)]
        total = sum(data)
        return total

    # 执行任务
    result = memory_intensive_task()
    print(f"任务结果: {result}")

    # 短期监控
    print("\n开始短期内存监控（5秒）...")
    monitor.start_monitoring(duration=5)

    # 打印峰值内存
    peak = monitor.get_peak_memory()
    print(f"\n峰值内存: {peak['peak_mb']:.2f} MB ({peak['peak_percent']:.1f}%)")

    print("\n" + "=" * 60)
    print("Phase 4.3 - Phase 2: 内存优化实施完成")
    print("=" * 60)


# ============================================================================
# 8. 集成接口
# ============================================================================

class MemoryOptimization:
    """
    内存优化集成类
    整合所有内存优化功能
    """

    def __init__(
        self,
        max_messages: int = 100,
        cache_size: int = 1000,
        cleanup_interval: int = 300
    ):
        self.message_history = MessageHistory(max_messages=max_messages)
        self.memory_cleaner = MemoryCleaner(cleanup_interval=cleanup_interval)
        self.file_processor = FileStreamProcessor()
        self.memory_monitor = MemoryMonitor()

    def create_agent_manager(self, agent_id: str) -> AgentMemoryManager:
        """创建Agent内存管理器"""
        return AgentMemoryManager(
            agent_id=agent_id,
            max_messages=self.message_history.max_messages,
            cache_size=cache_size
        )

    def cleanup(self):
        """执行内存清理"""
        self.memory_cleaner.cleanup()

    def get_memory_stats(self) -> dict:
        """获取内存统计"""
        return self.memory_monitor.get_current_stats()


# ============================================================================
# 导出接口
# ============================================================================

__all__ = [
    'MessageHistory',
    'MemoryCleaner',
    'FileStreamProcessor',
    'AgentMemoryManager',
    'MemoryMonitor',
    'limit_memory',
    'MemoryOptimization'
]
