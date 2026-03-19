/**
 * 输入框组件 - 支持多种类型和验证
 * @module components/ui/Input
 * @version 1.0
 */

import React from 'react';
import { cn } from '@/lib/utils';

export interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {
  /**
   * 输入框类型
   * - text: 文本
   * - number: 数字
   * - email: 邮箱
   * - password: 密码
   * - date: 日期
   */
  type?: 'text' | 'number' | 'email' | 'password' | 'date';

  /**
   * 错误信息
   */
  error?: string;

  /**
   * 标签
   */
  label?: string;

  /**
   * 是否必填
   */
  required?: boolean;

  /**
   * 占位符
   */
  placeholder?: string;

  /**
   * 输入框值
   */
  value?: string | number;

  /**
   * 值变化回调
   */
  onChange?: (value: string) => void;
}

export const Input = React.forwardRef<HTMLInputElement, InputProps>(
  (
    {
      className,
      type = 'text',
      error,
      label,
      required,
      placeholder,
      value,
      onChange,
      disabled,
      ...props
    },
    ref
  ) => {
    const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
      const value = e.target.value;
      onChange?.(value);
    };

    return (
      <div className="space-y-2">
        {label && (
          <label className="text-sm font-medium">
            {label}
            {required && <span className="text-red-500 ml-1">*</span>}
          </label>
        )}
        <input
          ref={ref}
          type={type}
          placeholder={placeholder}
          value={value ?? ''}
          onChange={handleChange}
          disabled={disabled}
          className={cn(
            'flex h-10 w-full rounded-md border border-gray-300 bg-white px-3 py-2 text-sm placeholder:text-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:cursor-not-allowed disabled:opacity-50',
            error && 'border-red-500 focus:ring-red-500',
            className
          )}
          {...props}
        />
        {error && <p className="text-sm text-red-500">{error}</p>}
      </div>
    );
  }
);

Input.displayName = 'Input';
