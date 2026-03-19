import React, { useRef, useState } from 'react';
import useStore from '../store';
import { useChat } from '../hooks/useChat';
import * as Icons from 'lucide-react';

function TextInputArea() {
  const [input, setInput] = useState('');
  const textareaRef = useRef(null);

  const { sendMessage, isLoading } = useChat();

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!input.trim() || isLoading) return;

    await sendMessage(input.trim());

    // 清空输入
    setInput('');

    // 重置textarea高度
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const autoResize = () => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 200)}px`;
    }
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-3">
      <textarea
        ref={textareaRef}
        value={input}
        onChange={(e) => {
          setInput(e.target.value);
          autoResize();
        }}
        onKeyDown={handleKeyDown}
        placeholder="请输入您的问题...（按 Enter 发送，Shift + Enter 换行）"
        disabled={isLoading}
        className="flex-1 bg-gray-700 text-white rounded-lg px-4 py-3 resize-none focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
        style={{ minHeight: '100px', maxHeight: '200px' }}
        rows={1}
      />
      <button
        type="submit"
        disabled={!input.trim() || isLoading}
        className="bg-primary-600 hover:bg-primary-700 disabled:bg-gray-600 disabled:cursor-not-allowed text-white font-medium px-6 py-3 rounded-lg transition-colors flex items-center gap-2 self-end"
      >
        {isLoading ? (
          <>
            <Icons.Loader2 className="w-5 h-5 animate-spin" />
            发送中
          </>
        ) : (
          <>
            <Icons.Send className="w-5 h-5" />
            发送
          </>
        )}
      </button>
    </form>
  );
}

export default TextInputArea;
