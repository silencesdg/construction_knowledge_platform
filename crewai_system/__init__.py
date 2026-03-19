"""
建筑工程知识底座 - 多Agent协作系统
基于CrewAI框架

Version: 2.0
Date: 2026-03-15
Author: 三德子 🐈
"""

__version__ = "2.0"
__author__ = "三德子 🐈"
__description__ = "基于CrewAI的建筑工程多Agent协作系统"

# 延迟导入，避免循环导入
__all__ = [
    # Agents
    "ALL_AGENTS",
    "AGENT_NAMES",
    "AGENT_METADATA",
    "get_agent",
    "get_all_agents",
    "get_agent_metadata",
    "get_agents_by_keyword",
    # Tasks
    "ProjectTasks",
    "ProcessTasks",
    "MaterialTasks",
    "QualityTasks",
    "SafetyTasks",
    "CostTasks",
    "StandardTasks",
    "DocumentTasks",
    "get_crew",
    # Main
    "ConstructionCrewAISystem"
]

def __getattr__(name):
    """延迟导入，避免循环导入"""
    if name in [
        "ALL_AGENTS", "AGENT_NAMES", "AGENT_METADATA",
        "get_agent", "get_all_agents", "get_agent_metadata", "get_agents_by_keyword"
    ]:
        from .agents import (
            ALL_AGENTS, AGENT_NAMES, AGENT_METADATA,
            get_agent, get_all_agents, get_agent_metadata, get_agents_by_keyword
        )
        return locals()[name]
    elif name in [
        "ProjectTasks", "ProcessTasks", "MaterialTasks",
        "QualityTasks", "SafetyTasks", "CostTasks",
        "StandardTasks", "DocumentTasks", "get_crew"
    ]:
        from .tasks import (
            ProjectTasks, ProcessTasks, MaterialTasks,
            QualityTasks, SafetyTasks, CostTasks,
            StandardTasks, DocumentTasks, get_crew
        )
        return locals()[name]
    elif name == "ConstructionCrewAISystem":
        from .main import ConstructionCrewAISystem
        return ConstructionCrewAISystem
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
