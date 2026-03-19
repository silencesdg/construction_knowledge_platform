import React, { useRef, useEffect } from 'react';
import useStore, { AGENTS, INPUT_MODES } from '../store';
import * as Icons from 'lucide-react';
import MessageList from './MessageList';
import TextInputArea from './TextInputArea';
import ImageInputArea from './ImageInputArea';
import MultimodalInputArea from './MultimodalInputArea';

function ChatArea() {
  const selectedAgent = useStore((state) => state.selectedAgent);
  const inputMode = useStore((state) => state.inputMode);
  const messages = useStore((state) => state.messages);
  const messagesEndRef = useRef(null);

  const agent = AGENTS.find(a => a.id === selectedAgent);

  // 自动滚动到最新消息
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // 根据输入模式显示不同的输入区域
  const renderInputArea = () => {
    switch (inputMode) {
      case 'image':
        return <ImageInputArea />;
      case 'multimodal':
        return <MultimodalInputArea />;
      default:
        return <TextInputArea />;
    }
  };

  return (
    <div className="flex flex-col h-full">
      {/* 头部 */}
      <div className="h-16 bg-gray-800 border-b border-gray-700 flex items-center px-6 flex-shrink-0">
        <h2 className="text-xl font-bold">{agent?.name}</h2>
        <p className="text-sm text-gray-400 ml-3">{agent?.description}</p>
      </div>

      {/* 消息列表 */}
      <div className="flex-1 overflow-y-auto p-6">
        <div className="max-w-4xl mx-auto">
          <MessageList />
          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* 输入区域 */}
      <div className="bg-gray-800 border-t border-gray-700 p-6 flex-shrink-0">
        <div className="max-w-4xl mx-auto">
          {renderInputArea()}
        </div>
      </div>
    </div>
  );
}

export default ChatArea;
