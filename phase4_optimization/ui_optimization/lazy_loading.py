"""
UI渲染优化 - 组件懒加载
Phase 4.1 - 性能优化实施
"""

from typing import Dict, List, Any, Optional, Callable
import asyncio
import time
from functools import wraps


class LazyLoader:
    """懒加载器"""

    def __init__(self, load_func: Callable):
        """
        初始化懒加载器

        Args:
            load_func: 加载函数
        """
        self.load_func = load_func
        self.loaded = False
        self.data: Any = None
        self.loading = False
        self.load_time: float = 0.0

    async def load(self) -> Any:
        """
        加载数据

        Returns:
            加载的数据
        """
        if self.loaded:
            return self.data

        if self.loading:
            # 等待加载完成
            while self.loading:
                await asyncio.sleep(0.01)
            return self.data

        self.loading = True
        start_time = time.time()

        try:
            if asyncio.iscoroutinefunction(self.load_func):
                self.data = await self.load_func()
            else:
                loop = asyncio.get_event_loop()
                from concurrent.futures import ThreadPoolExecutor
                with ThreadPoolExecutor() as executor:
                    self.data = await loop.run_in_executor(executor, self.load_func)

            self.loaded = True
            self.load_time = time.time() - start_time
        finally:
            self.loading = False

        return self.data

    def is_loaded(self) -> bool:
        """
        是否已加载

        Returns:
            是否已加载
        """
        return self.loaded

    def get_load_time(self) -> float:
        """
        获取加载时间

        Returns:
            加载时间
        """
        return self.load_time


class ComponentLazyLoader:
    """组件懒加载管理器"""

    def __init__(self):
        """初始化组件懒加载管理器"""
        self.components: Dict[str, LazyLoader] = {}

    def register_component(self, component_id: str, load_func: Callable) -> None:
        """
        注册组件

        Args:
            component_id: 组件ID
            load_func: 加载函数
        """
        self.components[component_id] = LazyLoader(load_func)

    async def load_component(self, component_id: str) -> Any:
        """
        加载组件

        Args:
            component_id: 组件ID

        Returns:
            组件数据
        """
        if component_id not in self.components:
            raise ValueError(f"Component {component_id} not registered")

        return await self.components[component_id].load()

    def is_component_loaded(self, component_id: str) -> bool:
        """
        组件是否已加载

        Args:
            component_id: 组件ID

        Returns:
            是否已加载
        """
        if component_id not in self.components:
            return False

        return self.components[component_id].is_loaded()

    def get_component_load_time(self, component_id: str) -> float:
        """
        获取组件加载时间

        Args:
            component_id: 组件ID

        Returns:
            加载时间
        """
        if component_id not in self.components:
            return 0.0

        return self.components[component_id].get_load_time()

    async def load_multiple_components(self, component_ids: List[str]) -> Dict[str, Any]:
        """
        并发加载多个组件

        Args:
            component_ids: 组件ID列表

        Returns:
            组件数据字典
        """
        tasks = [self.load_component(cid) for cid in component_ids]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        return {
            cid: result
            for cid, result in zip(component_ids, results)
        }

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'total_components': len(self.components),
            'loaded_components': sum(1 for c in self.components.values() if c.is_loaded()),
            'loading_components': sum(1 for c in self.components.values() if c.loading),
            'total_load_time': sum(c.get_load_time() for c in self.components.values())
        }


# 创建全局组件懒加载管理器
component_loader = ComponentLazyLoader()


async def lazy_load_component(component_id: str) -> Any:
    """
    懒加载组件

    Args:
        component_id: 组件ID

    Returns:
        组件数据
    """
    return await component_loader.load_component(component_id)


class ViewportObserver:
    """视口观察者"""

    def __init__(self, threshold: float = 0.1):
        """
        初始化视口观察者

        Args:
            threshold: 视口阈值（0-1）
        """
        self.threshold = threshold
        self.observed_elements: Dict[str, Dict[str, Any]] = {}

    def observe(self, element_id: str, element_data: Dict[str, Any]) -> None:
        """
        观察元素

        Args:
            element_id: 元素ID
            element_data: 元素数据
        """
        self.observed_elements[element_id] = {
            'data': element_data,
            'in_viewport': False,
            'loaded': False
        }

    def update_viewport(self, viewport_rect: Dict[str, float]) -> List[str]:
        """
        更新视口并返回进入视口的元素

        Args:
            viewport_rect: 视口矩形 {'top': 0, 'left': 0, 'bottom': 100, 'right': 100}

        Returns:
            进入视口的元素ID列表
        """
        new_in_viewport = []

        for element_id, element in self.observed_elements.items():
            element_rect = element['data'].get('rect', {})

            # 简单判断是否在视口内
            if self._is_in_viewport(element_rect, viewport_rect, self.threshold):
                if not element['in_viewport']:
                    element['in_viewport'] = True
                    new_in_viewport.append(element_id)
            else:
                element['in_viewport'] = False

        return new_in_viewport

    def mark_loaded(self, element_id: str) -> None:
        """
        标记元素已加载

        Args:
            element_id: 元素ID
        """
        if element_id in self.observed_elements:
            self.observed_elements[element_id]['loaded'] = True

    def is_loaded(self, element_id: str) -> bool:
        """
        元素是否已加载

        Args:
            element_id: 元素ID

        Returns:
            是否已加载
        """
        if element_id not in self.observed_elements:
            return False

        return self.observed_elements[element_id]['loaded']

    def _is_in_viewport(
        self,
        element_rect: Dict[str, float],
        viewport_rect: Dict[str, float],
        threshold: float
    ) -> bool:
        """
        判断元素是否在视口内

        Args:
            element_rect: 元素矩形
            viewport_rect: 视口矩形
            threshold: 阈值

        Returns:
            是否在视口内
        """
        # 计算重叠面积
        overlap_left = max(element_rect.get('left', 0), viewport_rect['left'])
        overlap_right = min(element_rect.get('right', 0), viewport_rect['right'])
        overlap_top = max(element_rect.get('top', 0), viewport_rect['top'])
        overlap_bottom = min(element_rect.get('bottom', 0), viewport_rect['bottom'])

        if overlap_right <= overlap_left or overlap_bottom <= overlap_top:
            return False

        # 计算重叠面积和元素面积
        overlap_area = (overlap_right - overlap_left) * (overlap_bottom - overlap_top)
        element_area = (element_rect.get('right', 0) - element_rect.get('left', 0)) * \
                       (element_rect.get('bottom', 0) - element_rect.get('top', 0))

        if element_area == 0:
            return False

        return overlap_area / element_area >= threshold


# 创建全局视口观察者
viewport_observer = ViewportObserver(threshold=0.1)


class ImageLazyLoader:
    """图片懒加载器"""

    def __init__(self):
        """初始化图片懒加载器"""
        self.images: Dict[str, Dict[str, Any]] = {}
        self.loaded_count = 0
        self.total_count = 0

    def register_image(self, image_id: str, image_url: str, placeholder: Optional[str] = None) -> None:
        """
        注册图片

        Args:
            image_id: 图片ID
            image_url: 图片URL
            placeholder: 占位符
        """
        self.images[image_id] = {
            'url': image_url,
            'placeholder': placeholder,
            'loaded': False,
            'loading': False,
            'data': None
        }
        self.total_count += 1

    async def load_image(self, image_id: str) -> Optional[Dict[str, Any]]:
        """
        加载图片

        Args:
            image_id: 图片ID

        Returns:
            图片数据
        """
        if image_id not in self.images:
            return None

        image = self.images[image_id]

        if image['loaded']:
            return image['data']

        if image['loading']:
            # 等待加载完成
            while image['loading']:
                await asyncio.sleep(0.01)
            return image['data']

        image['loading'] = True

        try:
            # 这里应该是加载图片的逻辑
            # 暂时返回占位符
            image['data'] = {
                'url': image['url'],
                'placeholder': image['placeholder']
            }

            image['loaded'] = True
            self.loaded_count += 1
        finally:
            image['loading'] = False

        return image['data']

    async def load_multiple_images(self, image_ids: List[str]) -> Dict[str, Optional[Dict[str, Any]]]:
        """
        并发加载多张图片

        Args:
            image_ids: 图片ID列表

        Returns:
            图片数据字典
        """
        tasks = [self.load_image(img_id) for img_id in image_ids]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        return {
            img_id: result if not isinstance(result, Exception) else None
            for img_id, result in zip(image_ids, results)
        }

    def get_stats(self) -> Dict[str, Any]:
        """
        获取统计信息

        Returns:
            统计信息
        """
        return {
            'total_images': self.total_count,
            'loaded_images': self.loaded_count,
            'loading_images': sum(1 for img in self.images.values() if img['loading']),
            'load_rate': self.loaded_count / self.total_count if self.total_count > 0 else 0
        }


# 创建全局图片懒加载器
image_loader = ImageLazyLoader()


async def lazy_load_image(image_id: str) -> Optional[Dict[str, Any]]:
    """
    懒加载图片

    Args:
        image_id: 图片ID

    Returns:
        图片数据
    """
    return await image_loader.load_image(image_id)


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== UI渲染优化测试 ===")

        # 测试组件懒加载
        async def load_component_func():
            await asyncio.sleep(0.1)
            return "Component data"

        component_loader.register_component('comp1', load_component_func)
        component_loader.register_component('comp2', load_component_func)

        print(f"Stats: {component_loader.get_stats()}")

        # 并发加载
        results = await component_loader.load_multiple_components(['comp1', 'comp2'])
        print(f"Load results: {results}")

        # 测试视口观察者
        observer = ViewportObserver(threshold=0.1)

        observer.observe('elem1', {'rect': {'top': 0, 'left': 0, 'bottom': 50, 'right': 50}})
        observer.observe('elem2', {'rect': {'top': 60, 'left': 0, 'bottom': 110, 'right': 50}})

        viewport = {'top': 0, 'left': 0, 'bottom': 100, 'right': 100}
        new_elements = observer.update_viewport(viewport)
        print(f"New in viewport: {new_elements}")

        # 测试图片懒加载
        image_loader.register_image('img1', 'http://example.com/img1.jpg', 'placeholder1')
        image_loader.register_image('img2', 'http://example.com/img2.jpg', 'placeholder2')

        print(f"Image stats: {image_loader.get_stats()}")

        print("\n✅ UI渲染优化测试完成")

    asyncio.run(test())
