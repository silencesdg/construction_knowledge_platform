import React from 'react';
import Sidebar from './Sidebar';
import ChatArea from './ChatArea';
import useStore from '../store';

function Layout() {
  return (
    <div className="flex h-screen w-full bg-gray-900 text-white">
      {/* 侧边栏 */}
      <div className="w-80 bg-gray-800 border-r border-gray-700 flex-shrink-0">
        <Sidebar />
      </div>

      {/* 主内容区域 */}
      <div className="flex-1 flex flex-col overflow-hidden">
        <ChatArea />
      </div>
    </div>
  );
}

export default Layout;
