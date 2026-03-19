/**
 * 开关组件
 * @module components/ui/Switch
 * @version 1.0
 */

import React from 'react';
import { cn } from '@/lib/utils';

export interface SwitchProps {
  /**
   * 是否选中
   */
  checked?: boolean;

  /**
   * 默认值
   */
  defaultChecked?: boolean;

  /**
   * 尺寸
   */
  size?: 'small' | 'default' | 'large';

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 自定义宽度（px）
   */
  width?: number;

  /**
   * 开启时的文本
   */
  activeText?: string;

  /**
   * 关闭时的文本
   */
  inactiveText?: string;

  /**
   * 自定义激活颜色
   */
  activeColor?: string;

  /**
   * 自定义非激活颜色
   */
  inactiveColor?: string;

  /**
   * 自定义图标
   */
  activeIcon?: React.ReactNode;
  inactiveIcon?: React.ReactNode;

  /**
   * 加载状态
   */
  loading?: boolean;

  /**
   * 变化回调
   */
  onChange?: (checked: boolean) => void;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 标签
   */
  label?: string;

  /**
   * 标签位置
   */
  labelPosition?: 'left' | 'right';

  /**
   * 是否必填
   */
  required?: boolean;
}

export const Switch: React.FC<SwitchProps> = ({
  checked: controlledChecked,
  defaultChecked = false,
  size = 'default',
  disabled = false,
  width,
  activeText,
  inactiveText,
  activeColor = '#409eff',
  inactiveColor = '#dcdfe6',
  activeIcon,
  inactiveIcon,
  loading = false,
  onChange,
  className,
  label,
  labelPosition = 'right',
  required,
}) => {
  const [internalChecked, setInternalChecked] = React.useState(defaultChecked);

  // 受控组件逻辑
  const checked = controlledChecked !== undefined ? controlledChecked : internalChecked;

  // 处理点击
  const handleClick = () => {
    if (disabled || loading) return;

    const newChecked = !checked;
    onChange?.(newChecked);
    setInternalChecked(newChecked);
  };

  // 尺寸样式
  const sizeStyles = {
    small: { width: width || 30, height: 18, circleSize: 14, fontSize: 'text-xs' },
    default: { width: width || 40, height: 22, circleSize: 16, fontSize: 'text-sm' },
    large: { width: width || 50, height: 28, circleSize: 20, fontSize: 'text-base' },
  };

  const currentSize = sizeStyles[size];

  return (
    <div className={cn('flex items-center', className)}>
      {label && labelPosition === 'left' && (
        <label className="text-sm font-medium mr-2">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}

      <div
        className={cn(
          'relative rounded-full cursor-pointer transition-all duration-300 flex items-center',
          disabled && 'cursor-not-allowed opacity-60',
          checked ? 'bg-[#409eff]' : 'bg-[#dcdfe6]'
        )}
        style={{
          width: currentSize.width,
          height: currentSize.height,
          backgroundColor: checked ? activeColor : inactiveColor,
        }}
        onClick={handleClick}
      >
        {/* 圆形按钮 */}
        <div
          className={cn(
            'absolute rounded-full bg-white shadow-sm transition-all duration-300 flex items-center justify-center',
            loading && 'animate-spin'
          )}
          style={{
            width: currentSize.circleSize,
            height: currentSize.circleSize,
            left: checked ? currentSize.width - currentSize.circleSize - 2 : 2,
          }}
        >
          {loading ? (
            <svg
              className="w-3 h-3 text-gray-400"
              fill="none"
              viewBox="0 0 24 24"
            >
              <circle
                className="opacity-25"
                cx="12"
                cy="12"
                r="10"
                stroke="currentColor"
                strokeWidth="4"
              />
              <path
                className="opacity-75"
                fill="currentColor"
                d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
              />
            </svg>
          ) : checked && activeIcon ? (
            activeIcon
          ) : !checked && inactiveIcon ? (
            inactiveIcon
          ) : null}
        </div>

        {/* 文本 */}
        {(activeText || inactiveText) && (
          <span
            className={cn(
              'absolute text-white transition-opacity duration-300',
              checked ? 'opacity-100' : 'opacity-0',
              currentSize.fontSize
            )}
            style={{ left: 8 }}
          >
            {activeText}
          </span>
          <span
            className={cn(
              'absolute text-white transition-opacity duration-300',
              !checked ? 'opacity-100' : 'opacity-0',
              currentSize.fontSize
            )}
            style={{ right: 8 }}
          >
            {inactiveText}
          </span>
        )}
      </div>

      {label && labelPosition === 'right' && (
        <label className="text-sm font-medium ml-2">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}
    </div>
  );
};
