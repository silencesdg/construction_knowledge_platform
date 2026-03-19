"""
UI渲染优化 - 虚拟滚动
Phase 4.1 - 性能优化实施
"""

from typing import List, Dict, Any, Optional, Callable
import asyncio
import time
from dataclasses import dataclass


@dataclass
class VirtualItem:
    """虚拟列表项"""
    index: int
    data: Any
    height: float = 50.0  # 默认高度
    width: float = 100.0  # 默认宽度


class VirtualList:
    """虚拟列表"""

    def __init__(
        self,
        item_height: float = 50.0,
        buffer_size: int = 5,
        total_height: float = 0.0
    ):
        """
        初始化虚拟列表

        Args:
            item_height: 列表项高度
            buffer_size: 缓冲区大小（上下各多少个额外项）
            total_height: 列表总高度
        """
        self.item_height = item_height
        self.buffer_size = buffer_size
        self.total_height = total_height
        self.items: List[VirtualItem] = []
        self.viewport_height: float = 500.0  # 视口高度
        self.scroll_position: float = 0.0  # 滚动位置

    def set_items(self, items: List[Any]) -> None:
        """
        设置列表项

        Args:
            items: 列表项数据
        """
        self.items = [VirtualItem(index=i, data=item) for i, item in enumerate(items)]
        self.total_height = len(self.items) * self.item_height

    def get_visible_range(self) -> tuple[int, int]:
        """
        获取可见范围

        Returns:
            (start_index, end_index)
        """
        # 计算起始索引
        start_index = int(self.scroll_position / self.item_height)
        start_index = max(0, start_index - self.buffer_size)

        # 计算结束索引
        end_index = int((self.scroll_position + self.viewport_height) / self.item_height)
        end_index = min(len(self.items), end_index + self.buffer_size)

        return (start_index, end_index)

    def get_visible_items(self) -> List[VirtualItem]:
        """
        获取可见项

        Returns:
            可见项列表
        """
        start_index, end_index = self.get_visible_range()
        return self.items[start_index:end_index]

    def set_scroll_position(self, position: float) -> None:
        """
        设置滚动位置

        Args:
            position: 滚动位置
        """
        self.scroll_position = max(0, min(position, self.total_height - self.viewport_height))

    def set_viewport_height(self, height: float) -> None:
        """
        设置视口高度

        Args:
            height: 视口高度
        """
        self.viewport_height = height

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        start_index, end_index = self.get_visible_range()
        visible_count = end_index - start_index

        return {
            'total_items': len(self.items),
            'visible_items': visible_count,
            'render_ratio': visible_count / len(self.items) if self.items else 0,
            'total_height': self.total_height,
            'scroll_position': self.scroll_position
        }


class VirtualGrid:
    """虚拟网格"""

    def __init__(
        self,
        item_width: float = 100.0,
        item_height: float = 100.0,
        columns: int = 4,
        buffer_size: int = 2
    ):
        """
        初始化虚拟网格

        Args:
            item_width: 列表项宽度
            item_height: 列表项高度
            columns: 列数
            buffer_size: 缓冲区大小
        """
        self.item_width = item_width
        self.item_height = item_height
        self.columns = columns
        self.buffer_size = buffer_size
        self.items: List[VirtualItem] = []
        self.viewport_width: float = 400.0
        self.viewport_height: float = 500.0
        self.scroll_x: float = 0.0
        self.scroll_y: float = 0.0

    def set_items(self, items: List[Any]) -> None:
        """
        设置列表项

        Args:
            items: 列表项数据
        """
        self.items = [VirtualItem(index=i, data=item, width=self.item_width, height=self.item_height)
                      for i, item in enumerate(items)]

    def get_visible_range(self) -> tuple[int, int]:
        """
        获取可见范围

        Returns:
            (start_index, end_index)
        """
        # 计算起始行
        start_row = int(self.scroll_y / self.item_height)
        start_row = max(0, start_row - self.buffer_size)

        # 计算结束行
        end_row = int((self.scroll_y + self.viewport_height) / self.item_height)
        end_row = min((len(self.items) + self.columns - 1) // self.columns, end_row + self.buffer_size)

        # 计算起始和结束索引
        start_index = start_row * self.columns
        end_index = min(end_row * self.columns, len(self.items))

        return (start_index, end_index)

    def get_visible_items(self) -> List[VirtualItem]:
        """
        获取可见项

        Returns:
            可见项列表
        """
        start_index, end_index = self.get_visible_range()
        return self.items[start_index:end_index]

    def set_scroll_position(self, x: float, y: float) -> None:
        """
        设置滚动位置

        Args:
            x: X轴滚动位置
            y: Y轴滚动位置
        """
        max_y = ((len(self.items) + self.columns - 1) // self.columns) * self.item_height - self.viewport_height
        self.scroll_x = max(0, x)
        self.scroll_y = max(0, min(y, max_y))

    def set_viewport_size(self, width: float, height: float) -> None:
        """
        设置视口大小

        Args:
            width: 视口宽度
            height: 视口高度
        """
        self.viewport_width = width
        self.viewport_height = height

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        start_index, end_index = self.get_visible_range()
        visible_count = end_index - start_index

        return {
            'total_items': len(self.items),
            'visible_items': visible_count,
            'render_ratio': visible_count / len(self.items) if self.items else 0,
            'columns': self.columns,
            'rows': (len(self.items) + self.columns - 1) // self.columns if self.items else 0,
            'scroll_x': self.scroll_x,
            'scroll_y': self.scroll_y
        }


class InfiniteScroll:
    """无限滚动"""

    def __init__(
        self,
        page_size: int = 20,
        load_threshold: float = 0.9,
        total_count: int = 100
    ):
        """
        初始化无限滚动

        Args:
            page_size: 每页大小
            load_threshold: 加载阈值（0-1）
            total_count: 总数量
        """
        self.page_size = page_size
        self.load_threshold = load_threshold
        self.total_count = total_count
        self.current_page = 0
        self.loaded_pages: List[int] = []
        self.items: List[Any] = []
        self.loading = False
        self.load_func: Optional[Callable] = None

    def set_load_func(self, load_func: Callable) -> None:
        """
        设置加载函数

        Args:
            load_func: 加载函数
        """
        self.load_func = load_func

    async def load_page(self, page: int) -> List[Any]:
        """
        加载页面

        Args:
            page: 页码

        Returns:
            页面数据
        """
        if self.load_func is None:
            raise ValueError("Load function not set")

        if page in self.loaded_pages:
            return []

        self.loading = True

        try:
            # 调用加载函数
            if asyncio.iscoroutinefunction(self.load_func):
                page_items = await self.load_func(page, self.page_size)
            else:
                loop = asyncio.get_event_loop()
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor() as executor:
                    page_items = await loop.run_in_executor(executor, self.load_func, page, self.page_size)

            self.loaded_pages.append(page)
            self.items.extend(page_items)

            return page_items
        finally:
            self.loading = False

    def check_load_needed(self, scroll_position: float, viewport_height: float) -> bool:
        """
        检查是否需要加载更多

        Args:
            scroll_position: 滚动位置
            viewport_height: 视口高度

        Returns:
            是否需要加载
        """
        if self.loading:
            return False

        if len(self.loaded_pages) * self.page_size >= self.total_count:
            return False

        # 计算滚动比例
        total_height = (len(self.loaded_pages) + 1) * self.page_size * 50.0  # 假设每项高度50
        scroll_ratio = (scroll_position + viewport_height) / total_height

        return scroll_ratio >= self.load_threshold

    async def auto_load(self, scroll_position: float, viewport_height: float) -> Optional[List[Any]]:
        """
        自动加载（如果需要）

        Args:
            scroll_position: 滚动位置
            viewport_height: 视口高度

        Returns:
            新加载的数据，如果不需要加载则返回None
        """
        if self.check_load_needed(scroll_position, viewport_height):
            next_page = len(self.loaded_pages)
            return await self.load_page(next_page)

        return None

    def get_items(self, count: Optional[int] = None) -> List[Any]:
        """
        获取项目

        Args:
            count: 数量限制

        Returns:
            项目列表
        """
        if count is None:
            return self.items
        return self.items[:count]

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'total_count': self.total_count,
            'loaded_count': len(self.items),
            'loaded_pages': len(self.loaded_pages),
            'current_page': self.current_page,
            'loading': self.loading
        }


# 创建全局无限滚动实例
infinite_scroll = InfiniteScroll()


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 虚拟滚动测试 ===")

        # 测试虚拟列表
        virtual_list = VirtualList(item_height=50.0, buffer_size=5)
        virtual_list.set_items([f"Item {i}" for i in range(100)])

        virtual_list.set_scroll_position(500.0)
        virtual_list.set_viewport_height(500.0)

        visible_items = virtual_list.get_visible_items()
        stats = virtual_list.get_stats()

        print(f"Visible items: {len(visible_items)}")
        print(f"Stats: {stats}")

        # 测试虚拟网格
        virtual_grid = VirtualGrid(item_width=100.0, item_height=100.0, columns=4)
        virtual_grid.set_items([f"Item {i}" for i in range(100)])

        virtual_grid.set_scroll_position(300.0, 400.0)
        virtual_grid.set_viewport_size(400.0, 500.0)

        visible_grid_items = virtual_grid.get_visible_items()
        grid_stats = virtual_grid.get_stats()

        print(f"Grid visible items: {len(visible_grid_items)}")
        print(f"Grid stats: {grid_stats}")

        # 测试无限滚动
        scroll = InfiniteScroll(page_size=20, load_threshold=0.9, total_count=100)

        async def load_page_func(page, size):
            await asyncio.sleep(0.1)
            return [f"Item {page * size + i}" for i in range(size)]

        scroll.set_load_func(load_page_func)

        # 加载第一页
        await scroll.load_page(0)

        # 检查是否需要加载
        need_load = scroll.check_load_needed(400.0, 500.0)
        print(f"Need load: {need_load}")

        # 自动加载
        new_items = await scroll.auto_load(400.0, 500.0)
        print(f"New items loaded: {len(new_items) if new_items else 0}")

        print(f"Scroll stats: {scroll.get_stats()}")

        print("\n✅ 虚拟滚动测试完成")

    asyncio.run(test())
