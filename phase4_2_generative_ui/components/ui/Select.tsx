/**
 * 选择器组件 - 支持单选、多选、分组
 * @module components/ui/Select
 * @version 1.0
 */

import React, { useState, useRef, useEffect } from 'react';
import { ChevronDown, X } from 'lucide-react';
import { cn } from '@/lib/utils';

export interface SelectOption {
  /**
   * 选项标签
   */
  label: string;

  /**
   * 选项值
   */
  value: string | number;

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 分组名称
   */
  group?: string;

  /**
   * 自定义图标
   */
  icon?: React.ReactNode;
}

export interface SelectProps {
  /**
   * 选项列表
   */
  options: SelectOption[];

  /**
   * 选中值（单选）或值数组（多选）
   */
  value?: string | number | (string | number)[];

  /**
   * 默认值
   */
  defaultValue?: string | number | (string | number)[];

  /**
   * 占位符
   */
  placeholder?: string;

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 是否清空
   */
  clearable?: boolean;

  /**
   * 是否多选
   */
  multiple?: boolean;

  /**
   * 是否可搜索
   */
  filterable?: boolean;

  /**
   * 是否可折叠
   */
  collapseTags?: boolean;

  /**
   * 标签折叠阈值
   */
  collapseTagsTooltip?: boolean;

  /**
   * 最大标签数量
   */
  maxTagCount?: number;

  /**
   * 变化回调
   */
  onChange?: (value: string | number | (string | number)[]) => void;

  /**
   * 清空回调
   */
  onClear?: () => void;

  /**
   * 自定义样式类名
   */
  className?: string;

  /**
   * 自定义样式
   */
  style?: React.CSSProperties;

  /**
   * 大小
   */
  size?: 'small' | 'default' | 'large';

  /**
   * 错误状态
   */
  error?: boolean;

  /**
   * 帮助文本
   */
  helperText?: string;

  /**
   * 标签
   */
  label?: string;

  /**
   * 是否必填
   */
  required?: boolean;
}

export const Select: React.FC<SelectProps> = ({
  options,
  value: controlledValue,
  defaultValue,
  placeholder = '请选择',
  disabled = false,
  clearable = true,
  multiple = false,
  filterable = false,
  collapseTags = false,
  collapseTagsTooltip = true,
  maxTagCount,
  onChange,
  onClear,
  className,
  style,
  size = 'default',
  error = false,
  helperText,
  label,
  required,
}) => {
  const [isOpen, setIsOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [internalValue, setInternalValue] = useState(defaultValue);
  const selectRef = useRef<HTMLDivElement>(null);

  // 受控组件逻辑
  const value = controlledValue !== undefined ? controlledValue : internalValue;

  // 外部点击关闭下拉框
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (selectRef.current && !selectRef.current.contains(event.target as Node)) {
        setIsOpen(false);
        setSearchQuery('');
      }
    };

    if (isOpen) {
      document.addEventListener('mousedown', handleClickOutside);
    }

    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, [isOpen]);

  // 过滤选项
  const filteredOptions = React.useMemo(() => {
    if (!filterable || !searchQuery) return options;

    return options.filter((option) =>
      option.label.toLowerCase().includes(searchQuery.toLowerCase())
    );
  }, [options, filterable, searchQuery]);

  // 分组选项
  const groupedOptions = React.useMemo(() => {
    const groups: Record<string, SelectOption[]> = {};
    const noGroupOptions: SelectOption[] = [];

    filteredOptions.forEach((option) => {
      if (option.group) {
        if (!groups[option.group]) {
          groups[option.group] = [];
        }
        groups[option.group].push(option);
      } else {
        noGroupOptions.push(option);
      }
    });

    return { groups, noGroupOptions };
  }, [filteredOptions]);

  // 处理选项点击
  const handleOptionClick = (option: SelectOption) => {
    if (option.disabled || disabled) return;

    if (multiple) {
      const currentValue = Array.isArray(value) ? value : [];
      let newValue: (string | number)[];

      if (currentValue.includes(option.value)) {
        newValue = currentValue.filter((v) => v !== option.value);
      } else {
        newValue = [...currentValue, option.value];
      }

      onChange?.(newValue);
      setInternalValue(newValue);
    } else {
      onChange?.(option.value);
      setInternalValue(option.value);
      setIsOpen(false);
    }
  };

  // 处理清空
  const handleClear = (e: React.MouseEvent) => {
    e.stopPropagation();
    if (disabled) return;

    if (multiple) {
      onChange?.([]);
      setInternalValue([]);
    } else {
      onChange?.('');
      setInternalValue('');
    }
    onClear?.();
  };

  // 获取显示文本
  const getDisplayText = () => {
    if (multiple && Array.isArray(value)) {
      if (value.length === 0) return placeholder;

      if (collapseTags && maxTagCount && value.length > maxTagCount) {
        return (
          <span>
            {value.slice(0, maxTagCount).map((v) => getOptionLabel(v)).join(', ')} +{value.length - maxTagCount}
          </span>
        );
      }

      return value.map((v) => getOptionLabel(v)).join(', ');
    }

    if (value === '' || value === undefined || value === null) {
      return placeholder;
    }

    return getOptionLabel(value);
  };

  // 获取选项标签
  const getOptionLabel = (val: string | number) => {
    const option = options.find((opt) => opt.value === val);
    return option?.label || String(val);
  };

  // 检查选项是否选中
  const isOptionSelected = (optionValue: string | number) => {
    if (multiple && Array.isArray(value)) {
      return value.includes(optionValue);
    }
    return value === optionValue;
  };

  // 样式类
  const sizeClasses = {
    small: 'h-8 text-sm',
    default: 'h-10',
    large: 'h-12 text-lg',
  };

  return (
    <div ref={selectRef} className="space-y-2">
      {label && (
        <label className="text-sm font-medium">
          {label}
          {required && <span className="text-red-500 ml-1">*</span>}
        </label>
      )}
      <div className="relative" style={style}>
        {/* 触发器 */}
        <div
          className={cn(
            'flex items-center justify-between px-3 border rounded-md cursor-pointer transition-colors',
            'bg-white',
            sizeClasses[size],
            error ? 'border-red-500 focus:ring-red-500' : 'border-gray-300 focus:border-blue-500',
            disabled && 'cursor-not-allowed bg-gray-100',
            isOpen && 'border-blue-500',
            className
          )}
          onClick={() => !disabled && setIsOpen(!isOpen)}
        >
          <span className={cn('truncate flex-1', !value && 'text-gray-400')}>
            {isOpen && filterable ? (
              <input
                type="text"
                className="w-full outline-none bg-transparent"
                placeholder={placeholder}
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                onClick={(e) => e.stopPropagation()}
              />
            ) : (
              getDisplayText()
            )}
          </span>
          <div className="flex items-center space-x-2 ml-2">
            {clearable && value && !disabled && (
              <X
                className="w-4 h-4 text-gray-400 hover:text-gray-600"
                onClick={handleClear}
              />
            )}
            <ChevronDown
              className={cn(
                'w-4 h-4 text-gray-400 transition-transform',
                isOpen && 'rotate-180'
              )}
            />
          </div>
        </div>

        {/* 下拉选项 */}
        {isOpen && (
          <div className="absolute z-10 w-full mt-1 bg-white border border-gray-200 rounded-md shadow-lg max-h-60 overflow-auto">
            {filteredOptions.length === 0 ? (
              <div className="px-3 py-4 text-center text-gray-500 text-sm">
                无匹配数据
              </div>
            ) : (
              <>
                {/* 无分组选项 */}
                {groupedOptions.noGroupOptions.length > 0 && (
                  <div>
                    {groupedOptions.noGroupOptions.map((option) => (
                      <div
                        key={String(option.value)}
                        className={cn(
                          'px-3 py-2 cursor-pointer flex items-center space-x-2 transition-colors',
                          isOptionSelected(option.value) && 'bg-blue-50 text-blue-600',
                          option.disabled && 'cursor-not-allowed text-gray-400',
                          !option.disabled && 'hover:bg-gray-100'
                        )}
                        onClick={() => handleOptionClick(option)}
                      >
                        {multiple && (
                          <input
                            type="checkbox"
                            checked={isOptionSelected(option.value)}
                            readOnly
                            className="rounded border-gray-300"
                          />
                        )}
                        {option.icon && <span className="w-4 h-4">{option.icon}</span>}
                        <span className="flex-1">{option.label}</span>
                        {isOptionSelected(option.value) && !multiple && (
                          <span className="text-blue-600">✓</span>
                        )}
                      </div>
                    ))}
                  </div>
                )}

                {/* 分组选项 */}
                {Object.entries(groupedOptions.groups).map(([groupName, groupOptions]) => (
                  <div key={groupName}>
                    <div className="px-3 py-2 bg-gray-50 text-xs font-medium text-gray-500">
                      {groupName}
                    </div>
                    {groupOptions.map((option) => (
                      <div
                        key={String(option.value)}
                        className={cn(
                          'px-3 py-2 cursor-pointer flex items-center space-x-2 transition-colors pl-6',
                          isOptionSelected(option.value) && 'bg-blue-50 text-blue-600',
                          option.disabled && 'cursor-not-allowed text-gray-400',
                          !option.disabled && 'hover:bg-gray-100'
                        )}
                        onClick={() => handleOptionClick(option)}
                      >
                        {multiple && (
                          <input
                            type="checkbox"
                            checked={isOptionSelected(option.value)}
                            readOnly
                            className="rounded border-gray-300"
                          />
                        )}
                        {option.icon && <span className="w-4 h-4">{option.icon}</span>}
                        <span className="flex-1">{option.label}</span>
                        {isOptionSelected(option.value) && !multiple && (
                          <span className="text-blue-600">✓</span>
                        )}
                      </div>
                    ))}
                  </div>
                ))}
              </>
            )}
          </div>
        )}
      </div>
      {error && <p className="text-sm text-red-500">{error}</p>}
      {helperText && !error && <p className="text-xs text-gray-500">{helperText}</p>}
    </div>
  );
};
