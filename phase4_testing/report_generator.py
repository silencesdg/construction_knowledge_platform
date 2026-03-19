"""
性能测试 - 性能分析报告
Phase 4.2 - 性能测试
"""

from typing import Dict, List, Any, Optional
from datetime import datetime
import json
from pathlib import Path


class PerformanceReportGenerator:
    """性能分析报告生成器"""

    def __init__(self):
        """初始化报告生成器"""
        self.benchmark_results: Dict[str, Any] = {}
        self.stress_test_results: Dict[str, Any] = {}
        self.load_test_results: Dict[str, Any] = {}
        self.memory_analysis: Dict[str, Any] = {}
        self.profile_stats: Dict[str, Any] = {}

    def add_benchmark_results(self, results: Dict[str, Any]) -> None:
        """
        添加基准测试结果

        Args:
            results: 基准测试结果
        """
        self.benchmark_results.update(results)

    def add_stress_test_results(self, results: Dict[str, Any]) -> None:
        """
        添加压力测试结果

        Args:
            results: 压力测试结果
        """
        self.stress_test_results.update(results)

    def add_load_test_results(self, results: Dict[str, Any]) -> None:
        """
        添加负载测试结果

        Args:
            results: 负载测试结果
        """
        self.load_test_results.update(results)

    def add_memory_analysis(self, analysis: Dict[str, Any]) -> None:
        """
        添加内存分析结果

        Args:
            analysis: 内存分析结果
        """
        self.memory_analysis.update(analysis)

    def add_profile_stats(self, stats: Dict[str, Any]) -> None:
        """
        添加性能分析统计

        Args:
            stats: 性能分析统计
        """
        self.profile_stats.update(stats)

    def generate_report(self) -> Dict[str, Any]:
        """
        生成性能分析报告

        Returns:
            报告数据
        """
        report = {
            'report_title': '建筑工程知识底座性能分析报告',
            'report_date': datetime.now().isoformat(),
            'project_phase': 'Phase 4.2 - 性能测试',
            'summary': self._generate_summary(),
            'benchmark_tests': self._analyze_benchmark_tests(),
            'stress_tests': self._analyze_stress_tests(),
            'load_tests': self._analyze_load_tests(),
            'memory_analysis': self._analyze_memory(),
            'performance_profiles': self._analyze_profiles(),
            'recommendations': self._generate_recommendations()
        }

        return report

    def _generate_summary(self) -> Dict[str, Any]:
        """生成摘要"""
        summary = {
            'total_tests': 0,
            'passed_tests': 0,
            'failed_tests': 0,
            'overall_performance': 'Good',
            'key_findings': []
        }

        # 统计基准测试
        if self.benchmark_results:
            summary['total_tests'] += len(self.benchmark_results)

        # 统计压力测试
        if self.stress_test_results:
            summary['total_tests'] += len(self.stress_test_results)
            success_rates = [r['success_rate'] for r in self.stress_test_results.values()]
            if success_rates:
                avg_success_rate = sum(success_rates) / len(success_rates)
                summary['key_findings'].append(
                    f"平均成功率: {avg_success_rate * 100:.2f}%"
                )

        # 统计负载测试
        if self.load_test_results:
            summary['total_tests'] += len(self.load_test_results)
            success_rates = [r['success_rate'] for r in self.load_test_results.values()]
            if success_rates:
                avg_success_rate = sum(success_rates) / len(success_rates)
                summary['key_findings'].append(
                    f"平均负载成功率: {avg_success_rate * 100:.2f}%"
                )

        # 内存分析
        if self.memory_analysis:
            summary['key_findings'].append("内存分析完成")

        # 性能分析
        if self.profile_stats:
            summary['key_findings'].append("性能分析完成")

        return summary

    def _analyze_benchmark_tests(self) -> List[Dict[str, Any]]:
        """分析基准测试"""
        results = []

        for test_name, result in self.benchmark_results.items():
            analysis = {
                'test_name': test_name,
                'iterations': result.get('iterations', 0),
                'avg_time_ms': result.get('avg_time', 0) * 1000,
                'min_time_ms': result.get('min_time', 0) * 1000,
                'max_time_ms': result.get('max_time', 0) * 1000,
                'p95_time_ms': result.get('p95_time', 0) * 1000,
                'ops_per_sec': result.get('ops_per_sec', 0),
                'performance': 'Good' if result.get('ops_per_sec', 0) > 10 else 'Needs Improvement'
            }
            results.append(analysis)

        return results

    def _analyze_stress_tests(self) -> List[Dict[str, Any]]:
        """分析压力测试"""
        results = []

        for test_name, result in self.stress_test_results.items():
            analysis = {
                'test_name': test_name,
                'duration': result.get('duration', 0),
                'total_requests': result.get('total_requests', 0),
                'success_rate': result.get('success_rate', 0) * 100,
                'avg_response_time_ms': result.get('avg_response_time', 0) * 1000,
                'p95_response_time_ms': result.get('p95_response_time', 0) * 1000,
                'throughput': result.get('throughput', 0),
                'peak_throughput': result.get('peak_throughput', 0),
                'stability': 'Stable' if result.get('success_rate', 0) > 0.95 else 'Unstable'
            }
            results.append(analysis)

        return results

    def _analyze_load_tests(self) -> List[Dict[str, Any]]:
        """分析负载测试"""
        results = []

        for test_name, result in self.load_test_results.items():
            analysis = {
                'test_name': test_name,
                'total_requests': result.get('total_requests', 0),
                'success_rate': result.get('success_rate', 0) * 100,
                'avg_response_time_ms': result.get('avg_response_time', 0) * 1000,
                'p95_response_time_ms': result.get('p95_response_time', 0) * 1000,
                'scalability': 'Good' if result.get('success_rate', 0) > 0.9 else 'Needs Improvement'
            }
            results.append(analysis)

        return results

    def _analyze_memory(self) -> Dict[str, Any]:
        """分析内存"""
        analysis = {
            'memory_usage': [],
            'memory_growth': [],
            'potential_leaks': []
        }

        for name, growth in self.memory_analysis.items():
            analysis['memory_usage'].append({
                'name': name,
                'rss_mb_growth': growth.get('rss_mb_growth', 0),
                'vms_mb_growth': growth.get('vms_mb_growth', 0)
            })

            if growth.get('rss_mb_per_sec', 0) > 1.0:
                analysis['potential_leaks'].append({
                    'name': name,
                    'growth_rate_mb_per_sec': growth.get('rss_mb_per_sec', 0)
                })

        return analysis

    def _analyze_profiles(self) -> List[Dict[str, Any]]:
        """分析性能"""
        results = []

        for name, stats in self.profile_stats.items():
            analysis = {
                'function_name': name,
                'execution_time': stats.get('execution_time', {}),
                'memory_usage_mb': stats.get('memory_usage_mb', {}),
                'performance': 'Good'
            }

            # 评估性能
            exec_time = stats.get('execution_time', {})
            if exec_time.get('avg', 0) > 0.1:  # 超过100ms
                analysis['performance'] = 'Needs Improvement'

            results.append(analysis)

        return results

    def _generate_recommendations(self) -> List[Dict[str, Any]]:
        """生成建议"""
        recommendations = []

        # 分析基准测试
        for test_name, result in self.benchmark_results.items():
            if result.get('ops_per_sec', 0) < 10:
                recommendations.append({
                    'type': 'Optimization',
                    'priority': 'High',
                    'test': test_name,
                    'recommendation': f"测试 '{test_name}' 性能较低，建议优化算法或减少不必要的计算"
                })

        # 分析压力测试
        for test_name, result in self.stress_test_results.items():
            if result.get('success_rate', 0) < 0.95:
                recommendations.append({
                    'type': 'Stability',
                    'priority': 'High',
                    'test': test_name,
                    'recommendation': f"压力测试 '{test_name}' 成功率低于95%，建议增加错误处理和重试机制"
                })

            if result.get('p95_response_time', 0) > 0.5:  # 超过500ms
                recommendations.append({
                    'type': 'Performance',
                    'priority': 'Medium',
                    'test': test_name,
                    'recommendation': f"压力测试 '{test_name}' P95响应时间过高，建议优化查询或增加缓存"
                })

        # 分析内存
        for name, growth in self.memory_analysis.items():
            if growth.get('rss_mb_per_sec', 0) > 1.0:
                recommendations.append({
                    'type': 'Memory',
                    'priority': 'High',
                    'test': name,
                    'recommendation': f"检测到潜在的内存泄漏，建议检查对象生命周期和释放逻辑"
                })

        # 如果没有建议，添加一般性建议
        if not recommendations:
            recommendations.append({
                'type': 'General',
                'priority': 'Low',
                'recommendation': '系统性能良好，建议继续监控并定期进行性能测试'
            })

        return recommendations

    def save_report_json(self, filepath: str) -> None:
        """
        保存报告为JSON文件

        Args:
            filepath: 文件路径
        """
        report = self.generate_report()

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

    def save_report_markdown(self, filepath: str) -> None:
        """
        保存报告为Markdown文件

        Args:
            filepath: 文件路径
        """
        report = self.generate_report()

        md_content = f"""# {report['report_title']}

**报告日期**: {report['report_date']}
**项目阶段**: {report['project_phase']}

---

## 📊 执行摘要

{self._format_summary(report['summary'])}

---

## 🔍 基准测试

{self._format_benchmark_tests(report['benchmark_tests'])}

---

## 🚀 压力测试

{self._format_stress_tests(report['stress_tests'])}

---

## 📈 负载测试

{self._format_load_tests(report['load_tests'])}

---

## 💾 内存分析

{self._format_memory_analysis(report['memory_analysis'])}

---

## 🎯 性能分析

{self._format_performance_profiles(report['performance_profiles'])}

---

## 💡 优化建议

{self._format_recommendations(report['recommendations'])}

---

*报告生成时间: {datetime.now().isoformat()}*
"""

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(md_content)

    def _format_summary(self, summary: Dict[str, Any]) -> str:
        """格式化摘要"""
        content = f"""
- **总测试数**: {summary['total_tests']}
- **通过测试**: {summary['passed_tests']}
- **失败测试**: {summary['failed_tests']}
- **整体性能**: {summary['overall_performance']}

### 关键发现
"""
        for finding in summary['key_findings']:
            content += f"- {finding}\n"

        return content

    def _format_benchmark_tests(self, tests: List[Dict[str, Any]]) -> str:
        """格式化基准测试"""
        if not tests:
            return "无基准测试数据"

        content = ""

        for test in tests:
            content += f"""
### {test['test_name']}

- **迭代次数**: {test['iterations']}
- **平均时间**: {test['avg_time_ms']:.2f}ms
- **最小时间**: {test['min_time_ms']:.2f}ms
- **最大时间**: {test['max_time_ms']:.2f}ms
- **P95时间**: {test['p95_time_ms']:.2f}ms
- **吞吐量**: {test['ops_per_sec']:.2f} ops/s
- **性能评估**: {test['performance']}

---

"""

        return content

    def _format_stress_tests(self, tests: List[Dict[str, Any]]) -> str:
        """格式化压力测试"""
        if not tests:
            return "无压力测试数据"

        content = ""

        for test in tests:
            content += f"""
### {test['test_name']}

- **持续时间**: {test['duration']:.2f}s
- **总请求数**: {test['total_requests']}
- **成功率**: {test['success_rate']:.2f}%
- **平均响应时间**: {test['avg_response_time_ms']:.2f}ms
- **P95响应时间**: {test['p95_response_time_ms']:.2f}ms
- **吞吐量**: {test['throughput']:.2f} req/s
- **峰值吞吐量**: {test['peak_throughput']} req/s
- **稳定性**: {test['stability']}

---

"""

        return content

    def _format_load_tests(self, tests: List[Dict[str, Any]]) -> str:
        """格式化负载测试"""
        if not tests:
            return "无负载测试数据"

        content = ""

        for test in tests:
            content += f"""
### {test['test_name']}

- **总请求数**: {test['total_requests']}
- **成功率**: {test['success_rate']:.2f}%
- **平均响应时间**: {test['avg_response_time_ms']:.2f}ms
- **P95响应时间**: {test['p95_response_time_ms']:.2f}ms
- **可扩展性**: {test['scalability']}

---

"""

        return content

    def _format_memory_analysis(self, analysis: Dict[str, Any]) -> str:
        """格式化内存分析"""
        if not analysis.get('memory_usage'):
            return "无内存分析数据"

        content = "### 内存使用情况\n\n"

        for usage in analysis['memory_usage']:
            content += f"- **{usage['name']}**: RSS增长 {usage['rss_mb_growth']:.2f}MB, VMS增长 {usage['vms_mb_growth']:.2f}MB\n"

        if analysis.get('potential_leaks'):
            content += "\n### 潜在内存泄漏\n\n"
            for leak in analysis['potential_leaks']:
                content += f"- **{leak['name']}**: 增长率 {leak['growth_rate_mb_per_sec']:.2f}MB/s\n"

        return content

    def _format_performance_profiles(self, profiles: List[Dict[str, Any]]) -> str:
        """格式化性能分析"""
        if not profiles:
            return "无性能分析数据"

        content = ""

        for profile in profiles:
            content += f"""
### {profile['function_name']}

- **执行时间**: 平均 {profile['execution_time'].get('avg', 0) * 1000:.2f}ms, P95 {profile['execution_time'].get('p95', 0) * 1000:.2f}ms
- **内存使用**: 平均 {profile['memory_usage_mb'].get('avg', 0):.2f}MB
- **性能评估**: {profile['performance']}

---

"""

        return content

    def _format_recommendations(self, recommendations: List[Dict[str, Any]]) -> str:
        """格式化建议"""
        if not recommendations:
            return "无建议"

        content = ""

        for rec in recommendations:
            priority_emoji = '🔴' if rec['priority'] == 'High' else '🟡' if rec['priority'] == 'Medium' else '🟢'

            content += f"""
### {priority_emoji} {rec['type']} - {rec['priority']}

{rec['recommendation']}

"""

        return content


# 创建全局报告生成器
report_generator = PerformanceReportGenerator()


if __name__ == '__main__':
    # 测试代码
    def test():
        print("=== 性能分析报告测试 ===")

        generator = PerformanceReportGenerator()

        # 添加测试数据
        generator.add_benchmark_results({
            'test_multiply': {
                'iterations': 100,
                'avg_time': 0.01,
                'min_time': 0.009,
                'max_time': 0.012,
                'p95_time': 0.011,
                'ops_per_sec': 100.0
            }
        })

        generator.add_stress_test_results({
            'stress_test_1': {
                'duration': 5.0,
                'total_requests': 500,
                'success_rate': 0.98,
                'avg_response_time': 0.05,
                'p95_response_time': 0.08,
                'throughput': 100.0,
                'peak_throughput': 150
            }
        })

        # 生成报告
        report = generator.generate_report()

        print(f"Report title: {report['report_title']}")
        print(f"Total tests: {report['summary']['total_tests']}")
        print(f"Recommendations: {len(report['recommendations'])}")

        # 保存报告
        generator.save_report_json('/tmp/performance_report.json')
        generator.save_report_markdown('/tmp/performance_report.md')

        print("\n✅ 性能分析报告测试完成")

    test()
