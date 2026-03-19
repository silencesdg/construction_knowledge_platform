import React, { useState } from 'react';
import useStore from '../store';
import { useChat } from '../hooks/useChat';
import { useDropzone } from 'react-dropzone';
import * as Icons from 'lucide-react';

function ImageInputArea() {
  const [input, setInput] = useState('');
  const [preview, setPreview] = useState(null);

  const { sendMessage, isLoading } = useChat();
  const uploadedFiles = useStore((state) => state.uploadedFiles);
  const addFile = useStore((state) => state.addFile);
  const clearFiles = useStore((state) => state.clearFiles);

  const onDrop = (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        setPreview(e.target.result);
        addFile({
          id: Date.now(),
          name: file.name,
          type: file.type,
          size: file.size,
          url: e.target.result
        });
      };
      reader.readAsDataURL(file);
    }
  };

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpg', '.jpeg', '.png', '.gif', '.webp']
    },
    maxFiles: 1
  });

  const handleSubmit = async (e) => {
    e.preventDefault();

    if ((!input.trim() && !preview) || isLoading) return;

    await sendMessage(input.trim());

    // 清空输入
    setInput('');
    setPreview(null);
    clearFiles();
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      {/* 图像上传区域 */}
      <div
        {...getRootProps()}
        className={`border-2 border-dashed rounded-lg p-6 transition-colors ${
          isDragActive
            ? 'border-primary-500 bg-primary-500/10'
            : 'border-gray-600 hover:border-gray-500'
        }`}
      >
        <input {...getInputProps()} />
        {preview ? (
          <div className="space-y-3">
            <img
              src={preview}
              alt="预览"
              className="max-h-48 mx-auto rounded-lg"
            />
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                setPreview(null);
                clearFiles();
              }}
              className="w-full bg-red-600 hover:bg-red-700 text-white py-2 px-4 rounded transition-colors flex items-center justify-center gap-2"
            >
              <Icons.X className="w-4 h-4" />
              移除图像
            </button>
          </div>
        ) : (
          <div className="text-center text-gray-400">
            <Icons.Image className="w-12 h-12 mx-auto mb-3" />
            <p className="mb-2">拖放图像到此处，或点击选择</p>
            <p className="text-sm">支持 JPG, PNG, GIF, WebP</p>
          </div>
        )}
      </div>

      {/* 文本输入 */}
      <textarea
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="请描述您的问题...（例如：这张图纸中的结构是什么？）"
        disabled={isLoading}
        className="w-full bg-gray-700 text-white rounded-lg px-4 py-3 resize-none focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
        rows={3}
      />

      {/* 提交按钮 */}
      <button
        type="submit"
        disabled={(!input.trim() && !preview) || isLoading}
        className="w-full bg-primary-600 hover:bg-primary-700 disabled:bg-gray-600 disabled:cursor-not-allowed text-white font-medium py-3 px-6 rounded-lg transition-colors flex items-center justify-center gap-2"
      >
        {isLoading ? (
          <>
            <Icons.Loader2 className="w-5 h-5 animate-spin" />
            处理中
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

export default ImageInputArea;
