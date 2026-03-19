import axios from 'axios';

// API配置
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';
const API_TIMEOUT = parseInt(import.meta.env.VITE_API_TIMEOUT) || 30000;

// 创建axios实例
const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: {
    'Content-Type': 'application/json'
  }
});

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    // 可以在这里添加认证token等
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error) => {
    const message = error.response?.data?.message || error.message || '请求失败';
    console.error('API Error:', message);
    return Promise.reject(new Error(message));
  }
);

// Chat API
export const chatAPI = {
  /**
   * 发送消息到Agent
   */
  sendMessage: async (agentId, content, mode = 'text', files = []) => {
    const formData = new FormData();
    formData.append('agent_id', agentId);
    formData.append('content', content);
    formData.append('mode', mode);

    files.forEach((file, index) => {
      formData.append(`files`, file);
    });

    const response = await api.post('/chat', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    });

    return response;
  },

  /**
   * 获取对话历史
   */
  getHistory: async (agentId, limit = 20) => {
    const response = await api.get('/history', {
      params: { agent_id: agentId, limit }
    });
    return response;
  },

  /**
   * 清空对话历史
   */
  clearHistory: async (agentId) => {
    const response = await api.delete('/history', {
      data: { agent_id: agentId }
    });
    return response;
  }
};

// Agent API
export const agentAPI = {
  /**
   * 获取所有Agent
   */
  getAgents: async () => {
    const response = await api.get('/agents');
    return response;
  },

  /**
   * 获取Agent详情
   */
  getAgent: async (agentId) => {
    const response = await api.get(`/agents/${agentId}`);
    return response;
  },

  /**
   * 启动Agent
   */
  startAgent: async (agentId) => {
    const response = await api.post(`/agents/${agentId}/start`);
    return response;
  },

  /**
   * 停止Agent
   */
  stopAgent: async (agentId) => {
    const response = await api.post(`/agents/${agentId}/stop`);
    return response;
  },

  /**
   * 获取Agent状态
   */
  getAgentStatus: async (agentId) => {
    const response = await api.get(`/agents/${agentId}/status`);
    return response;
  }
};

// CrewAI API
export const crewaiAPI = {
  /**
   * 执行CrewAI任务
   */
  executeCrew: async (crewName, tasks, agents) => {
    const response = await api.post('/crewai/execute', {
      crew_name: crewName,
      tasks,
      agents
    });
    return response;
  },

  /**
   * 获取Crew执行结果
   */
  getCrewResult: async (executionId) => {
    const response = await api.get(`/crewai/execution/${executionId}`);
    return response;
  }
};

// LangGraph API
export const langgraphAPI = {
  /**
   * 执行LangGraph工作流
   */
  executeGraph: async (graphName, input, config = {}) => {
    const response = await api.post('/langgraph/execute', {
      graph_name: graphName,
      input,
      config
    });
    return response;
  },

  /**
   * 获取Graph执行结果
   */
  getGraphResult: async (executionId) => {
    const response = await api.get(`/langgraph/execution/${executionId}`);
    return response;
  }
};

// Health API
export const healthAPI = {
  /**
   * 检查API健康状态
   */
  check: async () => {
    const response = await api.get('/health');
    return response;
  },

  /**
   * 获取系统状态
   */
  getStatus: async () => {
    const response = await api.get('/status');
    return response;
  }
};

// 导出所有API
export default api;
