/**
 * UI生成器 - AI驱动的UI组件生成
 * @module lib/ui-generator
 * @version 1.0
 */

import { z } from 'zod';

/**
 * UI组件类型定义
 */
export const UIComponentSchema = z.object({
  type: z.enum(['button', 'input', 'card', 'table', 'chart', 'form']),
  props: z.record(z.any()).optional(),
  children: z.array(z.lazy(() => UIComponentSchema)).optional(),
  id: z.string().optional(),
});

export type UIComponent = z.infer<typeof UIComponentSchema>;

/**
 * UI生成提示
 */
export interface UIGenerationPrompt {
  /**
   * 需求描述
   */
  description: string;

  /**
   * 相关数据
   */
  data?: Record<string, any>;

  /**
   * 额外要求
   */
  requirements?: string[];

  /**
   * 上下文信息
   */
  context?: Record<string, any>;
}

/**
 * UI生成结果
 */
export interface UIGenerationResult {
  /**
   * 生成的组件
   */
  component: UIComponent;

  /**
   * 生成说明
   */
  explanation?: string;

  /**
   * 使用的AI模型
   */
  model?: string;

  /**
   * 生成时间
   */
  generatedAt: Date;
}

/**
 * UI生成器类
 */
export class UIGenerator {
  private llmEndpoint: string;
  private apiKey: string;
  private model: string;

  constructor(config: { llmEndpoint: string; apiKey: string; model: string }) {
    this.llmEndpoint = config.llmEndpoint;
    this.apiKey = config.apiKey;
    this.model = config.model;
  }

  /**
   * 生成UI组件
   */
  async generate(prompt: UIGenerationPrompt): Promise<UIGenerationResult> {
    const startTime = Date.now();

    // 构建系统提示
    const systemPrompt = this.buildSystemPrompt();

    // 构建用户提示
    const userPrompt = this.buildUserPrompt(prompt);

    // 调用LLM
    const response = await this.callLLM(systemPrompt, userPrompt);

    // 解析响应
    const component = this.parseResponse(response);

    // 验证组件
    const validatedComponent = UIComponentSchema.parse(component);

    return {
      component: validatedComponent,
      explanation: response.explanation,
      model: this.model,
      generatedAt: new Date(),
    };
  }

  /**
   * 批量生成UI组件
   */
  async generateBatch(prompts: UIGenerationPrompt[]): Promise<UIGenerationResult[]> {
    const results = await Promise.all(
      prompts.map(prompt => this.generate(prompt))
    );
    return results;
  }

  /**
   * 构建系统提示
   */
  private buildSystemPrompt(): string {
    return `
你是一个专业的UI生成助手。根据用户的需求和数据，生成合适的UI组件。

可用的组件类型：
1. button: 按钮 - 用于触发操作
2. input: 输入框 - 用于用户输入
3. card: 卡片 - 用于内容分组
4. table: 表格 - 用于展示结构化数据
5. chart: 图表 - 用于数据可视化
6. form: 表单 - 用于数据收集

组件属性：
- button: label（按钮文本）, variant（样式）, size（尺寸）, onClick（点击事件）
- input: label（标签）, type（类型）, placeholder（占位符）, required（是否必填）
- card: title（标题）, description（描述）, children（子组件）
- table: columns（列定义）, data（表格数据）
- chart: type（图表类型）, title（标题）, data（图表数据）
- form: title（表单标题）, fields（字段定义）, onSubmit（提交回调）

请返回JSON格式的UI组件定义，包含以下字段：
{
  "type": "组件类型",
  "props": { /* 组件属性 */ },
  "children": [ /* 子组件 */ ],
  "id": "组件唯一ID"
}

如果需要生成多个组件，请使用嵌套结构或返回组件数组。
`;
  }

  /**
   * 构建用户提示
   */
  private buildUserPrompt(prompt: UIGenerationPrompt): string {
    let userPrompt = `需求: ${prompt.description}\n`;

    if (prompt.data) {
      userPrompt += `\n数据: ${JSON.stringify(prompt.data, null, 2)}\n`;
    }

    if (prompt.requirements && prompt.requirements.length > 0) {
      userPrompt += `\n额外要求: ${prompt.requirements.join(', ')}\n`;
    }

    if (prompt.context) {
      userPrompt += `\n上下文: ${JSON.stringify(prompt.context, null, 2)}\n`;
    }

    userPrompt += '\n请生成合适的UI组件（JSON格式）。';

    return userPrompt;
  }

  /**
   * 调用LLM API
   */
  private async callLLM(systemPrompt: string, userPrompt: string): Promise<any> {
    try {
      const response = await fetch(this.llmEndpoint, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${this.apiKey}`,
        },
        body: JSON.stringify({
          model: this.model,
          messages: [
            { role: 'system', content: systemPrompt },
            { role: 'user', content: userPrompt },
          ],
          temperature: 0.7,
        }),
      });

      if (!response.ok) {
        throw new Error(`LLM API error: ${response.statusText}`);
      }

      const data = await response.json();
      const content = data.choices?.[0]?.message?.content || '';

      // 解析JSON响应
      return this.parseLLMResponse(content);
    } catch (error) {
      console.error('Failed to call LLM:', error);
      throw error;
    }
  }

  /**
   * 解析LLM响应
   */
  private parseLLMResponse(content: string): any {
    // 尝试从响应中提取JSON
    const jsonMatch = content.match(/\{[\s\S]*\}/);
    if (jsonMatch) {
      try {
        return JSON.parse(jsonMatch[0]);
      } catch (e) {
        console.warn('Failed to parse JSON from LLM response');
      }
    }

    // 如果没有找到JSON，返回纯文本
    return { content, explanation: content };
  }

  /**
   * 解析UI生成结果
   */
  private parseResponse(response: any): UIComponent {
    // 如果响应包含component字段，直接返回
    if (response.component) {
      return response.component;
    }

    // 否则，整个响应就是组件
    return response;
  }

  /**
   * 生成组件ID
   */
  private generateId(): string {
    return `ui-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`;
  }
}

/**
 * 创建UI生成器实例
 */
export function createUIGenerator(config: {
  llmEndpoint: string;
  apiKey: string;
  model?: string;
}): UIGenerator {
  return new UIGenerator({
    llmEndpoint: config.llmEndpoint,
    apiKey: config.apiKey,
    model: config.model || 'qwen-2.5-72b',
  });
}

/**
 * 默认UI生成器（使用环境变量配置）
 */
let defaultUIGenerator: UIGenerator | null = null;

export function getDefaultUIGenerator(): UIGenerator {
  if (!defaultUIGenerator) {
    const llmEndpoint = process.env.LLM_ENDPOINT || 'http://localhost:9000/api/generate';
    const apiKey = process.env.LLM_API_KEY || '';
    const model = process.env.LLM_MODEL || 'qwen-2.5-72b';

    defaultUIGenerator = new UIGenerator({
      llmEndpoint,
      apiKey,
      model,
    });
  }
  return defaultUIGenerator;
}
