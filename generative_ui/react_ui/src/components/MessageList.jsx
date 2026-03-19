import React from 'react';
import useStore, { AGENTS } from '../store';
import * as Icons from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

function MessageList() {
  const messages = useStore((state) => state.messages);

  if (messages.length === 0) {
    return (
      <div className="text-center py-12">
        <Icons.MessageSquare className="w-16 h-16 text-gray-600 mx-auto mb-4" />
        <h3 className="text-lg font-semibold text-gray-400 mb-2">开始对话</h3>
        <p className="text-gray-500">选择一个Agent并输入您的问题</p>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {messages.map((message) => {
        const isUser = message.role === 'user';
        const agent = AGENTS.find(a => a.id === message.agentId);
        const AgentIcon = agent ? Icons[agent.icon] : Icons.Bot;

        return (
          <div
            key={message.id}
            className={`flex gap-4 ${isUser ? 'flex-row-reverse' : ''}`}
          >
            {/* 头像 */}
            <div
              className={`w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 ${
                isUser ? 'bg-primary-600' : 'bg-gray-700'
              }`}
            >
              {isUser ? (
                <Icons.User className="w-6 h-6 text-white" />
              ) : (
                <AgentIcon className="w-6 h-6 text-white" />
              )}
            </div>

            {/* 消息内容 */}
            <div
              className={`flex-1 max-w-3xl ${
                isUser ? 'text-right' : 'text-left'
              }`}
            >
              <div
                className={`inline-block p-4 rounded-lg ${
                  isUser
                    ? 'bg-primary-600 text-white'
                    : 'bg-gray-700 text-gray-100'
                }`}
              >
                {isUser ? (
                  <div className="message-content whitespace-pre-wrap">
                    {message.content}
                  </div>
                ) : (
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    className="message-content prose prose-invert prose-sm max-w-none"
                    components={{
                      // 自定义组件渲染
                      a: ({ node, ...props }) => (
                        <a
                          className="text-primary-400 hover:text-primary-300 underline"
                          target="_blank"
                          rel="noopener noreferrer"
                          {...props}
                        />
                      ),
                      strong: ({ node, ...props }) => (
                        <strong className="font-semibold" {...props} />
                      )
                    }}
                  >
                    {message.content}
                  </ReactMarkdown>
                )}
              </div>

              {/* 元数据 */}
              {message.metadata && (
                <div
                  className={`mt-2 text-xs ${
                    isUser ? 'text-gray-400' : 'text-gray-500'
                  }`}
                >
                  {agent && (
                    <span className="font-medium">{agent.name}</span>
                  )}
                  {message.timestamp && (
                    <>
                      <span className="mx-2">•</span>
                      <span>{message.timestamp}</span>
                    </>
                  )}
                  {message.inputMode && (
                    <>
                      <span className="mx-2">•</span>
                      <span>{message.inputMode}</span>
                    </>
                  )}
                </div>
              )}

              {/* 扩展的元数据 */}
              {message.showDetails && message.metadata && (
                <div className="mt-2">
                  <details className="bg-gray-800 rounded-lg p-3 text-left">
                    <summary className="cursor-pointer text-sm font-medium text-gray-400 hover:text-gray-300">
                      详细信息
                    </summary>
                    <pre className="mt-2 text-xs text-gray-500 overflow-x-auto">
                      {JSON.stringify(message.metadata, null, 2)}
                    </pre>
                  </details>
                </div>
              )}
            </div>

            {/* 操作按钮 */}
            {message.role === 'assistant' && (
              <div className="flex items-start gap-2">
                <button
                  onClick={() => {
                    // TODO: 显示/隐藏详细信息
                  }}
                  className="p-1.5 hover:bg-gray-700 rounded transition-colors"
                  title="查看详细信息"
                >
                  <Icons.Info className="w-4 h-4 text-gray-400" />
                </button>
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}

export default MessageList;
