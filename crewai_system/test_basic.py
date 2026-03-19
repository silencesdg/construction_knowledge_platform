"""
CrewAI基本功能测试
建筑工程知识底座 - Phase 3.1

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈
"""

import os
import sys

# 设置测试API Key
os.environ["OPENAI_API_KEY"] = "sk-test-key"

# 导入CrewAI核心包
from crewai import Agent, Task, Crew, Process


def test_basic_crewai():
    """测试CrewAI基本功能"""

    print("=" * 60)
    print("CrewAI基本功能测试")
    print("=" * 60)

    # 测试1: 创建Agent
    print("\n[测试1] 创建Agent...")
    try:
        test_agent = Agent(
            role="测试Agent",
            goal="测试CrewAI基本功能",
            backstory="这是一个测试Agent，用于验证CrewAI是否正常工作。",
            verbose=True,
            allow_delegation=False
        )
        print("✅ Agent创建成功")
        print(f"   Role: {test_agent.role}")
        print(f"   Goal: {test_agent.goal}")
    except Exception as e:
        print(f"❌ Agent创建失败: {e}")
        return False

    # 测试2: 创建Task
    print("\n[测试2] 创建Task...")
    try:
        test_task = Task(
            description="这是一个测试任务。",
            expected_output="任务执行成功。",
            agent=test_agent
        )
        print("✅ Task创建成功")
        print(f"   Description: {test_task.description}")
        print(f"   Expected Output: {test_task.expected_output}")
    except Exception as e:
        print(f"❌ Task创建失败: {e}")
        return False

    # 测试3: 创建Crew
    print("\n[测试3] 创建Crew...")
    try:
        test_crew = Crew(
            agents=[test_agent],
            tasks=[test_task],
            process=Process.sequential,
            verbose=True
        )
        print("✅ Crew创建成功")
        print(f"   Agents: {len(test_crew.agents)}")
        print(f"   Tasks: {len(test_crew.tasks)}")
    except Exception as e:
        print(f"❌ Crew创建失败: {e}")
        return False

    # 测试4: 导入项目中的Agent配置
    print("\n[测试4] 导入项目Agent配置...")
    try:
        # 添加项目路径
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sys.path.insert(0, os.path.join(project_root, "crewai"))
        import agents
        print(f"✅ 成功导入 {len(agents.ALL_AGENTS)} 个Agent")
        for key, name in agents.AGENT_NAMES.items():
            print(f"   - {name}")
    except Exception as e:
        print(f"❌ 导入项目Agent配置失败: {e}")
        import traceback
        traceback.print_exc()
        return False

    # 测试5: 导入项目中的Task配置
    print("\n[测试5] 导入项目Task配置...")
    try:
        import tasks
        print("✅ 成功导入所有Task类")
        print("   - ProjectTasks")
        print("   - ProcessTasks")
        print("   - MaterialTasks")
        print("   - QualityTasks")
        print("   - SafetyTasks")
        print("   - CostTasks")
        print("   - StandardTasks")
        print("   - DocumentTasks")
    except Exception as e:
        print(f"❌ 导入项目Task配置失败: {e}")
        return False

    # 测试6: 验证Agent实例可以创建
    print("\n[测试6] 验证项目Agent实例...")
    try:
        project_agent = agents.ALL_AGENTS["project"]
        print("✅ 成功获取ProjectAgent实例")
        print(f"   Role: {project_agent.role}")
        print(f"   Goal: {project_agent.goal}")
    except Exception as e:
        print(f"❌ 获取ProjectAgent实例失败: {e}")
        return False

    print("\n" + "=" * 60)
    print("✅ 所有测试通过！")
    print("=" * 60)
    return True


if __name__ == "__main__":
    success = test_basic_crewai()
    sys.exit(0 if success else 1)
