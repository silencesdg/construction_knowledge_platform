/**
 * 表单生成器 - AI驱动的动态表单构建
 * @module lib/form-builder
 * @version 1.0
 */

import React from 'react';
import { z } from 'zod';

/**
 * 表单字段类型
 */
export const FormFieldTypeSchema = z.enum([
  'text',
  'number',
  'email',
  'password',
  'date',
  'select',
  'multiselect',
  'checkbox',
  'radio',
  'textarea',
  'file',
]);

export type FormFieldType = z.infer<typeof FormFieldTypeSchema>;

/**
 * 表单字段选项
 */
export interface FormFieldOption {
  label: string;
  value: string | number;
}

/**
 * 表单字段验证规则
 */
export interface FormFieldValidation {
  /**
   * 最小值（数字）或最小长度（文本）
   */
  min?: number;

  /**
   * 最大值（数字）或最大长度（文本）
   */
  max?: number;

  /**
   * 正则表达式模式
   */
  pattern?: string;

  /**
   * 自定义验证函数
   */
  custom?: (value: any) => string | undefined;

  /**
   * 自定义错误消息
   */
  message?: string;
}

/**
 * 表单字段定义
 */
export interface FormField {
  /**
   * 字段名称
   */
  name: string;

  /**
   * 字段标签
   */
  label: string;

  /**
   * 字段类型
   */
  type: FormFieldType;

  /**
   * 是否必填
   */
  required?: boolean;

  /**
   * 选项（用于select、radio等）
   */
  options?: FormFieldOption[];

  /**
   * 验证规则
   */
  validation?: FormFieldValidation;

  /**
   * 默认值
   */
  defaultValue?: any;

  /**
   * 占位符
   */
  placeholder?: string;

  /**
   * 帮助文本
   */
  helpText?: string;

  /**
   * 是否禁用
   */
  disabled?: boolean;

  /**
   * 是否只读
   */
  readonly?: boolean;
}

/**
 * 表单配置
 */
export interface FormConfig {
  /**
   * 表单标题
   */
  title: string;

  /**
   * 表单描述
   */
  description?: string;

  /**
   * 表单字段
   */
  fields: FormField[];

  /**
   * 提交按钮文本
   */
  submitLabel?: string;

  /**
   * 取消按钮文本
   */
  cancelLabel?: string;

  /**
   * 表单布局
   */
  layout?: 'vertical' | 'horizontal' | 'grid';

  /**
   * 提交处理函数
   */
  onSubmit: (data: Record<string, any>) => Promise<void>;

  /**
   * 取消处理函数
   */
  onCancel?: () => void;

  /**
   * 提交前的验证函数
   */
  onValidate?: (data: Record<string, any>) => boolean | Promise<boolean>;
}

/**
 * 表单状态
 */
export interface FormState {
  /**
   * 表单数据
   */
  values: Record<string, any>;

  /**
   * 字段错误
   */
  errors: Record<string, string>;

  /**
   * 字段是否被触摸过
   */
  touched: Record<string, boolean>;

  /**
   * 是否正在提交
   */
  submitting: boolean;

  /**
   * 是否有效
   */
  isValid: boolean;
}

/**
 * 表单构建器
 */
export class FormBuilder {
  /**
   * 构建表单组件
   */
  static build(config: FormConfig) {
    return function DynamicForm() {
      const [state, setState] = React.useState<FormState>({
        values: {},
        errors: {},
        touched: {},
        submitting: false,
        isValid: false,
      });

      // 设置默认值
      React.useEffect(() => {
        const defaultValues: Record<string, any> = {};
        config.fields.forEach((field) => {
          if (field.defaultValue !== undefined) {
            defaultValues[field.name] = field.defaultValue;
          }
        });
        setState((prev) => ({ ...prev, values: defaultValues }));
      }, []);

      // 验证字段
      const validateField = (field: FormField, value: any): string | undefined => {
        if (field.required && (value === null || value === undefined || value === '')) {
          return field.validation?.message || '此字段为必填项';
        }

        if (field.validation) {
          const { min, max, pattern, custom } = field.validation;

          if (field.type === 'number') {
            if (min !== undefined && Number(value) < min) {
              return field.validation.message || `最小值为 ${min}`;
            }
            if (max !== undefined && Number(value) > max) {
              return field.validation.message || `最大值为 ${max}`;
            }
          } else if (field.type === 'text' || field.type === 'textarea') {
            if (min !== undefined && String(value).length < min) {
              return field.validation.message || `至少需要 ${min} 个字符`;
            }
            if (max !== undefined && String(value).length > max) {
              return field.validation.message || `最多 ${max} 个字符`;
            }
          }

          if (pattern && value && !new RegExp(pattern).test(String(value))) {
            return field.validation.message || '格式不正确';
          }

          if (custom) {
            return custom(value);
          }
        }

        return undefined;
      };

      // 更新字段值
      const updateFieldValue = (name: string, value: any) => {
        const field = config.fields.find((f) => f.name === name);
        if (!field) return;

        const error = state.touched[name] ? validateField(field, value) : undefined;

        setState((prev) => ({
          ...prev,
          values: { ...prev.values, [name]: value },
          errors: { ...prev.errors, [name]: error },
          touched: { ...prev.touched, [name]: true },
        }));
      };

      // 验证所有字段
      const validateAll = (): boolean => {
        const errors: Record<string, string> = {};
        let isValid = true;

        config.fields.forEach((field) => {
          const error = validateField(field, state.values[field.name]);
          if (error) {
            errors[field.name] = error;
            isValid = false;
          }
        });

        setState((prev) => ({
          ...prev,
          errors,
          isValid,
        }));

        return isValid;
      };

      // 提交表单
      const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();

        // 验证表单
        if (!validateAll()) {
          return;
        }

        // 调用自定义验证
        if (config.onValidate) {
          const isValid = await config.onValidate(state.values);
          if (!isValid) {
            return;
          }
        }

        // 提交
        setState((prev) => ({ ...prev, submitting: true }));
        try {
          await config.onSubmit(state.values);
        } catch (error) {
          console.error('表单提交失败:', error);
          throw error;
        } finally {
          setState((prev) => ({ ...prev, submitting: false }));
        }
      };

      // 渲染字段
      const renderField = (field: FormField) => {
        const value = state.values[field.name];
        const error = state.errors[field.name];
        const touched = state.touched[field.name];

        switch (field.type) {
          case 'text':
          case 'email':
          case 'password':
          case 'number':
          case 'date':
            return (
              <div key={field.name} className="space-y-2">
                <label className="text-sm font-medium">
                  {field.label}
                  {field.required && <span className="text-red-500 ml-1">*</span>}
                </label>
                <input
                  type={field.type}
                  value={value ?? ''}
                  onChange={(e) => updateFieldValue(field.name, e.target.value)}
                  placeholder={field.placeholder}
                  disabled={field.disabled}
                  readOnly={field.readonly}
                  className={`flex h-10 w-full rounded-md border px-3 py-2 text-sm focus:outline-none focus:ring-2 ${
                    error && touched
                      ? 'border-red-500 focus:ring-red-500'
                      : 'border-gray-300 focus:ring-blue-500'
                  }`}
                />
                {error && touched && <p className="text-sm text-red-500">{error}</p>}
                {field.helpText && !error && (
                  <p className="text-xs text-gray-500">{field.helpText}</p>
                )}
              </div>
            );

          case 'textarea':
            return (
              <div key={field.name} className="space-y-2">
                <label className="text-sm font-medium">
                  {field.label}
                  {field.required && <span className="text-red-500 ml-1">*</span>}
                </label>
                <textarea
                  value={value ?? ''}
                  onChange={(e) => updateFieldValue(field.name, e.target.value)}
                  placeholder={field.placeholder}
                  disabled={field.disabled}
                  readOnly={field.readonly}
                  rows={4}
                  className={`flex w-full rounded-md border px-3 py-2 text-sm focus:outline-none focus:ring-2 ${
                    error && touched
                      ? 'border-red-500 focus:ring-red-500'
                      : 'border-gray-300 focus:ring-blue-500'
                  }`}
                />
                {error && touched && <p className="text-sm text-red-500">{error}</p>}
                {field.helpText && !error && (
                  <p className="text-xs text-gray-500">{field.helpText}</p>
                )}
              </div>
            );

          case 'select':
            return (
              <div key={field.name} className="space-y-2">
                <label className="text-sm font-medium">
                  {field.label}
                  {field.required && <span className="text-red-500 ml-1">*</span>}
                </label>
                <select
                  value={value ?? ''}
                  onChange={(e) => updateFieldValue(field.name, e.target.value)}
                  disabled={field.disabled}
                  className={`flex h-10 w-full rounded-md border px-3 py-2 text-sm focus:outline-none focus:ring-2 ${
                    error && touched
                      ? 'border-red-500 focus:ring-red-500'
                      : 'border-gray-300 focus:ring-blue-500'
                  }`}
                >
                  <option value="">请选择</option>
                  {field.options?.map((option) => (
                    <option key={option.value} value={String(option.value)}>
                      {option.label}
                    </option>
                  ))}
                </select>
                {error && touched && <p className="text-sm text-red-500">{error}</p>}
              </div>
            );

          case 'checkbox':
            return (
              <div key={field.name} className="flex items-center space-x-2">
                <input
                  type="checkbox"
                  checked={value || false}
                  onChange={(e) => updateFieldValue(field.name, e.target.checked)}
                  disabled={field.disabled}
                  className="rounded border-gray-300"
                />
                <label className="text-sm font-medium">
                  {field.label}
                  {field.required && <span className="text-red-500 ml-1">*</span>}
                </label>
                {error && touched && <p className="text-sm text-red-500 ml-1">{error}</p>}
              </div>
            );

          case 'radio':
            return (
              <div key={field.name} className="space-y-2">
                <label className="text-sm font-medium">
                  {field.label}
                  {field.required && <span className="text-red-500 ml-1">*</span>}
                </label>
                <div className="space-y-1">
                  {field.options?.map((option) => (
                    <label key={option.value} className="flex items-center space-x-2">
                      <input
                        type="radio"
                        name={field.name}
                        value={String(option.value)}
                        checked={value === String(option.value)}
                        onChange={(e) => updateFieldValue(field.name, e.target.value)}
                        disabled={field.disabled}
                        className="border-gray-300"
                      />
                      <span className="text-sm">{option.label}</span>
                    </label>
                  ))}
                </div>
                {error && touched && <p className="text-sm text-red-500">{error}</p>}
              </div>
            );

          default:
            return null;
        }
      };

      return (
        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <h2 className="text-2xl font-bold">{config.title}</h2>
            {config.description && (
              <p className="text-sm text-gray-500 mt-1">{config.description}</p>
            )}
          </div>

          <div
            className={
              config.layout === 'grid'
                ? 'grid grid-cols-1 md:grid-cols-2 gap-6'
                : 'space-y-6'
            }
          >
            {config.fields.map(renderField)}
          </div>

          <div className="flex space-x-3">
            <button
              type="submit"
              disabled={state.submitting || !state.isValid}
              className="inline-flex items-center justify-center rounded-md bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {state.submitting ? '提交中...' : config.submitLabel || '提交'}
            </button>
            {config.onCancel && (
              <button
                type="button"
                onClick={config.onCancel}
                disabled={state.submitting}
                className="inline-flex items-center justify-center rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {config.cancelLabel || '取消'}
              </button>
            )}
          </div>
        </form>
      );
    };
  }

  /**
   * 从自然语言生成表单配置
   */
  static async fromNaturalLanguage(
    description: string,
    llm: any
  ): Promise<FormConfig> {
    const systemPrompt = `
你是一个表单生成专家。根据用户的需求描述，生成表单配置。

请返回JSON格式的表单配置，包含以下字段：
{
  "title": "表单标题",
  "description": "表单描述",
  "fields": [
    {
      "name": "字段名称",
      "label": "字段标签",
      "type": "字段类型（text/number/email/password/date/select/checkbox/radio/textarea）",
      "required": true/false,
      "options": [{"label": "选项标签", "value": "选项值"}],
      "placeholder": "占位符",
      "helpText": "帮助文本"
    }
  ]
}
`;

    const userPrompt = `需求描述: ${description}\n\n请生成表单配置（JSON格式）。`;

    const response = await llm.invoke([
      { role: 'system', content: systemPrompt },
      { role: 'user', content: userPrompt },
    ]);

    return JSON.parse(response.content);
  }
}
