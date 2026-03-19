"""
Streamlit UI - 建筑工程知识底座
Phase 3.4 - 生成式UI

Version: 1.0
Date: 2026-03-15
Author: 三德子 🐈

说明:
- Streamlit原型
- 多Agent交互界面
- 多模态实时交互
"""

import streamlit as st
import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../.."))

# 导入必要的模块
from crewai_system.agents import AgentFactory
from crewai_system.tasks import TaskFactory
from acp_protocol.client_server import ACPSystem

# ============================================================================
# 配置
# ============================================================================

st.set_page_config(
    page_title="建筑工程知识底座",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# Session State 初始化
# ============================================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_agent" not in st.session_state:
    st.session_state.selected_agent = "ProjectAgent"

if "input_mode" not in st.session_state:
    st.session_state.input_mode = "text"

if "uploaded_images" not in st.session_state:
    st.session_state.uploaded_images = []

# ============================================================================
# 核心功能
# ============================================================================

def get_available_agents():
    """
    获取可用的Agent列表

    Returns:
        Agent列表
    """

    return [
        "ProjectAgent",      # 项目管理Agent
        "ProcessAgent",       # 施工流程Agent
        "MaterialAgent",      # 材料管理Agent
        "QualityAgent",       # 质量控制Agent
        "SafetyAgent",        # 安全管理Agent
        "CostAgent",          # 成本管理Agent
        "StandardAgent",      # 标准规范Agent
        "DocumentAgent"       # 文档管理Agent
    ]


def display_message(role: str, content: str, metadata: dict = None):
    """
    显示消息

    Args:
        role: 角色（user/assistant）
        content: 消息内容
        metadata: 元数据
    """

    with st.chat_message(role):
        st.markdown(content)

        if metadata:
            with st.expander("详细信息"):
                st.json(metadata)


def process_user_query(query: str, agent_name: str) -> tuple[str, dict]:
    """
    处理用户查询

    Args:
        query: 查询内容
        agent_name: Agent名称

    Returns:
        (响应内容, 元数据)
    """

    # TODO: 集成CrewAI或LangGraph系统
    # 这里先返回模拟数据

    agent_descriptions = {
        "ProjectAgent": "项目管理Agent，负责项目整体规划和协调",
        "ProcessAgent": "施工流程Agent，负责施工流程和工艺指导",
        "MaterialAgent": "材料管理Agent，负责材料选择和管理",
        "QualityAgent": "质量控制Agent，负责质量检测和控制",
        "SafetyAgent": "安全管理Agent，负责安全检查和管理",
        "CostAgent": "成本管理Agent，负责成本核算和控制",
        "StandardAgent": "标准规范Agent，负责标准规范查询",
        "DocumentAgent": "文档管理Agent，负责文档生成和管理"
    }

    # 模拟响应
    response = f"✅ {agent_descriptions.get(agent_name, agent_name)}已处理您的查询：\n\n**{query}**\n\n这是一个模拟响应。完整的多Agent集成将在后续版本中实现。"

    metadata = {
        "agent": agent_name,
        "query_length": len(query),
        "timestamp": st.session_state.get("last_timestamp", "")
    }

    return response, metadata


# ============================================================================
# 侧边栏
# ============================================================================

with st.sidebar:
    st.title("🏗️ 建筑工程知识底座")
    st.markdown("---")

    # Agent选择
    st.subheader("🤖 选择Agent")
    available_agents = get_available_agents()
    selected_agent = st.selectbox(
        "选择要咨询的Agent:",
        available_agents,
        index=0,
        key="agent_selector"
    )
    st.session_state.selected_agent = selected_agent

    # Agent信息
    agent_info = {
        "ProjectAgent": {
            "name": "项目管理Agent",
            "description": "负责项目整体规划、进度控制、资源协调",
            "skills": ["项目规划", "进度管理", "资源协调", "风险控制"]
        },
        "ProcessAgent": {
            "name": "施工流程Agent",
            "description": "负责施工流程设计、工艺指导、技术支持",
            "skills": ["流程设计", "工艺指导", "技术支持", "问题诊断"]
        },
        "MaterialAgent": {
            "name": "材料管理Agent",
            "description": "负责材料选择、质量控制、供应链管理",
            "skills": ["材料选择", "质量控制", "供应链管理", "成本优化"]
        },
        "QualityAgent": {
            "name": "质量控制Agent",
            "description": "负责质量检测、质量控制、质量报告",
            "skills": ["质量检测", "质量控制", "质量报告", "问题整改"]
        },
        "SafetyAgent": {
            "name": "安全管理Agent",
            "description": "负责安全检查、安全教育、风险控制",
            "skills": ["安全检查", "安全教育", "风险控制", "事故预防"]
        },
        "CostAgent": {
            "name": "成本管理Agent",
            "description": "负责成本核算、成本控制、预算管理",
            "skills": ["成本核算", "成本控制", "预算管理", "造价分析"]
        },
        "StandardAgent": {
            "name": "标准规范Agent",
            "description": "负责标准规范查询、合规检查、技术标准",
            "skills": ["标准查询", "合规检查", "技术标准", "规范解读"]
        },
        "DocumentAgent": {
            "name": "文档管理Agent",
            "description": "负责文档生成、文档管理、文档归档",
            "skills": ["文档生成", "文档管理", "文档归档", "版本控制"]
        }
    }

    info = agent_info.get(selected_agent, {})
    st.markdown(f"**{info.get('name', selected_agent)}**")
    st.markdown(f"*{info.get('description', '')}*")
    st.markdown("**核心能力:**")
    for skill in info.get("skills", []):
        st.markdown(f"- {skill}")

    st.markdown("---")

    # 输入模式
    st.subheader("📝 输入模式")
    input_mode = st.radio(
        "选择输入模式:",
        ["文本输入", "图像输入", "多模态输入"],
        key="input_mode_selector"
    )

    st.session_state.input_mode = {
        "文本输入": "text",
        "图像输入": "image",
        "多模态输入": "multimodal"
    }[input_mode]

    # 系统状态
    st.markdown("---")
    st.subheader("📊 系统状态")
    st.metric("总消息数", len(st.session_state.messages))
    st.metric("当前Agent", selected_agent)

    # 重置按钮
    if st.button("🔄 重置对话"):
        st.session_state.messages = []
        st.rerun()

# ============================================================================
# 主界面
# ============================================================================

st.title(f"🏗️ {selected_agent}")
st.markdown(f"*{info.get('description', '')}*")
st.markdown("---")

# 显示历史消息
for message in st.session_state.messages:
    display_message(
        message["role"],
        message["content"],
        message.get("metadata")
    )

# ============================================================================
# 输入区域
# ============================================================================

st.subheader("💬 输入您的查询")

# 根据输入模式显示不同的输入界面
if st.session_state.input_mode == "text":
    # 文本输入
    user_input = st.text_area(
        "请输入您的问题:",
        placeholder="例如：混凝土施工需要注意什么？",
        height=100,
        key="text_input"
    )

    if st.button("📤 发送", key="send_text"):
        if user_input:
            # 添加用户消息
            st.session_state.messages.append({
                "role": "user",
                "content": user_input,
                "metadata": {
                    "agent": selected_agent,
                    "input_mode": "text"
                }
            })

            # 处理查询
            with st.spinner(f"{selected_agent}正在处理..."):
                response, metadata = process_user_query(user_input, selected_agent)

                # 添加助手消息
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "metadata": metadata
                })

            st.session_state.last_timestamp = "2026-03-15 10:00:00"
            st.rerun()

elif st.session_state.input_mode == "image":
    # 图像输入
    uploaded_file = st.file_uploader(
        "上传图纸或照片:",
        type=["jpg", "jpeg", "png"],
        key="image_uploader"
    )

    if uploaded_file:
        st.image(uploaded_file, caption="上传的图像", use_column_width=True)

        user_input = st.text_area(
            "请描述您的问题:",
            placeholder="例如：这张图纸中的结构是什么？",
            height=50,
            key="image_text_input"
        )

        if st.button("📤 发送", key="send_image"):
            if user_input:
                # 添加用户消息
                st.session_state.messages.append({
                    "role": "user",
                    "content": f"**图像上传**\n\n{user_input}",
                    "metadata": {
                        "agent": selected_agent,
                        "input_mode": "image",
                        "image_name": uploaded_file.name
                    }
                })

                # 处理查询（模拟）
                response = f"✅ 图像识别功能正在开发中。\n\n您上传了图像：**{uploaded_file.name}**\n\n您的问题是：**{user_input}**\n\n完整的多模态集成将在后续版本中实现。"

                # 添加助手消息
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "metadata": {
                        "agent": selected_agent,
                        "input_mode": "image"
                    }
                })

                st.session_state.last_timestamp = "2026-03-15 10:00:00"
                st.rerun()

elif st.session_state.input_mode == "multimodal":
    # 多模态输入
    col1, col2 = st.columns(2)

    with col1:
        uploaded_file = st.file_uploader(
            "上传图纸或照片:",
            type=["jpg", "jpeg", "png"],
            key="multimodal_image_uploader"
        )

        if uploaded_file:
            st.image(uploaded_file, caption="上传的图像", use_column_width=True)

    with col2:
        user_input = st.text_area(
            "请输入您的问题:",
            placeholder="例如：这张图纸中的结构是什么？需要注意什么？",
            height=150,
            key="multimodal_text_input"
        )

        # 文档上传
        doc_file = st.file_uploader(
            "上传文档:",
            type=["pdf", "doc", "docx"],
            key="multimodal_doc_uploader"
        )

        if doc_file:
            st.success(f"文档已上传: {doc_file.name}")

    if st.button("📤 发送", key="send_multimodal"):
        if user_input:
            # 构建内容
            content_parts = []

            if uploaded_file:
                content_parts.append(f"**图像**: {uploaded_file.name}")

            if doc_file:
                content_parts.append(f"**文档**: {doc_file.name}")

            content_parts.append(f"\n**问题**: {user_input}")

            # 添加用户消息
            st.session_state.messages.append({
                "role": "user",
                "content": "\n".join(content_parts),
                "metadata": {
                    "agent": selected_agent,
                    "input_mode": "multimodal",
                    "image_name": uploaded_file.name if uploaded_file else None,
                    "doc_name": doc_file.name if doc_file else None
                }
            })

            # 处理查询（模拟）
            response_parts = ["✅ 多模态分析功能正在开发中。"]

            if uploaded_file:
                response_parts.append(f"\n- 图像识别：{uploaded_file.name}")

            if doc_file:
                response_parts.append(f"\n- 文档解析：{doc_file.name}")

            response_parts.append(f"\n- 您的问题：{user_input}")

            response_parts.append("\n\n完整的多模态集成将在后续版本中实现。")

            # 添加助手消息
            st.session_state.messages.append({
                "role": "assistant",
                "content": "".join(response_parts),
                "metadata": {
                    "agent": selected_agent,
                    "input_mode": "multimodal"
                }
            })

            st.session_state.last_timestamp = "2026-03-15 10:00:00"
            st.rerun()

# ============================================================================
# 页脚
# ============================================================================

st.markdown("---")
st.markdown("""
💡 **提示**:
- 使用侧边栏选择不同的Agent
- 支持文本、图像、多模态三种输入模式
- 点击"重置对话"清空历史消息

🚀 **版本**: v1.0 | 📅 **日期**: 2026-03-15 | 👨‍💻 **作者**: 三德子 🐈
""")
