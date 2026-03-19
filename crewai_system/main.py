"""
建筑工程知识底座 - 多Agent协作系统主程序
基于CrewAI框架

Version: 2.0
Date: 2026-03-15
Author: 三德子 🐈
"""

import os
import sys
from typing import Dict, Any, List

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from crewai import Crew, Process
from crewai.agents import ALL_AGENTS, AGENT_NAMES
from crewai.tasks import (
    ProjectTasks,
    ProcessTasks,
    MaterialTasks,
    QualityTasks,
    SafetyTasks,
    CostTasks,
    StandardTasks,
    DocumentTasks,
    get_crew
)


# ============================================================================
# 配置
# ============================================================================

class Config:
    """系统配置"""

    # 项目信息
    PROJECT_NAME = "建筑工程知识底座"
    PROJECT_VERSION = "2.0"
    PROJECT_DESCRIPTION = "基于CrewAI的建筑工程多Agent协作系统"

    # 大模型配置
    DEFAULT_LLM = "deepseek-chat"
    LLM_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
    LLM_BASE_URL = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")

    # 工作流配置
    DEFAULT_PROCESS = Process.hierarchical  # 层次化流程

    # 日志配置
    LOG_LEVEL = "INFO"
    LOG_FILE = "logs/crewai_system.log"

    # 输出配置
    OUTPUT_DIR = "outputs"


# ============================================================================
# 主程序类
# ============================================================================

class ConstructionCrewAISystem:
    """建筑工程知识底座 - CrewAI系统"""

    def __init__(self, config: Config = None):
        """
        初始化系统

        Args:
            config: 配置对象
        """
        self.config = config or Config()
        self.crews = {}
        self.agents = ALL_AGENTS

        # 初始化输出目录
        os.makedirs(self.config.OUTPUT_DIR, exist_ok=True)
        os.makedirs("logs", exist_ok=True)

        self._initialize_crews()

    def _initialize_crews(self):
        """初始化Crew"""
        print("正在初始化CrewAI系统...")

        # 创建项目管理Crew
        self.crews["project"] = get_crew("project")

        # 创建全流程Crew
        self.crews["full"] = get_crew("full")

        print(f"✓ 已初始化 {len(self.crews)} 个Crew")
        print(f"✓ 已配置 {len(self.agents)} 个Agent")

    def list_agents(self) -> Dict[str, str]:
        """
        列出所有Agent

        Returns:
            Agent字典
        """
        return AGENT_NAMES

    def list_crews(self) -> List[str]:
        """
        列出所有Crew

        Returns:
            Crew名称列表
        """
        return list(self.crews.keys())

    def run_project_planning(self, project_info: str) -> str:
        """
        执行项目规划任务

        Args:
            project_info: 项目信息

        Returns:
            执行结果
        """
        print("\n" + "=" * 60)
        print("执行项目规划任务")
        print("=" * 60)

        task = ProjectTasks.project_planning(project_info)

        crew = self.crews["project"]
        crew.tasks = [task]

        result = crew.kickoff()

        self._save_output("project_planning", result)

        return result

    def run_process_design(self, project_type: str, requirements: str) -> str:
        """
        执行流程设计任务

        Args:
            project_type: 项目类型
            requirements: 需求描述

        Returns:
            执行结果
        """
        print("\n" + "=" * 60)
        print("执行流程设计任务")
        print("=" * 60)

        task = ProcessTasks.process_design(project_type, requirements)

        crew = self.crews["project"]
        crew.tasks = [task]

        result = crew.kickoff()

        self._save_output("process_design", result)

        return result

    def run_quality_inspection(self, construction_area: str, inspection_items: List[str]) -> str:
        """
        执行质量检测任务

        Args:
            construction_area: 施工区域
            inspection_items: 检测项目

        Returns:
            执行结果
        """
        print("\n" + "=" * 60)
        print("执行质量检测任务")
        print("=" * 60)

        task = QualityTasks.quality_inspection(construction_area, inspection_items)

        crew = self.crews["project"]
        crew.tasks = [task]

        result = crew.kickoff()

        self._save_output("quality_inspection", result)

        return result

    def run_full_process(self, input_data: Dict[str, Any]) -> str:
        """
        执行全流程任务（多Agent协作）

        Args:
            input_data: 输入数据

        Returns:
            执行结果
        """
        print("\n" + "=" * 60)
        print("执行全流程任务（多Agent协作）")
        print("=" * 60)

        crew = self.crews["full"]

        result = crew.kickoff(inputs=input_data)

        self._save_output("full_process", result)

        return result

    def _save_output(self, task_name: str, output: str):
        """
        保存输出

        Args:
            task_name: 任务名称
            output: 输出内容
        """
        import datetime

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{task_name}_{timestamp}.md"
        filepath = os.path.join(self.config.OUTPUT_DIR, filename)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"# {task_name.upper()} - 输出报告\n\n")
            f.write(f"**时间**: {timestamp}\n\n")
            f.write("---\n\n")
            f.write(output)

        print(f"✓ 输出已保存到: {filepath}")

    def show_info(self):
        """显示系统信息"""
        print("\n" + "=" * 60)
        print(self.config.PROJECT_NAME)
        print("=" * 60)
        print(f"版本: {self.config.PROJECT_VERSION}")
        print(f"描述: {self.config.PROJECT_DESCRIPTION}")
        print(f"\n已配置 {len(self.agents)} 个Agent:")
        for key, name in AGENT_NAMES.items():
            print(f"  - {name}")
        print(f"\n已初始化 {len(self.crews)} 个Crew:")
        for crew_name in self.crews.keys():
            print(f"  - {crew_name}")
        print("=" * 60)


# ============================================================================
# 命令行界面
# ============================================================================

def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(
        description="建筑工程知识底座 - 多Agent协作系统"
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="显示系统信息"
    )
    parser.add_argument(
        "--list-agents",
        action="store_true",
        help="列出所有Agent"
    )
    parser.add_argument(
        "--list-crews",
        action="store_true",
        help="列出所有Crew"
    )
    parser.add_argument(
        "--task",
        type=str,
        choices=["project-planning", "process-design", "quality-inspection", "full"],
        help="执行指定任务"
    )
    parser.add_argument(
        "--project-info",
        type=str,
        help="项目信息（用于项目规划任务）"
    )
    parser.add_argument(
        "--project-type",
        type=str,
        help="项目类型（用于流程设计任务）"
    )
    parser.add_argument(
        "--requirements",
        type=str,
        help="需求描述（用于流程设计任务）"
    )

    args = parser.parse_args()

    # 初始化系统
    system = ConstructionCrewAISystem()

    # 处理命令
    if args.info:
        system.show_info()
    elif args.list_agents:
        print("\n可用的Agent:")
        for key, name in system.list_agents().items():
            print(f"  {key}: {name}")
    elif args.list_crews:
        print("\n可用的Crew:")
        for crew_name in system.list_crews():
            print(f"  - {crew_name}")
    elif args.task:
        if args.task == "project-planning":
            if not args.project_info:
                print("错误: 需要提供 --project-info 参数")
                return
            result = system.run_project_planning(args.project_info)
            print("\n执行结果:")
            print(result)
        elif args.task == "process-design":
            if not args.project_type or not args.requirements:
                print("错误: 需要提供 --project-type 和 --requirements 参数")
                return
            result = system.run_process_design(args.project_type, args.requirements)
            print("\n执行结果:")
            print(result)
        elif args.task == "quality-inspection":
            if not args.project_info:
                print("错误: 需要提供 --project-info 参数")
                return
            inspection_items = ["结构", "装饰", "机电"]
            result = system.run_quality_inspection(args.project_info, inspection_items)
            print("\n执行结果:")
            print(result)
        elif args.task == "full":
            input_data = {
                "project_info": args.project_info or "示例项目",
                "project_type": args.project_type or "住宅建筑",
                "requirements": args.requirements or "满足质量、安全、环保要求"
            }
            result = system.run_full_process(input_data)
            print("\n执行结果:")
            print(result)
    else:
        # 默认显示系统信息
        system.show_info()


if __name__ == "__main__":
    main()
