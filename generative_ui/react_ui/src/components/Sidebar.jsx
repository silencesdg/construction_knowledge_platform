import React, { useState } from 'react';
import useStore, { AGENTS, INPUT_MODES } from '../store';
import * as Icons from 'lucide-react';

function Sidebar() {
  const selectedAgent = useStore((state) => state.selectedAgent);
  const setSelectedAgent = useStore((state) => state.setSelectedAgent);
  const inputMode = useStore((state) => state.inputMode);
  const setInputMode = useStore((state) => state.setInputMode);
  const messages = useStore((state) => state.messages);
  const clearMessages = useStore((state) => state.clearMessages);
  const clearFiles = useStore((state) => state.clearFiles);

  const agent = AGENTS.find(a => a.id === selectedAgent);
  const AgentIcon = Icons[agent?.icon] || Icons.Bot;

  const handleReset = () => {
    if (window.confirm('确定要清空所有消息和文件吗？')) {
      clearMessages();
      clearFiles();
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* 标题 */}
      <div className="p-4 border-b border-gray-700">
        <h1 className="text-xl font-bold flex items-center gap-2">
          <span className="text-3xl">🏗️</span>
          <span>建筑工程知识底座</span>
        </h1>
        <p className="text-sm text-gray-400 mt-1">Construction Knowledge Base</p>
      </div>

      {/* Agent选择 */}
      <div className="flex-1 overflow-y-auto p-4">
        <div className="mb-6">
          <h2 className="text-sm font-semibold text-gray-400 mb-3 flex items-center gap-2">
            <Icons.Bot className="w-4 h-4" />
            选择Agent
          </h2>
          <div className="space-y-2">
            {AGENTS.map((a) => {
              const Icon = Icons[a.icon] || Icons.Bot;
              const isSelected = selectedAgent === a.id;
              return (
                <button
                  key={a.id}
                  onClick={() => setSelectedAgent(a.id)}
                  className={`w-full text-left p-3 rounded-lg transition-colors ${
                    isSelected
                      ? 'bg-primary-600 text-white'
                      : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                  }`}
                >
                  <div className="flex items-start gap-2">
                    <Icon className="w-5 h-5 mt-0.5 flex-shrink-0" />
                    <div className="flex-1 min-w-0">
                      <div className="font-medium text-sm">{a.name}</div>
                      <div className="text-xs text-gray-400 mt-0.5 line-clamp-2">{a.description}</div>
                    </div>
                  </div>
                </button>
              );
            })}
          </div>
        </div>

        {/* 输入模式 */}
        <div className="mb-6">
          <h2 className="text-sm font-semibold text-gray-400 mb-3 flex items-center gap-2">
            <Icons.Type className="w-4 h-4" />
            输入模式
          </h2>
          <div className="space-y-2">
            {INPUT_MODES.map((mode) => {
              const Icon = Icons[mode.icon] || Icons.Type;
              const isSelected = inputMode === mode.id;
              return (
                <button
                  key={mode.id}
                  onClick={() => setInputMode(mode.id)}
                  className={`w-full text-left p-3 rounded-lg transition-colors flex items-center gap-2 ${
                    isSelected
                      ? 'bg-primary-600 text-white'
                      : 'bg-gray-700 text-gray-300 hover:bg-gray-600'
                  }`}
                >
                  <Icon className="w-5 h-5" />
                  <span className="font-medium text-sm">{mode.name}</span>
                </button>
              );
            })}
          </div>
        </div>

        {/* Agent信息 */}
        <div className="bg-gray-700 rounded-lg p-4">
          <div className="flex items-start gap-3">
            <div className="w-10 h-10 bg-primary-600 rounded-lg flex items-center justify-center flex-shrink-0">
              <AgentIcon className="w-6 h-6 text-white" />
            </div>
            <div className="flex-1 min-w-0">
              <div className="font-semibold text-sm">{agent?.name}</div>
              <div className="text-xs text-gray-400 mt-1">{agent?.description}</div>
              <div className="mt-2">
                <div className="text-xs text-gray-500 mb-1">核心能力:</div>
                <div className="flex flex-wrap gap-1">
                  {agent?.skills.map((skill) => (
                    <span
                      key={skill}
                      className="text-xs bg-gray-600 text-gray-300 px-2 py-0.5 rounded"
                    >
                      {skill}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 系统状态 */}
      <div className="p-4 border-t border-gray-700">
        <div className="grid grid-cols-2 gap-3">
          <div className="bg-gray-700 rounded-lg p-3">
            <div className="text-xs text-gray-400">总消息数</div>
            <div className="text-xl font-bold mt-1">{messages.length}</div>
          </div>
          <div className="bg-gray-700 rounded-lg p-3">
            <div className="text-xs text-gray-400">当前Agent</div>
            <div className="text-xs font-semibold mt-1 line-clamp-2">{agent?.name}</div>
          </div>
        </div>
      </div>

      {/* 重置按钮 */}
      <div className="p-4 border-t border-gray-700">
        <button
          onClick={handleReset}
          className="w-full bg-red-600 hover:bg-red-700 text-white font-medium py-2 px-4 rounded-lg transition-colors flex items-center justify-center gap-2"
        >
          <Icons.RotateCcw className="w-4 h-4" />
          重置对话
        </button>
      </div>
    </div>
  );
}

export default Sidebar;
