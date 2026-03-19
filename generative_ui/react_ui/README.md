# React UI - 建筑工程知识底座

**项目**: 建筑工程知识底座
**组件**: React UI
**版本**: 1.0
**日期**: 2026-03-15
**作者**: 三德子 🐈

---

## 📋 简介

React UI是建筑工程知识底座的Web生产版本，提供：
- 现代化React应用架构
- 多Agent交互界面
- 多模态输入（文本、图像、文档）
- 实时对话
- 响应式设计

---

## 🚀 技术栈

### 核心框架

- **React 18**: UI框架
- **Vite**: 构建工具
- **Zustand**: 状态管理
- **Tailwind CSS**: 样式框架
- **Lucide React**: 图标库
- **React Markdown**: Markdown渲染
- **React Dropzone**: 文件上传

### 开发工具

- **ESLint**: 代码检查
- **PostCSS**: CSS处理
- **Autoprefixer**: CSS自动前缀

---

## 🚀 快速开始

### 安装依赖

```bash
cd generative_ui/react_ui
npm install
```

### 运行开发服务器

```bash
npm run dev
```

浏览器会自动打开 `http://localhost:5173`

### 构建生产版本

```bash
npm run build
```

### 预览生产版本

```bash
npm run preview
```

---

## 🎯 功能特性

### 1. 多Agent选择

支持8个专业Agent：
- ProjectAgent（项目管理）
- ProcessAgent（施工流程）
- MaterialAgent（材料管理）
- QualityAgent（质量控制）
- SafetyAgent（安全管理）
- CostAgent（成本管理）
- StandardAgent（标准规范）
- DocumentAgent（文档管理）

### 2. 多模态输入

- **文本输入**: 纯文本查询，支持Markdown
- **图像输入**: 拖放或点击上传图像
- **多模态输入**: 同时上传图像和文档

### 3. 实时对话

- 消息历史显示
- Markdown格式渲染
- 元数据显示
- 自动滚动

### 4. 用户体验

- 响应式设计
- 深色主题
- 流畅动画
- 键盘快捷键

---

## 📋 文件结构

```
react_ui/
├── public/                    # 静态资源
├── src/
│   ├── components/           # React组件
│   │   ├── Layout.jsx        # 主布局
│   │   ├── Sidebar.jsx       # 侧边栏
│   │   ├── ChatArea.jsx      # 聊天区域
│   │   ├── MessageList.jsx   # 消息列表
│   │   ├── TextInputArea.jsx    # 文本输入
│   │   ├── ImageInputArea.jsx   # 图像输入
│   │   └── MultimodalInputArea.jsx  # 多模态输入
│   ├── hooks/               # 自定义hooks
│   ├── services/            # API服务
│   ├── store.js             # 状态管理
│   ├── App.jsx             # 主应用
│   ├── App.css             # 全局样式
│   ├── index.css           # CSS入口
│   └── main.jsx            # React入口
├── index.html               # HTML入口
├── package.json             # 依赖配置
├── vite.config.js          # Vite配置
├── tailwind.config.js       # Tailwind配置
├── postcss.config.js        # PostCSS配置
└── README.md               # 使用说明
```

---

## 🎨 界面预览

### 主界面布局

```
┌──────────────────────────────────────────────────┐
│  🏗️ 建筑工程知识底座                               │
├──────────────────┬─────────────────────────────────┤
│                  │                                 │
│  [侧边栏]        │  [消息列表]                     │
│  - Agent选择     │  - 用户消息                     │
│  - 输入模式      │  - Assistant消息                │
│  - Agent信息     │                                 │
│  - 系统状态      │                                 │
│  - 重置按钮      │                                 │
│                  │  [输入区域]                     │
│                  │  - 文本/图像/多模态              │
└──────────────────┴─────────────────────────────────┘
```

### Agent选择界面

- 卡片式布局
- Agent图标和描述
- 核心能力标签
- 高亮选中状态

### 消息界面

- 用户消息（右侧，蓝色）
- Assistant消息（左侧，灰色）
- Markdown渲染
- 元数据显示

---

## 🔧 配置选项

### 修改Agent列表

编辑 `src/store.js` 中的 `AGENTS` 数组：

```javascript
export const AGENTS = [
  {
    id: 'project',
    name: '项目管理Agent',
    description: '负责项目整体规划、进度控制、资源协调',
    skills: ['项目规划', '进度管理', '资源协调', '风险控制'],
    icon: 'Layout'
  },
  // 添加更多Agent...
];
```

### 修改输入模式

编辑 `src/store.js` 中的 `INPUT_MODES` 数组：

```javascript
export const INPUT_MODES = [
  { id: 'text', name: '文本输入', icon: 'Type' },
  { id: 'image', name: '图像输入', icon: 'Image' },
  { id: 'multimodal', name: '多模态输入', icon: 'Layers' }
];
```

### 修改主题

编辑 `tailwind.config.js` 中的 `theme.colors`：

```javascript
theme: {
  extend: {
    colors: {
      primary: {
        50: '#f0f9ff',
        // ... 更多颜色
      }
    }
  }
}
```

---

## 🧪 测试

### 手动测试

1. 启动开发服务器：`npm run dev`
2. 打开浏览器：http://localhost:5173
3. 测试功能：
   - 选择不同的Agent
   - 切换输入模式
   - 发送文本消息
   - 上传图像
   - 上传文档
   - 重置对话

### 测试清单

- [ ] Agent选择功能
- [ ] 文本输入功能
- [ ] 图像上传功能
- [ ] 文档上传功能
- [ ] 消息显示功能
- [ ] Markdown渲染
- [ ] 重置对话功能
- [ ] 响应式布局

---

## 🚀 后端集成

### API服务

创建 `src/services/api.js`：

```javascript
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

export const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
});

export const chatAPI = {
  sendMessage: async (agentId, content, files) => {
    const formData = new FormData();
    formData.append('agent_id', agentId);
    formData.append('content', content);

    files.forEach(file => {
      formData.append('files', file);
    });

    const response = await api.post('/chat', formData);
    return response.data;
  }
};
```

### 集成示例

在 `TextInputArea.jsx` 中：

```javascript
import { chatAPI } from '../services/api';

const handleSubmit = async (e) => {
  e.preventDefault();

  try {
    const response = await chatAPI.sendMessage(
      selectedAgent,
      input.trim(),
      uploadedFiles
    );

    addMessage({
      role: 'assistant',
      content: response.message,
      agentId: selectedAgent,
      metadata: response.metadata
    });
  } catch (error) {
    console.error('Error:', error);
  }
};
```

---

## 📋 已知限制

- 当前版本使用模拟响应
- 后端API集成待完成
- 多Agent集成待完成
- 多模态集成待完成
- 图像识别功能待实现
- 文档解析功能待实现

---

## 🎯 未来计划

### v1.1

- 集成后端API
- 实现真实Agent通信
- 添加错误处理
- 改进用户体验

### v1.2

- 集成OCR图像识别
- 集成多模态模型
- 支持文档上传和解析
- 添加更多交互功能

### v2.0

- 支持多人协作
- 添加项目管理功能
- 支持数据可视化
- 集成更多Agent

---

## 📋 参考资料

- [React文档](https://react.dev/)
- [Vite文档](https://vitejs.dev/)
- [Zustand文档](https://docs.pmnd.rs/zustand)
- [Tailwind CSS文档](https://tailwindcss.com/)
- [Lucide React](https://lucide.dev/)

---

## 📝 开发规范

### 代码风格

- 使用ESLint进行代码检查
- 遵循React最佳实践
- 使用函数组件和Hooks
- 组件文件名使用PascalCase

### 提交规范

```
feat: 添加新功能
fix: 修复bug
docs: 文档更新
style: 代码格式
refactor: 代码重构
test: 测试相关
chore: 构建/工具链相关
```

---

**文档版本**: 1.0
**创建时间**: 2026-03-15
**状态**: 🟢 正常
**下一步**: 集成后端API
