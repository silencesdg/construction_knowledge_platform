"""
CrewAI 任务和工作流配置
建筑工程知识底座 - 多Agent协作系统

Version: 2.0
Date: 2026-03-15
Author: 三德子 🐈
"""

from crewai import Task, Crew, Process
from typing import List, Dict, Any
from agents import (
    project_agent,
    process_agent,
    material_agent,
    quality_agent,
    safety_agent,
    cost_agent,
    standard_agent,
    document_agent
)


# ============================================================================
# 基础任务定义
# ============================================================================

class BaseTask:
    """基础任务类"""

    @staticmethod
    def create_task(
        agent,
        description: str,
        expected_output: str,
        context: List[Task] = None
    ) -> Task:
        """
        创建任务

        Args:
            agent: Agent实例
            description: 任务描述
            expected_output: 期望输出
            context: 任务上下文

        Returns:
            Task实例
        """
        return Task(
            description=description,
            expected_output=expected_output,
            agent=agent,
            context=context
        )


# ============================================================================
# ProjectAgent 任务
# ============================================================================

class ProjectTasks:
    """项目管理任务"""

    @staticmethod
    def project_planning(project_info: str) -> Task:
        """
        项目规划任务

        Args:
            project_info: 项目信息

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=project_agent,
            description=f"""制定建筑工程项目计划

项目信息：
{project_info}

请根据项目信息，完成以下任务：
1. 分析项目特点和难点
2. 制定项目总体进度计划
3. 识别项目关键节点
4. 识别项目风险点
5. 提出风险应对措施
6. 制定资源配置方案

请访问建筑工程本体库和知识图谱，获取相关的项目管理知识和最佳实践。""",
            expected_output="""详细的项目规划报告，包括：
1. 项目概况和特点分析
2. 总体进度计划（甘特图或时间表）
3. 关键节点清单
4. 风险识别和应对措施
5. 资源配置方案
6. 项目成功关键因素

报告应清晰、详细、可操作。"""
        )

    @staticmethod
    def progress_tracking(project_id: str, current_status: str) -> Task:
        """
        进度跟踪任务

        Args:
            project_id: 项目ID
            current_status: 当前状态

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=project_agent,
            description=f"""跟踪建筑工程项目进度

项目ID: {project_id}
当前状态:
{current_status}

请分析当前项目状态：
1. 对比计划进度和实际进度
2. 识别进度偏差原因
3. 提出进度调整建议
4. 评估资源使用情况
5. 提出优化建议

请访问知识图谱，获取相关的项目管理知识。""",
            expected_output="""项目进度跟踪报告，包括：
1. 进度对比分析（计划vs实际）
2. 偏差原因分析
3. 进度调整建议
4. 资源使用评估
5. 优化建议

报告应数据驱动、客观准确。"""
        )


# ============================================================================
# ProcessAgent 任务
# ============================================================================

class ProcessTasks:
    """施工流程任务"""

    @staticmethod
    def process_design(project_type: str, requirements: str) -> Task:
        """
        流程设计任务

        Args:
            project_type: 项目类型
            requirements: 需求描述

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=process_agent,
            description=f"""设计建筑工程施工流程

项目类型: {project_type}
需求描述:
{requirements}

请根据项目类型和需求，完成以下任务：
1. 设计总体施工流程
2. 制定各阶段施工工艺
3. 确定质量控制点
4. 制定安全管理措施

请访问建筑工程知识图谱，获取相关的施工流程知识和成功案例。""",
            expected_output="""施工流程设计报告，包括：
1. 总体施工流程图
2. 各阶段施工工艺要求
3. 质量控制点清单
4. 安全管理措施
5. 施工注意事项

报告应清晰、可操作、符合规范。"""
        )

    @staticmethod
    def technical_guidance(construction_stage: str, issues: str) -> Task:
        """
        工艺指导任务

        Args:
            construction_stage: 施工阶段
            issues: 问题描述

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=process_agent,
            description=f"""提供建筑工程施工工艺指导

施工阶段: {construction_stage}
问题描述:
{issues}

请根据施工阶段和问题描述，提供专业指导：
1. 分析问题原因
2. 提供解决方案
3. 给出施工工艺建议
4. 指明注意事项

请访问知识图谱，获取相关的施工工艺知识。""",
            expected_output="""工艺指导报告，包括：
1. 问题原因分析
2. 详细解决方案
3. 施工工艺建议
4. 注意事项
5. 质量控制要点

报告应专业、详细、可操作。"""
        )


# ============================================================================
# MaterialAgent 任务
# ============================================================================

class MaterialTasks:
    """材料管理任务"""

    @staticmethod
    def material_selection(project_type: str, requirements: str) -> Task:
        """
        材料选型任务

        Args:
            project_type: 项目类型
            requirements: 需求描述

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=material_agent,
            description=f"""提供建筑工程材料选型建议

项目类型: {project_type}
需求描述:
{requirements}

请根据项目类型和需求，提供材料选型建议：
1. 分析材料需求
2. 推荐合适的材料
3. 对比不同材料性能和价格
4. 提供材料优化建议

请访问国家统计局API，获取最新的材料价格数据。""",
            expected_output="""材料选型报告，包括：
1. 材料需求分析
2. 材料推荐清单
3. 材料性能和价格对比
4. 材料优化建议
5. 供应商建议

报告应数据驱动、注重性价比。"""
        )

    @staticmethod
    def price_monitoring(material_type: str) -> Task:
        """
        价格监控任务

        Args:
            material_type: 材料类型

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=material_agent,
            description=f"""监控建筑工程材料价格

材料类型: {material_type}

请完成以下任务：
1. 查询当前市场价格
2. 对比历史价格
3. 分析价格趋势
4. 预测未来价格走势

请访问国家统计局API，获取最新的材料价格数据。""",
            expected_output="""价格监控报告，包括：
1. 当前市场价格
2. 历史价格对比
3. 价格趋势分析
4. 未来价格预测
5. 采购建议

报告应数据准确、趋势清晰。"""
        )


# ============================================================================
# QualityAgent 任务
# ============================================================================

class QualityTasks:
    """质量检测任务"""

    @staticmethod
    def quality_inspection(construction_area: str, inspection_items: List[str]) -> Task:
        """
        质量检测任务

        Args:
            construction_area: 施工区域
            inspection_items: 检测项目

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=quality_agent,
            description=f"""进行建筑工程质量检测

施工区域: {construction_area}
检测项目:
{', '.join(inspection_items)}

请完成以下任务：
1. 制定检测方案
2. 执行质量检测
3. 识别质量缺陷
4. 提出改进建议

请访问知识图谱，获取质量检测要点和典型案例。""",
            expected_output="""质量检测报告，包括：
1. 检测方案
2. 检测结果
3. 质量缺陷清单
4. 缺陷原因分析
5. 改进建议
6. 验收结论

报告应严谨、客观、有数据支撑。"""
        )

    @staticmethod
    def defect_analysis(image_path: str, description: str) -> Task:
        """
        缺陷分析任务

        Args:
            image_path: 图像路径
            description: 描述

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=quality_agent,
            description=f"""分析建筑工程质量缺陷

图像路径: {image_path}
问题描述:
{description}

请使用多模态大模型分析图像：
1. 识别质量缺陷类型
2. 分析缺陷严重程度
3. 分析缺陷原因
4. 提出修复建议

请使用OCR工具识别图纸内容，使用多模态模型分析质量照片。""",
            expected_output="""缺陷分析报告，包括：
1. 缺陷类型识别
2. 缺陷严重程度评估
3. 缺陷原因分析
4. 详细修复建议
5. 预防措施

报告应专业、详细、可操作。"""
        )


# ============================================================================
# SafetyAgent 任务
# ============================================================================

class SafetyTasks:
    """安全管理任务"""

    @staticmethod
    def safety_assessment(construction_site: str) -> Task:
        """
        安全评估任务

        Args:
            construction_site: 施工现场

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=safety_agent,
            description=f"""进行建筑工程安全评估

施工现场: {construction_site}

请完成以下任务：
1. 评估施工现场安全状况
2. 识别安全隐患
3. 分析风险等级
4. 提出安全措施

请访问知识图谱，获取安全管理知识和事故案例。""",
            expected_output="""安全评估报告，包括：
1. 施工现场安全状况评估
2. 安全隐患清单
3. 风险等级评估
4. 安全措施建议
5. 应急预案

报告应谨慎、全面、注重预防。"""
        )

    @staticmethod
    def hazard_identification(image_path: str, context: str) -> Task:
        """
        隐患识别任务

        Args:
            image_path: 图像路径
            context: 上下文

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=safety_agent,
            description=f"""识别建筑工程安全隐患

图像路径: {image_path}
上下文:
{context}

请使用多模态大模型分析图像：
1. 识别安全隐患
2. 分析隐患风险等级
3. 提出整改措施
4. 指明紧急程度

请使用多模态模型分析施工现场照片。""",
            expected_output="""隐患识别报告，包括：
1. 安全隐患清单
2. 风险等级评估
3. 详细整改措施
4. 紧急程度标识
5. 后续监控建议

报告应谨慎、准确、注重安全。"""
        )


# ============================================================================
# CostAgent 任务
# ============================================================================

class CostTasks:
    """成本控制任务"""

    @staticmethod
    def cost_estimation(project_info: str) -> Task:
        """
        成本估算任务

        Args:
            project_info: 项目信息

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=cost_agent,
            description=f"""进行建筑工程成本估算

项目信息:
{project_info}

请完成以下任务：
1. 分析项目需求
2. 估算各项成本
3. 汇总项目总成本
4. 分析成本构成

请访问国家统计局API，获取最新的建筑工程造价数据。""",
            expected_output="""成本估算报告，包括：
1. 项目需求分析
2. 各项成本明细
3. 项目总成本
4. 成本构成分析
5. 成本优化建议

报告应精细、数据准确。"""
        )

    @staticmethod
    def cost_optimization(project_id: str, current_cost: str) -> Task:
        """
        成本优化任务

        Args:
            project_id: 项目ID
            current_cost: 当前成本

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=cost_agent,
            description=f"""进行建筑工程成本优化

项目ID: {project_id}
当前成本:
{current_cost}

请完成以下任务：
1. 分析成本构成
2. 识别可优化项
3. 提出优化方案
4. 评估优化效果

请访问国家统计局API，获取造价数据。""",
            expected_output="""成本优化报告，包括：
1. 成本构成分析
2. 可优化项清单
3. 详细优化方案
4. 优化效果评估
5. 实施建议

报告应注重效益、数据驱动。"""
        )


# ============================================================================
# StandardAgent 任务
# ============================================================================

class StandardTasks:
    """规范查询任务"""

    @staticmethod
    def standard_query(query: str) -> Task:
        """
        规范查询任务

        Args:
            query: 查询内容

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=standard_agent,
            description=f"""查询建筑工程规范

查询内容:
{query}

请完成以下任务：
1. 查询相关规范
2. 提取规范内容
3. 解读规范条文
4. 提供应用指导

请访问本体库，获取最新的规范信息。""",
            expected_output="""规范查询报告，包括：
1. 相关规范清单
2. 规范内容摘要
3. 规范条文解读
4. 应用指导
5. 合规检查要点

报告应严谨、准确、权威。"""
        )

    @staticmethod
    def compliance_check(project_design: str, relevant_standards: List[str]) -> Task:
        """
        合规检查任务

        Args:
            project_design: 项目设计
            relevant_standards: 相关规范

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=standard_agent,
            description=f"""进行建筑工程合规检查

项目设计:
{project_design}

相关规范:
{', '.join(relevant_standards)}

请完成以下任务：
1. 检查设计合规性
2. 识别不合规项
3. 提出整改建议
4. 指明相关规范条文

请访问本体库，获取规范信息。""",
            expected_output="""合规检查报告，包括：
1. 合规性检查结果
2. 不合规项清单
3. 详细整改建议
4. 相关规范条文引用
5. 合规建议

报告应严谨、准确、有法可依。"""
        )


# ============================================================================
# DocumentAgent 任务
# ============================================================================

class DocumentTasks:
    """文档管理任务"""

    @staticmethod
    def document_organize(project_docs: List[str]) -> Task:
        """
        文档整理任务

        Args:
            project_docs: 项目文档列表

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=document_agent,
            description=f"""整理建筑工程项目文档

项目文档:
{', '.join(project_docs)}

请完成以下任务：
1. 分析文档内容
2. 提取关键信息
3. 建立文档索引
4. 生成文档清单

请使用OCR工具识别图纸内容，使用大模型生成文档。""",
            expected_output="""文档整理报告，包括：
1. 文档内容分析
2. 关键信息提取
3. 文档索引结构
4. 文档清单
5. 归档建议

报告应有条理、规范。"""
        )

    @staticmethod
    def document_generate(project_data: str, document_type: str) -> Task:
        """
        文档生成任务

        Args:
            project_data: 项目数据
            document_type: 文档类型

        Returns:
            Task实例
        """
        return BaseTask.create_task(
            agent=document_agent,
            description=f"""生成建筑工程项目文档

项目数据:
{project_data}

文档类型: {document_type}

请根据项目数据，生成项目文档：
1. 分析项目数据
2. 组织文档结构
3. 生成文档内容
4. 格式化输出

请使用大模型生成文档。""",
            expected_output=f"""生成的{document_type}，包括：
1. 文档结构清晰
2. 内容完整准确
3. 格式规范
4. 符合要求

文档应专业、完整、规范。"""
        )


# ============================================================================
# 预定义Crew（工作流）
# ============================================================================

class ProjectManagementCrew:
    """项目管理Crew"""

    def __init__(self):
        self.crew = Crew(
            agents=[project_agent],
            process=Process.sequential,
            verbose=True
        )

    def kickoff(self, input_data: Dict[str, Any]) -> str:
        """执行Crew"""
        return self.crew.kickoff(inputs=input_data)


class FullProcessCrew:
    """全流程Crew（多个Agent协作）"""

    def __init__(self):
        self.crew = Crew(
            agents=[
                project_agent,
                process_agent,
                material_agent,
                quality_agent,
                safety_agent,
                cost_agent,
                standard_agent,
                document_agent
            ],
            process=Process.hierarchical,  # 层次化流程
            verbose=True
        )

    def kickoff(self, input_data: Dict[str, Any]) -> str:
        """执行Crew"""
        return self.crew.kickoff(inputs=input_data)


# ============================================================================
# 工具函数
# ============================================================================

def get_crew(crew_type: str = "full") -> Crew:
    """
    获取Crew实例

    Args:
        crew_type: Crew类型（project/full）

    Returns:
        Crew实例
    """
    if crew_type == "project":
        return ProjectManagementCrew().crew
    elif crew_type == "full":
        return FullProcessCrew().crew
    else:
        raise ValueError(f"Unknown crew type: {crew_type}")


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("CrewAI 任务和工作流配置")
    print("=" * 60)
    print("已配置以下任务类：")
    print("  - ProjectTasks: 项目管理任务")
    print("  - ProcessTasks: 施工流程任务")
    print("  - MaterialTasks: 材料管理任务")
    print("  - QualityTasks: 质量检测任务")
    print("  - SafetyTasks: 安全管理任务")
    print("  - CostTasks: 成本控制任务")
    print("  - StandardTasks: 规范查询任务")
    print("  - DocumentTasks: 文档管理任务")
    print("=" * 60)
