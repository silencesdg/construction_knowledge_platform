/**
 * 头像组件
 * @module components/ui/Avatar
 * @version 1.0
 */

import React from 'react';
import { User, UserPlus } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface AvatarProps {
  /**
   * 头像图片地址
   */
  src?: string;

  /**
   * 头像形状
   * - circle: 圆形
   * - square: 方形
   */
  shape?: 'circle' | 'square';

  /**
   * 尺寸
   */
  size?: 'small' | 'default' | 'large' | number;

  /**
   * 自定义图标
   */
  icon?: React.ReactNode;

  /**
   * 自定义文本（当没有图片时显示）
   */
  text?: string;

  /**
   * 自定义文本颜色
   */
  textColor?: string;

  /**
   * 自定义背景色
   */
  backgroundColor?: string;

  /**
   * 是否可点击
   */
  clickable?: boolean;

  /**
   * 点击回调
   */
  onClick?: () => void;

  /**
   * 图片加载失败的回调
   */
  onError?: () => void;

  /**
   * 是否加载失败
   */
  loadError?: boolean;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;

  /**
   * 标签
   */
  alt?: string;
}

export const Avatar: React.FC<AvatarProps> = ({
  src,
  shape = 'circle',
  size = 'default',
  icon,
  text,
  textColor,
  backgroundColor,
  clickable = false,
  onClick,
  onError,
  loadError = false,
  className,
  style,
  alt = 'avatar',
}) => {
  const [error, setError] = React.useState(false);
  const shouldShowFallback = error || loadError || !src;

  // 尺寸样式
  const getSizeStyles = () => {
    const sizeMap = {
      small: 'w-8 h-8 text-sm',
      default: 'w-10 h-10 text-base',
      large: 'w-16 h-16 text-2xl',
    };

    if (typeof size === 'number') {
      return {
        width: `${size}px`,
        height: `${size}px`,
        fontSize: `${size * 0.4}px`,
      };
    }

    return sizeMap[size];
  };

  const sizeStyles = getSizeStyles();
  const sizeValue = typeof size === 'number' ? size : (size === 'small' ? 32 : size === 'large' ? 64 : 40);

  // 生成背景色（基于文本）
  const getBackgroundColor = () => {
    if (backgroundColor) return backgroundColor;

    if (text) {
      const colors = ['#f56c6c', '#e6a23c', '#5cb87a', '#1989fa', '#73767a'];
      let hash = 0;
      for (let i = 0; i < text.length; i++) {
        hash = text.charCodeAt(i) + ((hash << 5) - hash);
      }
      return colors[Math.abs(hash) % colors.length];
    }

    return '#c0c4cc';
  };

  // 处理图片加载错误
  const handleImageError = () => {
    setError(true);
    onError?.();
  };

  // 渲染内容
  const renderContent = () => {
    if (!shouldShowFallback) {
      return (
        <img
          src={src}
          alt={alt}
          className="w-full h-full object-cover"
          onError={handleImageError}
        />
      );
    }

    if (icon) {
      return <span className="flex items-center justify-center w-full h-full">{icon}</span>;
    }

    if (text) {
      return (
        <span
          className="flex items-center justify-center w-full h-full font-medium"
          style={{ color: textColor || '#ffffff' }}
        >
          {text.substring(0, 2)}
        </span>
      );
    }

    return (
      <User
        size={sizeValue * 0.5}
        style={{ color: '#8c8c8c' }}
      />
    );
  };

  return (
    <div
      className={cn(
        'inline-flex items-center justify-center overflow-hidden bg-gray-200',
        shape === 'circle' && 'rounded-full',
        shape === 'square' && 'rounded-md',
        clickable && 'cursor-pointer',
        clickable && 'hover:opacity-80',
        'transition-opacity',
        className
      )}
      style={{
        ...sizeStyles,
        backgroundColor: shouldShowFallback ? getBackgroundColor() : undefined,
        ...style,
      }}
      onClick={onClick}
    >
      {renderContent()}
    </div>
  );
};

/**
 * 头像组组件
 */
export interface AvatarGroupProps {
  /**
   * 头像列表
   */
  avatars: Array<{
    key: string | number;
    src?: string;
    text?: string;
    icon?: React.ReactNode;
  }>;

  /**
   * 最大显示数量
   */
  max?: number;

  /**
   * 超过时的样式
   * - collapsed: 折叠
   * - popover: 弹窗
   */
  maxStyle?: 'collapsed' | 'popover';

  /**
   * 头像形状
   */
  shape?: 'circle' | 'square';

  /**
   * 尺寸
   */
  size?: 'small' | 'default' | 'large';

  /**
   * 头像间距
   */
  gap?: number;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;
}

export const AvatarGroup: React.FC<AvatarGroupProps> = ({
  avatars,
  max,
  maxStyle = 'collapsed',
  shape = 'circle',
  size = 'default',
  gap = -8,
  className,
  style,
}) => {
  const displayAvatars = max ? avatars.slice(0, max) : avatars;
  const hiddenCount = max ? Math.max(0, avatars.length - max) : 0;

  return (
    <div className={cn('flex items-center', className)} style={style}>
      {displayAvatars.map((avatar, index) => (
        <div
          key={avatar.key}
          className={cn(
            'border-2 border-white',
            'transition-transform hover:scale-110 hover:z-10',
            'first:ml-0'
          )}
          style={{
            marginLeft: index > 0 ? `${gap}px` : 0,
          }}
        >
          <Avatar
            src={avatar.src}
            text={avatar.text}
            icon={avatar.icon}
            shape={shape}
            size={size}
          />
        </div>
      ))}

      {hiddenCount > 0 && maxStyle === 'collapsed' && (
        <div
          className={cn(
            'border-2 border-white',
            'transition-transform hover:scale-110'
          )}
          style={{ marginLeft: `${gap}px` }}
        >
          <Avatar
            text={`+${hiddenCount}`}
            shape={shape}
            size={size}
            backgroundColor="#c0c4cc"
          />
        </div>
      )}
    </div>
  );
};
