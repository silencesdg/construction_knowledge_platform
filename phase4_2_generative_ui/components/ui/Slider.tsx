/**
 * 滑块组件
 * @module components/ui/Slider
 * @version 1.0
 */

import React, { useState, useRef } from 'react';
import { cn } from '@/lib/utils';

export interface SliderProps {
  /**
   * 当前值
   */
  value?: number;

  /**
   * 默认值
   */
  defaultValue?: number;

  /**
   * 最小值
   */
  min?: number;

  /**
   * 最大值
   */
  max?: number;

  /**
   * 步长
   */
  step?: number;

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 是否显示输入框
   */
  showInput?: boolean;

  /**
   * 是否显示输入框控制按钮
   */
  showInputControls?: boolean;

  /**
   * 是否显示提示
   */
  showTooltip?: boolean;

  /**
   * 范围显示
   */
  range?: boolean;

  /**
   * 是否垂直
   */
  vertical?: boolean;

  /**
   * 滑块高度（垂直模式）
   */
  height?: number;

  /**
   * 标签位置
   */
  marks?: Record<number, string>;

  /**
   * 变化回调
   */
  onChange?: (value: number) => void;

  /**
   * 拖动结束回调
   */
  onChangeEnd?: (value: number) => void;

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
  label?: string;

  /**
   * 是否必填
   */
  required?: boolean;
}

export const Slider: React.FC<SliderProps> = ({
  value: controlledValue,
  defaultValue = 0,
  min = 0,
  max = 100,
  step = 1,
  disabled = false,
  showInput = false,
  showTooltip = true,
  vertical = false,
  marks,
  onChange,
  onChangeEnd,
  className,
  style,
  label,
  required,
}) => {
  const [internalValue, setInternalValue] = useState(defaultValue);
  const [isDragging, setIsDragging] = useState(false);
  const [showTooltipPopup, setShowTooltipPopup] = useState(false);
  const sliderRef = useRef<HTMLDivElement>(null);

  // 受控组件逻辑
  const value = controlledValue !== undefined ? controlledValue : internalValue;

  // 计算滑块位置
  const calculatePosition = (val: number) => {
    const percentage = ((val - min) / (max - min)) * 100;
    return Math.max(0, Math.min(100, percentage));
  };

  // 处理滑块点击
  const handleSliderClick = (e: React.MouseEvent<HTMLDivElement>) => {
    if (disabled) return;

    const rect = sliderRef.current?.getBoundingClientRect();
    if (!rect) return;

    let newValue: number;

    if (vertical) {
      const clickY = e.clientY - rect.top;
      const percentage = 1 - clickY / rect.height;
      newValue = min + (max - min) * percentage;
    } else {
      const clickX = e.clientX - rect.left;
      const percentage = clickX / rect.width;
      newValue = min + (max - min) * percentage;
    }

    // 调整到最近的步长
    newValue = Math.round(newValue / step) * step;
    newValue = Math.max(min, Math.min(max, newValue));

    onChange?.(newValue);
    setInternalValue(newValue);
    onChangeEnd?.(newValue);
  };

  // 处理输入框变化
  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newValue = Number(e.target.value);
    if (isNaN(newValue)) return;

    const clampedValue = Math.max(min, Math.min(max, newValue));
    onChange?.(clampedValue);
    setInternalValue(clampedValue);
  };

  const position = calculatePosition(value);

  return (
    <div className={cn('space-y-2', className)} style={style}>
      {label && (
        <label className="text-sm font-medium">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}

      <div className="flex items-center space-x-4">
        {/* 滑块 */}
        <div
          ref={sliderRef}
          className={cn(
            'relative bg-gray-200 rounded-full cursor-pointer',
            vertical ? 'w-2' : 'h-2 flex-1',
            disabled && 'cursor-not-allowed opacity-60'
          )}
          style={
            vertical
              ? { height: 200, backgroundColor: '#e4e7ed' }
              : { backgroundColor: '#e4e7ed' }
          }
          onClick={handleSliderClick}
          onMouseDown={() => {
            if (!disabled) {
              setShowTooltipPopup(true);
            }
          }}
          onMouseUp={() => {
            setShowTooltipPopup(false);
          }}
          onMouseLeave={() => {
            setShowTooltipPopup(false);
          }}
        >
          {/* 进度条 */}
          <div
            className={cn(
              'absolute bg-blue-500 rounded-full',
              vertical
                ? 'bottom-0 left-0 w-full'
                : 'top-0 left-0 h-full'
            )}
            style={
              vertical
                ? { height: `${position}%`, backgroundColor: '#409eff' }
                : { width: `${position}%`, backgroundColor: '#409eff' }
            }
          />

          {/* 滑块按钮 */}
          <div
            className={cn(
              'absolute bg-white rounded-full shadow-md border-2 border-blue-500 cursor-pointer transition-transform hover:scale-110',
              disabled && 'cursor-not-allowed'
            )}
            style={
              vertical
                ? {
                    bottom: `calc(${position}% - 10px)`,
                    left: '50%',
                    transform: 'translateX(-50%)',
                    width: '20px',
                    height: '20px',
                  }
                : {
                    left: `calc(${position}% - 10px)`,
                    top: '50%',
                    transform: 'translateY(-50%)',
                    width: '20px',
                    height: '20px',
                  }
            }
            onMouseDown={(e) => {
              e.stopPropagation();
              if (!disabled) {
                setShowTooltipPopup(true);
              }
            }}
          />

          {/* 提示 */}
          {showTooltip && showTooltipPopup && !disabled && (
            <div
              className={cn(
                'absolute px-2 py-1 bg-gray-900 text-white text-xs rounded',
                vertical
                  ? 'left-full ml-2'
                  : 'top-[-30px] left-1/2 transform -translate-x-1/2'
              )}
              style={
                vertical
                  ? { bottom: `calc(${position}% - 12px)` }
                  : { left: `${position}%` }
              }
            >
              {value}
            </div>
          )}
        </div>

        {/* 输入框 */}
        {showInput && (
          <input
            type="number"
            value={value}
            onChange={handleInputChange}
            disabled={disabled}
            className={cn(
              'w-20 px-2 py-1 border border-gray-300 rounded text-center',
              disabled && 'bg-gray-100 cursor-not-allowed'
            )}
            min={min}
            max={max}
            step={step}
          />
        )}
      </div>

      {/* 标记点 */}
      {marks && (
        <div className="relative w-full mt-4">
          {Object.entries(marks).map(([markValue, markLabel]) => {
            const markPosition = calculatePosition(Number(markValue));
            return (
              <div
                key={markValue}
                className="absolute transform -translate-x-1/2"
                style={{ left: `${markPosition}%` }}
              >
                <div className="w-2 h-2 bg-gray-300 rounded-full mx-auto mb-1" />
                <div className="text-xs text-gray-500 text-center">{markLabel}</div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
