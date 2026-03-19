"""
UI渲染优化 - 渲染性能监控
Phase 4.1 - 性能优化实施
"""

from typing import Dict, List, Any, Optional
import time
from collections import defaultdict


class RenderPerformanceMonitor:
    """渲染性能监控器"""

    def __init__(self):
        """初始化渲染性能监控器"""
        self.render_stats: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self.component_stats: Dict[str, List[float]] = defaultdict(list)
        self.frame_times: List[float] = []

    def start_render(self, render_id: str, component_name: str) -> None:
        """
        开始渲染

        Args:
            render_id: 渲染ID
            component_name: 组件名称
        """
        self.render_stats[render_id] = [{
            'component_name': component_name,
            'start_time': time.time(),
            'end_time': None,
            'duration': None
        }]

    def end_render(self, render_id: str) -> float:
        """
        结束渲染

        Args:
            render_id: 渲染ID

        Returns:
            渲染时长
        """
        if render_id not in self.render_stats:
            return 0.0

        render = self.render_stats[render_id][-1]
        render['end_time'] = time.time()
        render['duration'] = render['end_time'] - render['start_time']

        # 记录组件渲染时间
        component_name = render['component_name']
        self.component_stats[component_name].append(render['duration'])

        # 只保留最近1000条记录
        if len(self.component_stats[component_name]) > 1000:
            self.component_stats[component_name] = self.component_stats[component_name][-1000:]

        return render['duration']

    def record_frame_time(self, frame_time: float) -> None:
        """
        记录帧时间

        Args:
            frame_time: 帧时间
        """
        self.frame_times.append(frame_time)

        # 只保留最近1000条记录
        if len(self.frame_times) > 1000:
            self.frame_times = self.frame_times[-1000:]

    def get_component_stats(self, component_name: str) -> Dict[str, Any]:
        """
        获取组件统计信息

        Args:
            component_name: 组件名称

        Returns:
            统计信息
        """
        if component_name not in self.component_stats or not self.component_stats[component_name]:
            return {}

        durations = self.component_stats[component_name]
        return {
            'component_name': component_name,
            'count': len(durations),
            'min': min(durations),
            'max': max(durations),
            'avg': sum(durations) / len(durations),
            'p50': sorted(durations)[len(durations) // 2],
            'p95': sorted(durations)[int(len(durations) * 0.95)],
            'p99': sorted(durations)[int(len(durations) * 0.99)]
        }

    def get_fps_stats(self) -> Dict[str, Any]:
        """
        获取FPS统计信息

        Returns:
            FPS统计信息
        """
        if not self.frame_times:
            return {}

        # 计算FPS
        fps_values = [1.0 / ft if ft > 0 else 0 for ft in self.frame_times]

        return {
            'frame_count': len(self.frame_times),
            'min_fps': min(fps_values),
            'max_fps': max(fps_values),
            'avg_fps': sum(fps_values) / len(fps_values),
            'p50_fps': sorted(fps_values)[len(fps_values) // 2],
            'p95_fps': sorted(fps_values)[int(len(fps_values) * 0.95)],
            'p99_fps': sorted(fps_values)[int(len(fps_values) * 0.99)]
        }

    def get_all_stats(self) -> Dict[str, Any]:
        """
        获取所有统计信息

        Returns:
            所有统计信息
        """
        return {
            'component_stats': {
                name: self.get_component_stats(name)
                for name in self.component_stats.keys()
            },
            'fps_stats': self.get_fps_stats()
        }


# 创建全局渲染性能监控器
render_perf_monitor = RenderPerformanceMonitor()


class RenderOptimizer:
    """渲染优化器"""

    def __init__(self):
        """初始化渲染优化器"""
        self.optimization_rules: List[Dict[str, Any]] = []
        self.optimization_history: List[Dict[str, Any]] = []

    def add_optimization_rule(
        self,
        name: str,
        condition: Callable[[Dict[str, Any]], bool],
        action: Callable[[Dict[str, Any]], None]
    ) -> None:
        """
        添加优化规则

        Args:
            name: 规则名称
            condition: 条件函数
            action: 动作函数
        """
        self.optimization_rules.append({
            'name': name,
            'condition': condition,
            'action': action
        })

    def apply_optimizations(self, context: Dict[str, Any]) -> List[str]:
        """
        应用优化

        Args:
            context: 上下文

        Returns:
            应用的优化列表
        """
        applied_optimizations = []

        for rule in self.optimization_rules:
            try:
                if rule['condition'](context):
                    rule['action'](context)
                    applied_optimizations.append(rule['name'])

                    # 记录优化历史
                    self.optimization_history.append({
                        'name': rule['name'],
                        'timestamp': time.time(),
                        'context': context
                    })
            except Exception as e:
                print(f"Error applying optimization {rule['name']}: {e}")

        # 只保留最近1000条记录
        if len(self.optimization_history) > 1000:
            self.optimization_history = self.optimization_history[-1000:]

        return applied_optimizations

    def get_optimization_stats(self) -> Dict[str, Any]:
        """
        获取优化统计信息

        Returns:
            优化统计信息
        """
        # 统计每个优化的应用次数
        optimization_counts = {}
        for record in self.optimization_history:
            name = record['name']
            if name not in optimization_counts:
                optimization_counts[name] = 0
            optimization_counts[name] += 1

        return {
            'total_optimizations': len(self.optimization_history),
            'rule_count': len(self.optimization_rules),
            'optimization_counts': optimization_counts
        }


# 创建全局渲染优化器
render_optimizer = RenderOptimizer()


def init_default_optimization_rules() -> None:
    """初始化默认优化规则"""

    # 规则1: 当组件数量过多时，启用虚拟滚动
    def condition1(context):
        return context.get('item_count', 0) > 100

    def action1(context):
        from phase4_optimization.ui_optimization.virtual_scrolling import VirtualList
        virtual_list = VirtualList(item_height=50.0, buffer_size=5)
        virtual_list.set_items(context.get('items', []))
        context['virtual_list'] = virtual_list

    render_optimizer.add_optimization_rule('enable_virtual_scroll', condition1, action1)

    # 规则2: 当图片数量过多时，启用图片懒加载
    def condition2(context):
        return context.get('image_count', 0) > 10

    def action2(context):
        from phase4_optimization.ui_optimization.lazy_loading import ImageLazyLoader
        image_loader = ImageLazyLoader()
        for img in context.get('images', []):
            image_loader.register_image(img['id'], img['url'])
        context['image_loader'] = image_loader

    render_optimizer.add_optimization_rule('enable_image_lazy_load', condition2, action2)

    # 规则3: 当组件数量较多时，启用组件懒加载
    def condition3(context):
        return context.get('component_count', 0) > 20

    def action3(context):
        from phase4_optimization.ui_optimization.lazy_loading import ComponentLazyLoader
        component_loader = ComponentLazyLoader()
        for comp in context.get('components', []):
            component_loader.register_component(comp['id'], comp['load_func'])
        context['component_loader'] = component_loader

    render_optimizer.add_optimization_rule('enable_component_lazy_load', condition3, action3)


# 初始化默认优化规则
init_default_optimization_rules()


async def optimize_render(context: Dict[str, Any]) -> Dict[str, Any]:
    """
    优化渲染

    Args:
        context: 渲染上下文

    Returns:
        优化结果
    """
    # 记录渲染开始
    render_id = f"render_{int(time.time() * 1000)}"
    component_name = context.get('component_name', 'unknown')
    render_perf_monitor.start_render(render_id, component_name)

    # 应用优化
    applied_optimizations = render_optimizer.apply_optimizations(context)

    # 记录渲染结束
    duration = render_perf_monitor.end_render(render_id)

    return {
        'render_id': render_id,
        'component_name': component_name,
        'duration': duration,
        'applied_optimizations': applied_optimizations,
        'context': context
    }


class UIRenderMetrics:
    """UI渲染指标"""

    @staticmethod
    def calculate_render_efficiency(render_time: float, item_count: int) -> float:
        """
        计算渲染效率

        Args:
            render_time: 渲染时间
            item_count: 项目数量

        Returns:
            渲染效率（项目/秒）
        """
        if render_time <= 0:
            return 0.0
        return item_count / render_time

    @staticmethod
    def calculate_memory_efficiency(item_count: int, memory_usage: float) -> float:
        """
        计算内存效率

        Args:
            item_count: 项目数量
            memory_usage: 内存使用量（MB）

        Returns:
            内存效率（项目/MB）
        """
        if memory_usage <= 0:
            return 0.0
        return item_count / memory_usage

    @staticmethod
    def calculate_fps(frame_times: List[float]) -> Dict[str, float]:
        """
        计算FPS指标

        Args:
            frame_times: 帧时间列表

        Returns:
            FPS指标
        """
        if not frame_times:
            return {}

        fps_values = [1.0 / ft if ft > 0 else 0 for ft in frame_times]

        return {
            'avg_fps': sum(fps_values) / len(fps_values),
            'min_fps': min(fps_values),
            'max_fps': max(fps_values)
        }


# 创建全局UI渲染指标实例
ui_metrics = UIRenderMetrics()


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== 渲染性能监控测试 ===")

        # 测试渲染性能监控
        render_id = 'test_render'
        render_perf_monitor.start_render(render_id, 'TestComponent')

        time.sleep(0.1)
        duration = render_perf_monitor.end_render(render_id)

        print(f"Render duration: {duration}")

        # 记录帧时间
        for i in range(60):
            frame_time = 0.016 + i * 0.001  # 60FPS到30FPS
            render_perf_monitor.record_frame_time(frame_time)

        fps_stats = render_perf_monitor.get_fps_stats()
        print(f"FPS stats: {fps_stats}")

        # 测试渲染优化
        context = {
            'component_name': 'ListComponent',
            'item_count': 150,
            'image_count': 15,
            'component_count': 25,
            'items': [f"Item {i}" for i in range(150)],
            'images': [{'id': f"img_{i}", 'url': f"http://example.com/img_{i}.jpg"} for i in range(15)],
            'components': [{'id': f"comp_{i}", 'load_func': lambda: None} for i in range(25)]
        }

        result = await optimize_render(context)
        print(f"Optimization result: {result}")

        # 获取优化统计
        opt_stats = render_optimizer.get_optimization_stats()
        print(f"Optimization stats: {opt_stats}")

        # 测试UI指标
        render_efficiency = ui_metrics.calculate_render_efficiency(duration, 150)
        print(f"Render efficiency: {render_efficiency} items/s")

        print("\n✅ 渲染性能监控测试完成")

    asyncio.run(test())
