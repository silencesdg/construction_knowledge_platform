/**
 * 评分组件
 * @module components/ui/Rate
 * @version 1.0
 */

import React from 'react';
import { Star, StarHalf } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface RateProps {
  /**
   * 当前评分
   */
  value?: number;

  /**
   * 默认评分
   */
  defaultValue?: number;

  /**
   * 最大评分
   */
  max?: number;

  /**
   * 是否允许半选
   */
  allowHalf?: boolean;

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 是否只读
   */
  readonly?: boolean;

  /**
   * 自定义颜色
   */
  color?: string;

  /**
   * 自定义空颜色
   */
  voidColor?: string;

  /**
   * 自定义半选颜色
   */
  halfColor?: string;

  /**
   * 图标大小
   */
  size?: number;

  /**
   * 显示分数文本
   */
  showScore?: boolean;

  /**
   * 分数文本位置
   */
  scoreTemplate?: string;

  /**
   * 是否允许清除
   */
  allowClear?: boolean;

  /**
   * 清除图标
   */
  clearIcon?: React.ReactNode;

  /**
   * 自定义图标
   */
  icon?: React.ReactNode;

  /**
   * 自定义空图标
   */
  voidIcon?: React.ReactNode;

  /**
   * 变化回调
   */
  onChange?: (value: number) => void;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 标签
   */
  label?: string;

  /**
   * 是否必填
   */
  required?: boolean;
}

export const Rate: React.FC<RateProps> = ({
  value: controlledValue,
  defaultValue = 0,
  max = 5,
  allowHalf = false,
  disabled = false,
  readonly = false,
  color = '#f7ba2a',
  voidColor = '#c6d1de',
  halfColor = '#f7ba2a',
  size = 20,
  showScore = false,
  scoreTemplate,
  allowClear = true,
  icon,
  voidIcon,
  onChange,
  className,
  label,
  required,
}) => {
  const [internalValue, setInternalValue] = React.useState(defaultValue);
  const [hoverValue, setHoverValue] = React.useState(0);

  // 受控组件逻辑
  const value = controlledValue !== undefined ? controlledValue : internalValue;

  // 处理鼠标进入
  const handleMouseEnter = (index: number, event: React.MouseEvent) => {
    if (disabled || readonly) return;

    if (allowHalf) {
      const rect = event.currentTarget.getBoundingClientRect();
      const half = event.clientX - rect.left < rect.width / 2;
      setHoverValue(index + (half ? 0.5 : 1));
    } else {
      setHoverValue(index + 1);
    }
  };

  // 处理鼠标离开
  const handleMouseLeave = () => {
    if (disabled || readonly) return;
    setHoverValue(0);
  };

  // 处理点击
  const handleClick = (index: number, event: React.MouseEvent) => {
    if (disabled || readonly) return;

    let newValue: number;

    if (allowHalf) {
      const rect = event.currentTarget.getBoundingClientRect();
      const half = event.clientX - rect.left < rect.width / 2;
      newValue = index + (half ? 0.5 : 1);
    } else {
      newValue = index + 1;
    }

    // 清除逻辑
    if (allowClear && newValue === value) {
      newValue = 0;
    }

    onChange?.(newValue);
    setInternalValue(newValue);
  };

  // 渲染星星
  const renderStar = (index: number) => {
    const currentValue = hoverValue || value;
    const starValue = index + 1;

    let type: 'full' | 'half' | 'empty';

    if (currentValue >= starValue) {
      type = 'full';
    } else if (allowHalf && currentValue >= starValue - 0.5) {
      type = 'half';
    } else {
      type = 'empty';
    }

    const defaultIcon = (
      <Star
        size={size}
        fill={type === 'full' ? color : 'none'}
        color={type === 'empty' ? voidColor : halfColor}
      />
    );

    const halfIcon = (
      <div className="relative" style={{ width: size, height: size }}>
        <Star
          size={size}
          fill="none"
          color={voidColor}
        />
        <svg
          width={size}
          height={size}
          viewBox="0 0 24 24"
          className="absolute top-0 left-0"
        >
          <defs>
            <clipPath id={`half-${index}`}>
              <rect x="0" y="0" width={size / 2} height={size} />
            </clipPath>
          </defs>
          <g clipPath={`url(#half-${index})`}>
            <path
              d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"
              fill={halfColor}
            />
          </g>
        </svg>
      </div>
    );

    return type === 'half' ? halfIcon : defaultIcon;
  };

  // 生成分数文本
  const getScoreText = () => {
    if (!showScore) return null;

    if (scoreTemplate) {
      return scoreTemplate.replace('{value}', String(value));
    }

    return value;
  };

  return (
    <div className={cn('flex items-center space-x-2', className)}>
      {label && (
        <label className="text-sm font-medium">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}

      <div className="flex items-center space-x-1">
        {Array.from({ length: max }).map((_, index) => (
          <div
            key={index}
            className={cn(
              'cursor-pointer transition-transform',
              disabled && 'cursor-not-allowed',
              readonly && 'cursor-default',
              !disabled && !readonly && 'hover:scale-110'
            )}
            style={{ width: size, height: size }}
            onMouseEnter={(e) => handleMouseEnter(index, e)}
            onMouseLeave={handleMouseLeave}
            onClick={(e) => handleClick(index, e)}
          >
            {renderStar(index)}
          </div>
        ))}
      </div>

      {showScore && (
        <span className="text-sm text-gray-600">
          {getScoreText()}
        </span>
      )}
    </div>
  );
};
