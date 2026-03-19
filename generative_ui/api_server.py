"""
建筑工程知识底座 - 后端API服务器
Phase 3.4 - 集成多Agent
"""

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List
import json
import logging
from datetime import datetime

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(
    title="建筑工程知识底座 API",
    description="多Agent系统后端API",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==================== 数据模型 ====================

class ChatRequest(BaseModel):
    agent_id: str
    content: str
    mode: str = "text"

class ChatResponse(BaseModel):
    message: str
    metadata: dict

class AgentInfo(BaseModel):
    id: str
    name: str
    description: str
    skills: List[str]
    status: str

class CrewAIRequest(BaseModel):
    crew_name: str
    tasks: List[dict]
    agents: List[str]

class LangGraphRequest(BaseModel):
    graph_name: str
    input: dict
    config: dict = {}

# ==================== Agent定义 ====================

AGENTS = {
    "project": {
        "id": "project",
        "name": "项目管理Agent",
        "description": "负责项目整体规划、进度控制、资源协调",
        "skills": ["项目规划", "进度管理", "资源协调", "风险控制"],
        "status": "idle"
    },
    "process": {
        "id": "process",
        "name": "施工流程Agent",
        "description": "负责施工流程设计、工艺指导、技术支持",
        "skills": ["流程设计", "工艺指导", "技术支持", "问题诊断"],
        "status": "idle"
    },
    "material": {
        "id": "material",
        "name": "材料管理Agent",
        "description": "负责材料选择、质量控制、供应链管理",
        "skills": ["材料选择", "质量控制", "供应链管理", "成本优化"],
        "status": "idle"
    },
    "quality": {
        "id": "quality",
        "name": "质量控制Agent",
        "description": "负责质量检测、质量控制、质量报告",
        "skills": ["质量检测", "质量控制", "质量报告", "问题整改"],
        "status": "idle"
    },
    "safety": {
        "id": "safety",
        "name": "安全管理Agent",
        "description": "负责安全检查、安全教育、风险控制",
        "skills": ["安全检查", "安全教育", "风险控制", "事故预防"],
        "status": "idle"
    },
    "cost": {
        "id": "cost",
        "name": "成本管理Agent",
        "description": "负责成本核算、成本控制、预算管理",
        "skills": ["成本核算", "成本控制", "预算管理", "造价分析"],
        "status": "idle"
    },
    "standard": {
        "id": "standard",
        "name": "标准规范Agent",
        "description": "负责标准规范查询、合规检查、技术标准",
        "skills": ["标准查询", "合规检查", "技术标准", "规范解读"],
        "status": "idle"
    },
    "document": {
        "id": "document",
        "name": "文档管理Agent",
        "description": "负责文档生成、文档管理、文档归档",
        "skills": ["文档生成", "文档管理", "文档归档", "版本控制"],
        "status": "idle"
    }
}

# ==================== 模拟Agent响应 ====================

def simulate_agent_response(agent_id: str, content: str, mode: str) -> ChatResponse:
    """模拟Agent响应（用于测试）"""
    agent = AGENTS.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent not found: {agent_id}")

    # 构建响应内容
    response_parts = [
        f"✅ 收到您的问题：**{content}**\n\n",
        f"**当前Agent**: {agent['name']}\n",
        f"**输入模式**: {mode}\n\n",
        f"**Agent能力**: {', '.join(agent['skills'])}\n\n",
        "**建议**:\n",
        "- 这是一个模拟响应\n",
        "- 完整的Agent集成将在后续版本中实现\n",
        "- 支持CrewAI和LangGraph Agent\n",
        "- 集成MCP工具（本体查询、GraphRAG、OCR等）\n\n",
        "**技术栈**:\n",
        "- CrewAI（项目管理、施工流程、材料管理）\n",
        "- LangGraph（质量控制、安全管理、成本管理）\n",
        "- ACP通信协议\n",
        "- 10个MCP工具\n",
        "- 多模态支持（文本、图像、文档）"
    ]

    return ChatResponse(
        message="".join(response_parts),
        metadata={
            "agent": agent_id,
            "agent_name": agent["name"],
            "mode": mode,
            "query_length": len(content),
            "timestamp": datetime.now().isoformat(),
            "capabilities": agent["skills"]
        }
    )

def simulate_crewai_response(crew_name: str, tasks: List[dict], agents: List[str]) -> dict:
    """模拟CrewAI响应（用于测试）"""
    return {
        "result": f"CrewAI执行完成\n\nCrew: {crew_name}\nTasks: {len(tasks)}\nAgents: {len(agents)}",
        "metadata": {
            "crew_name": crew_name,
            "tasks_count": len(tasks),
            "agents": agents,
            "timestamp": datetime.now().isoformat()
        }
    }

def simulate_langgraph_response(graph_name: str, input_data: dict, config: dict) -> dict:
    """模拟LangGraph响应（用于测试）"""
    return {
        "result": f"LangGraph执行完成\n\nGraph: {graph_name}\nInput: {input_data}\nConfig: {config}",
        "metadata": {
            "graph_name": graph_name,
            "input": input_data,
            "config": config,
            "timestamp": datetime.now().isoformat()
        }
    }

# ==================== API端点 ====================

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@app.get("/status")
async def get_status():
    """获取系统状态"""
    return {
        "status": "running",
        "agents_count": len(AGENTS),
        "timestamp": datetime.now().isoformat()
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(
    agent_id: str = Form(...),
    content: str = Form(...),
    mode: str = Form("text"),
    files: List[UploadFile] = File([])
):
    """聊天API"""
    logger.info(f"Chat request: agent={agent_id}, mode={mode}, content_length={len(content)}, files={len(files)}")

    try:
        response = simulate_agent_response(agent_id, content, mode)
        return response
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/agents")
async def get_agents():
    """获取所有Agent"""
    return list(AGENTS.values())

@app.get("/agents/{agent_id}")
async def get_agent(agent_id: str):
    """获取Agent详情"""
    agent = AGENTS.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent not found: {agent_id}")
    return agent

@app.get("/agents/{agent_id}/status")
async def get_agent_status(agent_id: str):
    """获取Agent状态"""
    agent = AGENTS.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent not found: {agent_id}")
    return {"agent_id": agent_id, "status": agent["status"]}

@app.post("/agents/{agent_id}/start")
async def start_agent(agent_id: str):
    """启动Agent"""
    agent = AGENTS.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent not found: {agent_id}")
    agent["status"] = "running"
    logger.info(f"Agent started: {agent_id}")
    return {"agent_id": agent_id, "status": "running"}

@app.post("/agents/{agent_id}/stop")
async def stop_agent(agent_id: str):
    """停止Agent"""
    agent = AGENTS.get(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent not found: {agent_id}")
    agent["status"] = "idle"
    logger.info(f"Agent stopped: {agent_id}")
    return {"agent_id": agent_id, "status": "idle"}

@app.post("/crewai/execute")
async def execute_crew(request: CrewAIRequest):
    """执行CrewAI任务"""
    logger.info(f"CrewAI execution: crew={request.crew_name}, tasks={len(request.tasks)}, agents={len(request.agents)}")

    try:
        response = simulate_crewai_response(request.crew_name, request.tasks, request.agents)
        return response
    except Exception as e:
        logger.error(f"Error in crewai execution: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/langgraph/execute")
async def execute_graph(request: LangGraphRequest):
    """执行LangGraph工作流"""
    logger.info(f"LangGraph execution: graph={request.graph_name}, input={request.input}")

    try:
        response = simulate_langgraph_response(request.graph_name, request.input, request.config)
        return response
    except Exception as e:
        logger.error(f"Error in langgraph execution: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ==================== 启动服务器 ====================

if __name__ == "__main__":
    import uvicorn

    logger.info("Starting FastAPI server...")
    logger.info("Docs available at: http://localhost:8000/docs")

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
