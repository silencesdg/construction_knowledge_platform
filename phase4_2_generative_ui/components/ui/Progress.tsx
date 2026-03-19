/**
 * 进度条组件
 * @module components/ui/Progress
 * @version 1.0
 */

import React from 'react';
import { cn } from '@/lib/utils';

export interface ProgressProps {
  /**
   * 百分比（0-100）
   */
  percentage?: number;

  /**
   * 类型
   * - line: 线性进度条
   * - circle: 环形进度条
   * - dashboard: 仪表盘
   */
  type?: 'line' | 'circle' | 'dashboard';

  /**
   * 进度条宽度（px）
   */
  strokeWidth?: number;

  /**
   * 线性进度条高度（px）
   */
  strokeLinecap?: 'round' | 'butt' | 'square';

  /**
   * 文字位置
   * - left: 左侧
   * - right: 右侧
   * - inside: 内部
   */
  textInside?: boolean;

  /**
   * 进度条状态
   */
  status?: 'success' | 'exception' | 'warning';

  /**
   * 是否有动画
   */
  isAnimation?: boolean;

  /**
   * 是否显示文字
   */
  showText?: boolean;

  /**
   * 自定义颜色
   */
  color?: string | string[];

  /**
   * 自定义文字格式
   */
  format?: (percentage: number) => string;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;

  /**
   * 环形进度条直径
   */
  width?: number;

  /**
   * 标签
   */
  label?: string;

  /**
   * 是否必填
   */
  required?: boolean;
}

export const Progress: React.FC<ProgressProps> = ({
  percentage = 0,
  type = 'line',
  strokeWidth = 6,
  strokeLinecap = 'round',
  textInside = false,
  status,
  isAnimation = true,
  showText = true,
  color,
  format,
  className,
  style,
  width = 126,
  label,
  required,
}) => {
  // 状态颜色
  const getStatusColor = () => {
    switch (status) {
      case 'success':
        return '#67c23a';
      case 'exception':
        return '#f56c6c';
      case 'warning':
        return '#e6a23c';
      default:
        return '#409eff';
    }
  };

  const defaultColor = getStatusColor();
  const progressColor = color || defaultColor;

  // 计算圆形进度
  const getCirclePath = () => {
    const radius = (width - strokeWidth) / 2;
    const circumference = 2 * Math.PI * radius;
    const offset = circumference - (percentage / 100) * circumference;

    return { radius, circumference, offset };
  };

  // 渲染进度条文字
  const renderText = () => {
    if (!showText) return null;

    const text = format ? format(percentage) : `${percentage}%`;

    return text;
  };

  // 渲染状态图标
  const renderStatusIcon = () => {
    if (!status) return null;

    switch (status) {
      case 'success':
        return <span className="ml-2">✓</span>;
      case 'exception':
        return <span className="ml-2">✕</span>;
      case 'warning':
        return <span className="ml-2">!</span>;
      default:
        return null;
    }
  };

  // 渲染线性进度条
  const renderLineProgress = () => {
    return (
      <div
        className={cn(
          'relative',
          textInside && 'h-6'
        )}
      >
        <div
          className={cn(
            'h-2 bg-gray-200 rounded-full overflow-hidden',
            textInside && 'h-6'
          )}
        >
          <div
            className={cn(
              'h-full transition-all duration-300 ease-in-out',
              isAnimation && 'animate-progress',
              strokeLinecap === 'round' && 'rounded-r-full',
              strokeLinecap === 'square' && 'rounded-none',
              strokeLinecap === 'butt' && 'rounded-none'
            )}
            style={{
              width: `${Math.min(100, Math.max(0, percentage))}%`,
              backgroundColor: Array.isArray(progressColor)
                ? progressColor[0]
                : progressColor,
            }}
          />
        </div>

        {textInside ? (
          <div className="absolute top-0 left-0 h-full flex items-center px-2">
            <span className="text-xs text-white font-medium">
              {renderText()}
            </span>
          </div>
        ) : (
          showText && (
            <div className="flex items-center mt-1">
              <span className="text-sm text-gray-600">
                {renderText()}
              </span>
              {renderStatusIcon()}
            </div>
          )
        )}
      </div>
    );
  };

  // 渲染圆形进度条
  const renderCircleProgress = () => {
    const { radius, circumference, offset } = getCirclePath();
    const isDashboard = type === 'dashboard';

    return (
      <div className="relative inline-block" style={{ width, height: width }}>
        <svg
          width={width}
          height={width}
          viewBox={`0 0 ${width} ${width}`}
          className="transform -rotate-90"
        >
          {/* 背景圆 */}
          <circle
            cx={width / 2}
            cy={width / 2}
            r={radius}
            fill="none"
            stroke="#e5e7eb"
            strokeWidth={strokeWidth}
          />

          {/* 进度圆 */}
          <circle
            cx={width / 2}
            cy={width / 2}
            r={radius}
            fill="none"
            stroke={progressColor as string}
            strokeWidth={strokeWidth}
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            strokeLinecap={strokeLinecap === 'round' ? 'round' : 'butt'}
            className={cn(
              'transition-all duration-300 ease-in-out',
              isAnimation && 'animate-circle-progress'
            )}
            strokeDashoffset={isDashboard ? offset + circumference / 4 : offset}
          />
        </svg>

        {showText && (
          <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 text-center">
            <span className="text-lg font-semibold" style={{ color: progressColor as string }}>
              {renderText()}
            </span>
            {renderStatusIcon()}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className={cn('space-y-2', className)} style={style}>
      {label && type === 'line' && (
        <label className="text-sm font-medium">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}

      {type === 'line' ? renderLineProgress() : renderCircleProgress()}
    </div>
  );
};
