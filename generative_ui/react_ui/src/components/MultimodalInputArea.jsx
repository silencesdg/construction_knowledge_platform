import React, { useState } from 'react';
import useStore from '../store';
import { useChat } from '../hooks/useChat';
import { useDropzone } from 'react-dropzone';
import * as Icons from 'lucide-react';

function MultimodalInputArea() {
  const [input, setInput] = useState('');
  const [imagePreview, setImagePreview] = useState(null);
  const [docFile, setDocFile] = useState(null);

  const { sendMessage, isLoading } = useChat();
  const uploadedFiles = useStore((state) => state.uploadedFiles);
  const addFile = useStore((state) => state.addFile);
  const clearFiles = useStore((state) => state.clearFiles);

  const onImageDrop = (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        setImagePreview(e.target.result);
        addFile({
          id: Date.now(),
          name: file.name,
          type: file.type,
          size: file.size,
          url: e.target.result,
          category: 'image'
        });
      };
      reader.readAsDataURL(file);
    }
  };

  const { getRootProps: getImageRootProps, getInputProps: getImageInputProps, isDragActive: isImageDragActive } = useDropzone({
    onDrop: onImageDrop,
    accept: {
      'image/*': ['.jpg', '.jpeg', '.png', '.gif', '.webp']
    },
    maxFiles: 1
  });

  const onDocDrop = (acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setDocFile(file);
      addFile({
        id: Date.now(),
        name: file.name,
        type: file.type,
        size: file.size,
        category: 'document'
      });
    }
  };

  const { getRootProps: getDocRootProps, getInputProps: getDocInputProps, isDragActive: isDocDragActive } = useDropzone({
    onDrop: onDocDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/msword': ['.doc'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx']
    },
    maxFiles: 1
  });

  const handleSubmit = async (e) => {
    e.preventDefault();

    if ((!input.trim() && !imagePreview && !docFile) || isLoading) return;

    await sendMessage(input.trim());

    // 清空输入
    setInput('');
    setImagePreview(null);
    setDocFile(null);
    clearFiles();
  };

  return (
    <form onSubmit={handleSubmit} className="grid grid-cols-2 gap-4">
      {/* 图像上传 */}
      <div>
        <div className="text-sm font-medium text-gray-400 mb-2">图像上传</div>
        <div
          {...getImageRootProps()}
          className={`border-2 border-dashed rounded-lg p-4 transition-colors ${
            isImageDragActive
              ? 'border-primary-500 bg-primary-500/10'
              : 'border-gray-600 hover:border-gray-500'
          }`}
        >
          <input {...getImageInputProps()} />
          {imagePreview ? (
            <div className="space-y-2">
              <img
                src={imagePreview}
                alt="预览"
                className="max-h-32 mx-auto rounded"
              />
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  setImagePreview(null);
                }}
                className="w-full bg-red-600 hover:bg-red-700 text-white text-sm py-1.5 px-3 rounded transition-colors flex items-center justify-center gap-1"
              >
                <Icons.X className="w-3 h-3" />
                移除
              </button>
            </div>
          ) : (
            <div className="text-center text-gray-400 py-4">
              <Icons.Image className="w-8 h-8 mx-auto mb-2" />
              <p className="text-xs">拖放或点击上传</p>
            </div>
          )}
        </div>
      </div>

      {/* 文档上传 */}
      <div>
        <div className="text-sm font-medium text-gray-400 mb-2">文档上传</div>
        <div
          {...getDocRootProps()}
          className={`border-2 border-dashed rounded-lg p-4 transition-colors ${
            isDocDragActive
              ? 'border-primary-500 bg-primary-500/10'
              : 'border-gray-600 hover:border-gray-500'
          }`}
        >
          <input {...getDocInputProps()} />
          {docFile ? (
            <div className="space-y-2">
              <div className="flex items-center gap-2 text-gray-300">
                <Icons.FileText className="w-8 h-8 text-primary-400" />
                <div className="flex-1 min-w-0">
                  <div className="text-sm font-medium truncate">{docFile.name}</div>
                  <div className="text-xs text-gray-500">{(docFile.size / 1024).toFixed(1)} KB</div>
                </div>
              </div>
              <button
                type="button"
                onClick={(e) => {
                  e.stopPropagation();
                  setDocFile(null);
                }}
                className="w-full bg-red-600 hover:bg-red-700 text-white text-sm py-1.5 px-3 rounded transition-colors flex items-center justify-center gap-1"
              >
                <Icons.X className="w-3 h-3" />
                移除
              </button>
            </div>
          ) : (
            <div className="text-center text-gray-400 py-4">
              <Icons.FileText className="w-8 h-8 mx-auto mb-2" />
              <p className="text-xs">拖放或点击上传</p>
              <p className="text-xs text-gray-500">PDF, DOC, DOCX</p>
            </div>
          )}
        </div>
      </div>

      {/* 文本输入（跨两列） */}
      <div className="col-span-2">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="请输入您的问题...（例如：这张图纸中的结构是什么？需要注意什么？）"
          disabled={isLoading}
          className="w-full bg-gray-700 text-white rounded-lg px-4 py-3 resize-none focus:outline-none focus:ring-2 focus:ring-primary-500 disabled:opacity-50 disabled:cursor-not-allowed"
          rows={3}
        />
      </div>

      {/* 提交按钮（跨两列） */}
      <div className="col-span-2">
        <button
          type="submit"
          disabled={(!input.trim() && !imagePreview && !docFile) || isLoading}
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
      </div>
    </form>
  );
}

export default MultimodalInputArea;
