import { useState, useCallback } from 'react';
import React from 'react';
import useStore from '../store';
import { chatAPI, crewaiAPI, langgraphAPI, agentAPI } from '../services/api';
import wsManager from '../services/websocket';

/**
 * 使用聊天功能的Hook
 */
export const useChat = () => {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const selectedAgent = useStore((state) => state.selectedAgent);
  const inputMode = useStore((state) => state.inputMode);
  const uploadedFiles = useStore((state) => state.uploadedFiles);
  const addMessage = useStore((state) => state.addMessage);
  const updateIsLoading = useStore((state) => state.setIsLoading);
  const updateError = useStore((state) => state.setError);

  /**
   * 发送消息
   */
  const sendMessage = useCallback(async (content) => {
    if (!content.trim() && uploadedFiles.length === 0) {
      return;
    }

    setIsLoading(true);
    setError(null);

    try {
      // 添加用户消息
      const userMessage = {
        role: 'user',
        content: content.trim() || '（文件上传）',
        agentId: selectedAgent,
        inputMode: inputMode,
        timestamp: new Date().toLocaleTimeString('zh-CN', {
          hour: '2-digit',
          minute: '2-digit'
        }),
        metadata: {
          hasFiles: uploadedFiles.length > 0,
          fileCount: uploadedFiles.length,
          mode: inputMode
        }
      };
      addMessage(userMessage);

      // 准备文件
      const files = uploadedFiles.map(f => {
        // 如果是DataURL，转换为Blob
        if (f.url && f.url.startsWith('data:')) {
          const response = fetch(f.url);
          const blob = response.then(r => r.blob());
          return new File([blob], f.name, { type: f.type });
        }
        return f;
      });

      // 调用API
      let response;

      // 根据Agent类型选择不同的API
      const agentType = getAgentType(selectedAgent);

      switch (agentType) {
        case 'crewai':
          response = await crewaiAPI.executeCrew(
            'ProjectManagementCrew',
            [{ description: content.trim() }],
            [selectedAgent]
          );
          break;

        case 'langgraph':
          response = await langgraphAPI.executeGraph(
            'ConstructionGraph',
            { query: content.trim(), agent: selectedAgent }
          );
          break;

        default:
          response = await chatAPI.sendMessage(
            selectedAgent,
            content.trim(),
            inputMode,
            files
          );
      }

      // 添加Assistant消息
      const assistantMessage = {
        role: 'assistant',
        content: response.message || response.result || '处理完成',
        agentId: selectedAgent,
        inputMode: inputMode,
        timestamp: new Date().toLocaleTimeString('zh-CN', {
          hour: '2-digit',
          minute: '2-digit'
        }),
        metadata: response.metadata || {
          agent: selectedAgent,
          mode: inputMode
        }
      };
      addMessage(assistantMessage);

    } catch (err) {
      console.error('Error sending message:', err);
      setError(err.message);

      // 添加错误消息
      addMessage({
        role: 'assistant',
        content: `❌ 处理请求时出错：${err.message}`,
        agentId: selectedAgent,
        timestamp: new Date().toLocaleTimeString('zh-CN', {
          hour: '2-digit',
          minute: '2-digit'
        })
      });
    } finally {
      setIsLoading(false);
    }
  }, [selectedAgent, inputMode, uploadedFiles, addMessage, setIsLoading, setError]);

  return {
    sendMessage,
    isLoading,
    error
  };
};

/**
 * 获取Agent类型
 */
const getAgentType = (agentId) => {
  // 这里可以根据实际需要配置
  // CrewAI Agents
  const crewaiAgents = ['project', 'process', 'material'];
  if (crewaiAgents.includes(agentId)) {
    return 'crewai';
  }

  // LangGraph Agents
  const langgraphAgents = ['quality', 'safety', 'cost'];
  if (langgraphAgents.includes(agentId)) {
    return 'langgraph';
  }

  // 默认使用普通Chat API
  return 'chat';
};

/**
 * 使用WebSocket的Hook
 */
export const useWebSocketConnection = () => {
  const [connected, setConnected] = useState(false);
  const [messages, setMessages] = useState([]);

  React.useEffect(() => {
    // 连接WebSocket
    wsManager.connect().then(() => {
      setConnected(true);
    });

    // 监听消息
    const handleMessage = (data) => {
      setMessages(prev => [...prev, data]);

      // 如果是聊天消息，添加到store
      if (data.type === 'chat') {
        useStore.getState().addMessage({
          role: data.role,
          content: data.content,
          agentId: data.agentId,
          timestamp: new Date().toLocaleTimeString('zh-CN', {
            hour: '2-digit',
            minute: '2-digit'
          }),
          metadata: data.metadata
        });
      }
    };

    wsManager.on('message', handleMessage);

    return () => {
      wsManager.off('message', handleMessage);
      wsManager.disconnect();
    };
  }, []);

  return { connected, messages };
};

/**
 * 使用Agent状态的Hook
 */
export const useAgentStatus = (agentId) => {
  const [status, setStatus] = useState('idle');
  const [loading, setLoading] = useState(false);

  const fetchStatus = useCallback(async () => {
    if (!agentId) return;

    setLoading(true);
    try {
      const data = await agentAPI.getAgentStatus(agentId);
      setStatus(data.status);
    } catch (err) {
      console.error('Failed to fetch agent status:', err);
    } finally {
      setLoading(false);
    }
  }, [agentId]);

  React.useEffect(() => {
    fetchStatus();
    const interval = setInterval(fetchStatus, 5000); // 每5秒刷新一次
    return () => clearInterval(interval);
  }, [fetchStatus]);

  return { status, loading, refetch: fetchStatus };
};

/**
 * 使用文件上传的Hook
 */
export const useFileUpload = () => {
  const [uploading, setUploading] = useState(false);
  const [progress, setProgress] = useState(0);

  const uploadFile = useCallback(async (file) => {
    setUploading(true);
    setProgress(0);

    try {
      // 模拟上传进度
      const interval = setInterval(() => {
        setProgress(prev => {
          if (prev >= 90) {
            clearInterval(interval);
            return 90;
          }
          return prev + 10;
        });
      }, 100);

      // TODO: 实际上传到服务器
      await new Promise(resolve => setTimeout(resolve, 1000));

      clearInterval(interval);
      setProgress(100);

      return {
        id: Date.now(),
        name: file.name,
        type: file.type,
        size: file.size,
        url: URL.createObjectURL(file)
      };
    } catch (err) {
      console.error('Failed to upload file:', err);
      throw err;
    } finally {
      setUploading(false);
    }
  }, []);

  return { uploadFile, uploading, progress };
};
