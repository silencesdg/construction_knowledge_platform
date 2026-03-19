/**
 * 按钮组件 - 支持加载状态和多种样式
 * @module components/ui/Button
 * @version 1.0
 */

import React from 'react';
import { Loader2 } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  /**
   * 按钮样式变体
   * - default: 默认样式（蓝色）
   * - destructive: 危险样式（红色）
   * - outline: 轮廓样式
   * - ghost: 幽灵样式
   * - link: 链接样式
   */
  variant?: 'default' | 'destructive' | 'outline' | 'ghost' | 'link';

  /**
   * 按钮尺寸
   * - default: 默认尺寸
   * - sm: 小尺寸
   * - lg: 大尺寸
   * - icon: 图标尺寸
   */
  size?: 'default' | 'sm' | 'lg' | 'icon';

  /**
   * 是否显示加载状态
   */
  loading?: boolean;

  /**
   * 按钮内容
   */
  children: React.ReactNode;
}

export const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
  (
    {
      className,
      variant = 'default',
      size = 'default',
      loading = false,
      disabled,
      children,
      ...props
    },
    ref
  ) => {
    const baseStyles = 'inline-flex items-center justify-center rounded-md font-medium transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50';

    const variantStyles = {
      default: 'bg-blue-600 text-white hover:bg-blue-700',
      destructive: 'bg-red-600 text-white hover:bg-red-700',
      outline: 'border border-gray-300 bg-transparent hover:bg-gray-100',
      ghost: 'hover:bg-gray-100',
      link: 'text-blue-600 underline-offset-4 hover:underline',
    };

    const sizeStyles = {
      default: 'h-10 px-4 py-2',
      sm: 'h-9 rounded-md px-3',
      lg: 'h-11 rounded-md px-8',
      icon: 'h-10 w-10',
    };

    return (
      <button
        ref={ref}
        className={cn(
          baseStyles,
          variantStyles[variant],
          sizeStyles[size],
          className
        )}
        disabled={disabled || loading}
        {...props}
      >
        {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
        {children}
      </button>
    );
  }
);

Button.displayName = 'Button';
