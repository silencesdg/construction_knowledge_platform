"""
Agent执行优化 - 综合优化
Phase 4.1 - 性能优化实施
"""

from typing import List, Dict, Any, Optional
import asyncio
import time
from enum import Enum


class AgentType(Enum):
    """Agent类型"""
    CREWAI = "crewai"
    LANGGRAPH = "langgraph"


class AgentExecutionOptimizer:
    """Agent执行优化器 - 统一接口"""

    def __init__(self):
        """初始化Agent执行优化器"""
        from phase4_optimization.agent_optimization.crewai_optimizer import CrewAIOptimizer
        from phase4_optimization.agent_optimization.langgraph_optimizer import LangGraphOptimizer

        self.crewai_optimizer = CrewAIOptimizer()
        self.langgraph_optimizer = LangGraphOptimizer()
        self.execution_history: List[Dict[str, Any]] = []

    async def execute_agent(
        self,
        agent_type: AgentType,
        agent_id: str,
        inputs: Dict[str, Any],
        use_cache: bool = True,
        use_checkpoint: bool = True
    ) -> Dict[str, Any]:
        """
        执行Agent（统一接口）

        Args:
            agent_type: Agent类型
            agent_id: Agent ID
            inputs: 输入参数
            use_cache: 是否使用缓存
            use_checkpoint: 是否使用检查点

        Returns:
            执行结果
        """
        start_time = time.time()
        result = None
        error = None

        try:
            if agent_type == AgentType.CREWAI:
                from phase4_optimization.agent_optimization.crewai_optimizer import execute_agent_with_cache
                result = await execute_agent_with_cache(agent_id, inputs)
            elif agent_type == AgentType.LANGGRAPH:
                from phase4_optimization.agent_optimization.langgraph_optimizer import execute_graph_with_cache
                result = await execute_graph_with_cache(agent_id, inputs, use_checkpoint)
            else:
                raise ValueError(f"Unknown agent type: {agent_type}")

            status = "success"
        except Exception as e:
            error = str(e)
            status = "error"

        duration = time.time() - start_time

        # 记录执行历史
        execution_record = {
            'agent_type': agent_type.value,
            'agent_id': agent_id,
            'inputs': inputs,
            'status': status,
            'result': result,
            'error': error,
            'duration': duration,
            'timestamp': start_time
        }

        self.execution_history.append(execution_record)

        # 只保留最近1000条记录
        if len(self.execution_history) > 1000:
            self.execution_history = self.execution_history[-1000:]

        return execution_record

    async def execute_multiple_agents(
        self,
        agent_requests: List[Dict[str, Any]],
        use_cache: bool = True,
        use_checkpoint: bool = True
    ) -> List[Dict[str, Any]]:
        """
        并发执行多个Agent

        Args:
            agent_requests: Agent请求列表
            use_cache: 是否使用缓存
            use_checkpoint: 是否使用检查点

        Returns:
            执行结果列表
        """
        # 按Agent类型分组
        crewai_requests = []
        langgraph_requests = []

        for req in agent_requests:
            agent_type_str = req.get('agent_type', 'crewai').lower()

            if agent_type_str == 'crewai':
                crewai_requests.append({
                    'crew_id': req['agent_id'],
                    'inputs': req['inputs']
                })
            elif agent_type_str == 'langgraph':
                langgraph_requests.append({
                    'graph_id': req['agent_id'],
                    'initial_state': req['inputs']
                })

        # 并发执行
        results = []

        if crewai_requests:
            from phase4_optimization.agent_optimization.crewai_optimizer import execute_parallel_agents
            crewai_results = await execute_parallel_agents(crewai_requests)
            results.extend(crewai_results)

        if langgraph_requests:
            from phase4_optimization.agent_optimization.langgraph_optimizer import execute_parallel_graphs
            langgraph_results = await execute_parallel_graphs(langgraph_requests)
            results.extend(langgraph_results)

        return results

    def get_execution_stats(self, agent_type: Optional[AgentType] = None, agent_id: Optional[str] = None) -> Dict[str, Any]:
        """
        获取执行统计信息

        Args:
            agent_type: Agent类型（可选）
            agent_id: Agent ID（可选）

        Returns:
            统计信息
        """
        # 过滤执行历史
        filtered_history = self.execution_history

        if agent_type:
            filtered_history = [r for r in filtered_history if r['agent_type'] == agent_type.value]

        if agent_id:
            filtered_history = [r for r in filtered_history if r['agent_id'] == agent_id]

        if not filtered_history:
            return {}

        # 计算统计信息
        durations = [r['duration'] for r in filtered_history]
        success_count = sum(1 for r in filtered_history if r['status'] == 'success')

        return {
            'total_count': len(filtered_history),
            'success_count': success_count,
            'error_count': len(filtered_history) - success_count,
            'success_rate': success_count / len(filtered_history) if filtered_history else 0,
            'min_duration': min(durations),
            'max_duration': max(durations),
            'avg_duration': sum(durations) / len(durations),
            'p50_duration': sorted(durations)[len(durations) // 2],
            'p95_duration': sorted(durations)[int(len(durations) * 0.95)],
            'p99_duration': sorted(durations)[int(len(durations) * 0.99)]
        }

    def get_execution_history(self, limit: int = 100) -> List[Dict[str, Any]]:
        """
        获取执行历史

        Args:
            limit: 返回数量限制

        Returns:
            执行历史列表
        """
        return self.execution_history[-limit:]


class AgentPerformanceProfiler:
    """Agent性能分析器"""

    def __init__(self):
        """初始化性能分析器"""
        self.profiles: Dict[str, List[Dict[str, Any]]] = {}

    def start_profile(self, profile_id: str, agent_type: AgentType, agent_id: str) -> None:
        """
        开始性能分析

        Args:
            profile_id: 分析ID
            agent_type: Agent类型
            agent_id: Agent ID
        """
        if profile_id not in self.profiles:
            self.profiles[profile_id] = []

        self.profiles[profile_id].append({
            'agent_type': agent_type.value,
            'agent_id': agent_id,
            'start_time': time.time(),
            'end_time': None,
            'duration': None,
            'steps': []
        })

    def end_profile(self, profile_id: str) -> None:
        """
        结束性能分析

        Args:
            profile_id: 分析ID
        """
        if profile_id not in self.profiles or not self.profiles[profile_id]:
            return

        profile = self.profiles[profile_id][-1]
        profile['end_time'] = time.time()
        profile['duration'] = profile['end_time'] - profile['start_time']

    def add_step(self, profile_id: str, step_name: str, duration: float, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        添加步骤

        Args:
            profile_id: 分析ID
            step_name: 步骤名称
            duration: 持续时间
            metadata: 元数据
        """
        if profile_id not in self.profiles or not self.profiles[profile_id]:
            return

        profile = self.profiles[profile_id][-1]
        profile['steps'].append({
            'step_name': step_name,
            'duration': duration,
            'metadata': metadata or {}
        })

    def get_profile(self, profile_id: str) -> Optional[Dict[str, Any]]:
        """
        获取分析结果

        Args:
            profile_id: 分析ID

        Returns:
            分析结果
        """
        if profile_id not in self.profiles or not self.profiles[profile_id]:
            return None

        return self.profiles[profile_id][-1]

    def get_all_profiles(self, agent_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        获取所有分析结果

        Args:
            agent_id: Agent ID（可选）

        Returns:
            分析结果列表
        """
        profiles = []

        for profile_list in self.profiles.values():
            for profile in profile_list:
                if agent_id is None or profile['agent_id'] == agent_id:
                    profiles.append(profile)

        return profiles

    def get_step_stats(self, step_name: str) -> Dict[str, Any]:
        """
        获取步骤统计信息

        Args:
            step_name: 步骤名称

        Returns:
            统计信息
        """
        durations = []

        for profile_list in self.profiles.values():
            for profile in profile_list:
                for step in profile['steps']:
                    if step['step_name'] == step_name:
                        durations.append(step['duration'])

        if not durations:
            return {}

        return {
            'step_name': step_name,
            'count': len(durations),
            'min': min(durations),
            'max': max(durations),
            'avg': sum(durations) / len(durations),
            'p50': sorted(durations)[len(durations) // 2],
            'p95': sorted(durations)[int(len(durations) * 0.95)]
        }


# 创建全局实例
agent_optimizer = AgentExecutionOptimizer()
agent_profiler = AgentPerformanceProfiler()


async def execute_agent_optimized(
    agent_type: str,
    agent_id: str,
    inputs: Dict[str, Any],
    use_cache: bool = True,
    profile: bool = False
) -> Dict[str, Any]:
    """
    优化的Agent执行（简化的统一接口）

    Args:
        agent_type: Agent类型（'crewai' 或 'langgraph'）
        agent_id: Agent ID
        inputs: 输入参数
        use_cache: 是否使用缓存
        profile: 是否进行性能分析

    Returns:
        执行结果
    """
    agent_type_enum = AgentType.CREWAI if agent_type == 'crewai' else AgentType.LANGGRAPH

    # 如果需要性能分析
    if profile:
        import uuid
        profile_id = str(uuid.uuid4())
        agent_profiler.start_profile(profile_id, agent_type_enum, agent_id)

        result = await agent_optimizer.execute_agent(
            agent_type_enum,
            agent_id,
            inputs,
            use_cache=use_cache
        )

        agent_profiler.end_profile(profile_id)

        # 添加步骤信息
        agent_profiler.add_step(profile_id, 'execution', result['duration'])

        # 添加性能分析结果
        result['profile'] = agent_profiler.get_profile(profile_id)
    else:
        result = await agent_optimizer.execute_agent(
            agent_type_enum,
            agent_id,
            inputs,
            use_cache=use_cache
        )

    return result


if __name__ == '__main__':
    # 测试代码
    async def test():
        print("=== Agent执行综合优化测试 ===")

        # 测试性能分析器
        profiler = AgentPerformanceProfiler()

        profile_id = 'test_profile'
        profiler.start_profile(profile_id, AgentType.CREWAI, 'test_agent')

        time.sleep(0.1)
        profiler.add_step(profile_id, 'step_1', 0.05)

        time.sleep(0.1)
        profiler.add_step(profile_id, 'step_2', 0.1)

        profiler.end_profile(profile_id)

        profile = profiler.get_profile(profile_id)
        print(f"Profile: {profile}")

        # 测试步骤统计
        profiler.add_step('test_profile', 'step_1', 0.06)
        profiler.add_step('test_profile', 'step_1', 0.04)

        stats = profiler.get_step_stats('step_1')
        print(f"Step stats: {stats}")

        print("\n✅ Agent执行综合优化测试完成")

    asyncio.run(test())
