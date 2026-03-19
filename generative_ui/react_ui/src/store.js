import { create } from 'zustand';

// Agent定义
export const AGENTS = [
  {
    id: 'project',
    name: '项目管理Agent',
    description: '负责项目整体规划、进度控制、资源协调',
    skills: ['项目规划', '进度管理', '资源协调', '风险控制'],
    icon: 'Layout'
  },
  {
    id: 'process',
    name: '施工流程Agent',
    description: '负责施工流程设计、工艺指导、技术支持',
    skills: ['流程设计', '工艺指导', '技术支持', '问题诊断'],
    icon: 'Workflow'
  },
  {
    id: 'material',
    name: '材料管理Agent',
    description: '负责材料选择、质量控制、供应链管理',
    skills: ['材料选择', '质量控制', '供应链管理', '成本优化'],
    icon: 'Package'
  },
  {
    id: 'quality',
    name: '质量控制Agent',
    description: '负责质量检测、质量控制、质量报告',
    skills: ['质量检测', '质量控制', '质量报告', '问题整改'],
    icon: 'CheckCircle'
  },
  {
    id: 'safety',
    name: '安全管理Agent',
    description: '负责安全检查、安全教育、风险控制',
    skills: ['安全检查', '安全教育', '风险控制', '事故预防'],
    icon: 'Shield'
  },
  {
    id: 'cost',
    name: '成本管理Agent',
    description: '负责成本核算、成本控制、预算管理',
    skills: ['成本核算', '成本控制', '预算管理', '造价分析'],
    icon: 'DollarSign'
  },
  {
    id: 'standard',
    name: '标准规范Agent',
    description: '负责标准规范查询、合规检查、技术标准',
    skills: ['标准查询', '合规检查', '技术标准', '规范解读'],
    icon: 'FileText'
  },
  {
    id: 'document',
    name: '文档管理Agent',
    description: '负责文档生成、文档管理、文档归档',
    skills: ['文档生成', '文档管理', '文档归档', '版本控制'],
    icon: 'File'
  }
];

// 输入模式
export const INPUT_MODES = [
  { id: 'text', name: '文本输入', icon: 'Type' },
  { id: 'image', name: '图像输入', icon: 'Image' },
  { id: 'multimodal', name: '多模态输入', icon: 'Layers' }
];

// 状态管理
const useStore = create((set, get) => ({
  // 选中的Agent
  selectedAgent: AGENTS[0].id,
  setSelectedAgent: (agentId) => set({ selectedAgent: agentId }),

  // 输入模式
  inputMode: INPUT_MODES[0].id,
  setInputMode: (mode) => set({ inputMode: mode }),

  // 消息列表
  messages: [],
  addMessage: (message) => set((state) => ({
    messages: [...state.messages, { ...message, id: Date.now() }]
  })),
  clearMessages: () => set({ messages: [] }),

  // 上传的文件
  uploadedFiles: [],
  addFile: (file) => set((state) => ({
    uploadedFiles: [...state.uploadedFiles, file]
  })),
  removeFile: (fileId) => set((state) => ({
    uploadedFiles: state.uploadedFiles.filter(f => f.id !== fileId)
  })),
  clearFiles: () => set({ uploadedFiles: [] }),

  // 加载状态
  isLoading: false,
  setIsLoading: (loading) => set({ isLoading: loading }),

  // 错误状态
  error: null,
  setError: (error) => set({ error }),

  // 获取选中的Agent对象
  getSelectedAgent: () => {
    const { selectedAgent } = get();
    return AGENTS.find(a => a.id === selectedAgent);
  },

  // 获取输入模式对象
  getInputMode: () => {
    const { inputMode } = get();
    return INPUT_MODES.find(m => m.id === inputMode);
  }
}));

export default useStore;
