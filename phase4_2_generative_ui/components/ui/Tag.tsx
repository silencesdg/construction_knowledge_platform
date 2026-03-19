/**
 * 标签组件
 * @module components/ui/Tag
 * @version 1.0
 */

import React from 'react';
import { X } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface TagProps {
  /**
   * 标签内容
   */
  children: React.ReactNode;

  /**
   * 类型
   * - success: 成功
   * - info: 信息
   * - warning: 警告
   * - danger: 危险
   */
  type?: 'success' | 'info' | 'warning' | 'danger' | 'default';

  /**
   * 尺寸
   * - small: 小
   * - medium: 中
   * - large: 大
   */
  size?: 'small' | 'medium' | 'large';

  /**
   * 效果
   * - plain: 素淡
   * - light: 浅色
   * - dark: 深色
   */
  effect?: 'plain' | 'light' | 'dark';

  /**
   * 是否可关闭
   */
  closable?: boolean;

  /**
   * 圆角
   */
  round?: boolean;

  /**
   * 自定义颜色
   */
  color?: string;

  /**
   * 自定义背景色
   */
  backgroundColor?: string;

  /**
   * 自定义边框色
   */
  borderColor?: string;

  /**
   * 关闭回调
   */
  onClose?: () => void;

  /**
   * 点击回调
   */
  onClick?: () => void;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;
}

export const Tag: React.FC<TagProps> = ({
  children,
  type = 'default',
  size = 'medium',
  effect = 'light',
  closable = false,
  round = false,
  color,
  backgroundColor,
  borderColor,
  onClose,
  onClick,
  className,
  style,
}) => {
  // 类型颜色映射
  const typeColors = {
    success: {
      color: '#67c23a',
      backgroundColor: effect === 'plain' ? '#f0f9eb' : '#67c23a',
      borderColor: effect === 'plain' ? '#e1f3d8' : '#67c23a',
    },
    info: {
      color: '#909399',
      backgroundColor: effect === 'plain' ? '#f4f4f5' : '#909399',
      borderColor: effect === 'plain' ? '#e9e9eb' : '#909399',
    },
    warning: {
      color: '#e6a23c',
      backgroundColor: effect === 'plain' ? '#fdf6ec' : '#e6a23c',
      borderColor: effect === 'plain' ? '#faecd8' : '#e6a23c',
    },
    danger: {
      color: '#f56c6c',
      backgroundColor: effect === 'plain' ? '#fef0f0' : '#f56c6c',
      borderColor: effect === 'plain' ? '#fde2e2' : '#f56c6c',
    },
    default: {
      color: '#409eff',
      backgroundColor: effect === 'plain' ? '#ecf5ff' : '#409eff',
      borderColor: effect === 'plain' ? '#d9ecff' : '#409eff',
    },
  };

  const currentColor = typeColors[type];
  const hasCustomColor = color || backgroundColor || borderColor;

  // 尺寸样式
  const sizeStyles = {
    small: 'px-2 py-0.5 text-xs',
    medium: 'px-3 py-1 text-sm',
    large: 'px-4 py-1.5 text-base',
  };

  // 效果样式
  const effectStyles = {
    plain: 'bg-transparent',
    light: '',
    dark: 'opacity-80',
  };

  return (
    <span
      className={cn(
        'inline-flex items-center gap-1.5 border transition-colors',
        sizeStyles[size],
        effectStyles[effect],
        round && 'rounded-full',
        !round && 'rounded-md',
        hasCustomColor ? 'cursor-default' : 'cursor-pointer',
        className
      )}
      style={{
        color: hasCustomColor ? color : (effect === 'plain' ? currentColor.color : '#ffffff'),
        backgroundColor: hasCustomColor ? backgroundColor : (effect === 'plain' ? 'transparent' : currentColor.backgroundColor),
        borderColor: hasCustomColor ? borderColor : (effect === 'plain' ? currentColor.borderColor : 'transparent'),
        ...style,
      }}
      onClick={onClick}
    >
      {children}
      {closable && (
        <X
          className="w-3 h-3 cursor-pointer hover:opacity-80"
          onClick={(e) => {
            e.stopPropagation();
            onClose?.();
          }}
        />
      )}
    </span>
  );
};

/**
 * 标签组组件
 */
export interface TagGroupProps {
  /**
   * 标签列表
   */
  tags: Array<{
    key: string | number;
    label: string;
    type?: 'success' | 'info' | 'warning' | 'danger' | 'default';
  }>;

  /**
   * 是否可关闭
   */
  closable?: boolean;

  /**
   * 关闭回调
   */
  onClose?: (key: string | number) => void;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;
}

export const TagGroup: React.FC<TagGroupProps> = ({
  tags,
  closable = false,
  onClose,
  className,
  style,
}) => {
  return (
    <div className={cn('flex flex-wrap gap-2', className)} style={style}>
      {tags.map((tag) => (
        <Tag
          key={tag.key}
          type={tag.type}
          closable={closable}
          onClose={() => onClose?.(tag.key)}
        >
          {tag.label}
        </Tag>
      ))}
    </div>
  );
};
