/**
 * 分割线组件
 * @module components/ui/Divider
 * @version 1.0
 */

import React from 'react';
import { cn } from '@/lib/utils';

export interface DividerProps {
  /**
   * 方向
   * - horizontal: 水平
   * - vertical: 垂直
   */
  direction?: 'horizontal' | 'vertical';

  /**
   * 是否有文本
   */
  children?: React.ReactNode;

  /**
   * 文本位置
   * - left: 左对齐
   * - center: 居中对齐
   * - right: 右对齐
   */
  textAlign?: 'left' | 'center' | 'right';

  /**
   * 是否为虚线
   */
  dashed?: boolean;

  /**
   * 自定义边框样式
   */
  borderStyle?: React.CSSProperties['borderStyle'];

  /**
   * 自定义颜色
   */
  borderColor?: string;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;

  /**
   * 内容包裹器的自定义样式类名
   */
  contentClassName?: string;
}

export const Divider: React.FC<DividerProps> = ({
  direction = 'horizontal',
  children,
  textAlign = 'center',
  dashed = false,
  borderStyle,
  borderColor,
  className,
  style,
  contentClassName,
}) => {
  const hasContent = children !== undefined && children !== null;

  // 基础样式
  const baseStyles = {
    horizontal: 'w-full border-t',
    vertical: 'h-full border-l',
  };

  // 内容包裹器样式
  const contentWrapperStyles = {
    left: 'left-0',
    center: 'left-1/2 transform -translate-x-1/2',
    right: 'right-0',
  };

  return (
    <div
      className={cn(
        'relative',
        baseStyles[direction],
        dashed && 'border-dashed',
        className
      )}
      style={{
        borderStyle: borderStyle || (dashed ? 'dashed' : 'solid'),
        borderColor: borderColor || '#e5e7eb',
        ...style,
      }}
    >
      {hasContent && (
        <span
          className={cn(
            'absolute bg-white px-3 text-sm text-gray-500',
            contentWrapperStyles[textAlign],
            direction === 'horizontal' && 'top-1/2 transform -translate-y-1/2',
            direction === 'vertical' && 'left-1/2 top-1/2 transform -translate-x-1/2 -translate-y-1/2 whitespace-nowrap',
            contentClassName
          )}
        >
          {children}
        </span>
      )}
    </div>
  );
};
