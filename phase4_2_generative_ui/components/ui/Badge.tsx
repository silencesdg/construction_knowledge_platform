/**
 * 徽标组件
 * @module components/ui/Badge
 * @version 1.0
 */

import React from 'react';
import { cn } from '@/lib/utils';

export interface BadgeProps {
  /**
   * 徽标内容
   */
  value?: string | number;

  /**
   * 最大值（超过显示 max+）
   */
  max?: number;

  /**
   * 是否为圆点
   */
  isDot?: boolean;

  /**
   * 是否隐藏徽标
   */
  hidden?: boolean;

  /**
   * 徽标位置
   */
  position?: 'top-right' | 'top-left' | 'bottom-right' | 'bottom-left';

  /**
   * 类型
   * - success: 成功
   * - info: 信息
   * - warning: 警告
   * - danger: 危险
   * - primary: 主要
   */
  type?: 'success' | 'info' | 'warning' | 'danger' | 'primary';

  /**
   * 自定义颜色
   */
  color?: string;

  /**
   * 自定义背景色
   */
  backgroundColor?: string;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;

  /**
   * 包裹的内容
   */
  children?: React.ReactNode;
}

export const Badge: React.FC<BadgeProps> = ({
  value,
  max = 99,
  isDot = false,
  hidden = false,
  position = 'top-right',
  type = 'danger',
  color,
  backgroundColor,
  className,
  style,
  children,
}) => {
  // 类型颜色映射
  const typeColors = {
    success: '#67c23a',
    info: '#909399',
    warning: '#e6a23c',
    danger: '#f56c6c',
    primary: '#409eff',
  };

  const currentColor = color || backgroundColor || typeColors[type];

  // 计算显示值
  const getDisplayValue = () => {
    if (isDot) return null;
    if (value === undefined || value === null || value === 0) return null;
    if (typeof value === 'number' && value > max) return `${max}+`;
    return String(value);
  };

  const displayValue = getDisplayValue();

  // 如果隐藏且没有内容，不渲染
  if (hidden && !children) return null;

  // 位置样式
  const positionStyles = {
    'top-right': '-top-1 -right-1',
    'top-left': '-top-1 -left-1',
    'bottom-right': '-bottom-1 -right-1',
    'bottom-left': '-bottom-1 -left-1',
  };

  // 没有包裹内容时，显示为独立徽标
  if (!children) {
    return (
      <span
        className={cn(
          'inline-flex items-center justify-center text-white text-xs font-semibold rounded',
          isDot ? 'w-2 h-2' : 'px-2 py-0.5 min-w-[20px]',
          className
        )}
        style={{
          backgroundColor: currentColor,
          color: isDot ? currentColor : '#ffffff',
          ...style,
        }}
      >
        {isDot ? null : displayValue}
      </span>
    );
  }

  // 有包裹内容时，显示为徽标包裹器
  return (
    <div className={cn('relative inline-block', className)} style={style}>
      {children}

      {displayValue !== null && (
        <sup
          className={cn(
            'absolute transform -translate-x-1/2 -translate-y-1/2',
            'inline-flex items-center justify-center text-white text-xs font-bold rounded-full',
            'z-10',
            positionStyles[position]
          )}
          style={{
            backgroundColor: currentColor,
            minWidth: isDot ? '8px' : '20px',
            height: isDot ? '8px' : '20px',
            fontSize: isDot ? '0' : '12px',
            lineHeight: isDot ? '0' : '20px',
          }}
        >
          {isDot ? null : displayValue}
        </sup>
      )}
    </div>
  );
};
