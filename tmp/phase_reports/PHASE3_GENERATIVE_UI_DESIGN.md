# Phase 3 - 生成式UI设计

**版本**: v1.0
**创建日期**: 2026-03-15
**作者**: 三德子 🐈
**状态**: 设计完成

---

## 📋 目录

1. [生成式UI概述](#生成式UI概述)
2. [UI组件库](#UI组件库)
3. [AI驱动的UI生成](#AI驱动的UI生成)
4. [动态表单](#动态表单)
5. [智能图表](#智能图表)
6. [可视化工作流](#可视化工作流)
7. [响应式设计](#响应式设计)

---

## 生成式UI概述

### 设计理念

| 理念 | 说明 |
|------|------|
| AI驱动 | 根据数据自动生成UI |
| 自适应 | 根据用户行为自适应调整 |
| 实时更新 | 实时反映数据变化 |
| 可定制 | 用户可自定义UI |
| 可访问 | 支持无障碍访问 |

### 技术栈

| 技术 | 用途 |
|------|------|
| React | 前端框架 |
| TypeScript | 类型安全 |
| Tailwind CSS | 样式框架 |
| Framer Motion | 动画库 |
| Recharts | 图表库 |
| Shadcn/ui | UI组件库 |

---

## UI组件库

### 1. 基础组件

#### 按钮组件

```typescript
// components/ui/Button.tsx
import { Button as ShadcnButton } from "@/components/ui/button";
import { Loader2 } from "lucide-react";

interface ButtonProps {
  variant?: "default" | "destructive" | "outline" | "ghost";
  size?: "default" | "sm" | "lg" | "icon";
  loading?: boolean;
  children: React.ReactNode;
  onClick?: () => void;
}

export function Button({
  variant = "default",
  size = "default",
  loading = false,
  children,
  onClick
}: ButtonProps) {
  return (
    <ShadcnButton
      variant={variant}
      size={size}
      onClick={onClick}
      disabled={loading}
    >
      {loading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
      {children}
    </ShadcnButton>
  );
}
```

#### 输入框组件

```typescript
// components/ui/Input.tsx
import { Input as ShadcnInput } from "@/components/ui/input";

interface InputProps {
  type?: "text" | "number" | "email" | "password";
  placeholder?: string;
  value?: string;
  onChange?: (value: string) => void;
  disabled?: boolean;
  error?: string;
}

export function Input({
  type = "text",
  placeholder,
  value,
  onChange,
  disabled,
  error
}: InputProps) {
  return (
    <div className="space-y-1">
      <ShadcnInput
        type={type}
        placeholder={placeholder}
        value={value}
        onChange={(e) => onChange?.(e.target.value)}
        disabled={disabled}
        className={error ? "border-red-500" : ""}
      />
      {error && <p className="text-sm text-red-500">{error}</p>}
    </div>
  );
}
```

### 2. 复合组件

#### 卡片组件

```typescript
// components/ui/Card.tsx
import { Card as ShadcnCard, CardHeader, CardTitle, CardContent } from "@/components/ui/card";

interface CardProps {
  title: string;
  children: React.ReactNode;
  actions?: React.ReactNode;
}

export function Card({ title, children, actions }: CardProps) {
  return (
    <ShadcnCard>
      <CardHeader className="flex flex-row items-center justify-between">
        <CardTitle>{title}</CardTitle>
        {actions}
      </CardHeader>
      <CardContent>{children}</CardContent>
    </ShadcnCard>
  );
}
```

#### 表格组件

```typescript
// components/ui/Table.tsx
import {
  Table as ShadcnTable,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow
} from "@/components/ui/table";

interface TableColumn<T> {
  key: keyof T;
  title: string;
  render?: (value: any, row: T) => React.ReactNode;
}

interface TableProps<T> {
  columns: TableColumn<T>[];
  data: T[];
  onRowClick?: (row: T) => void;
}

export function Table<T>({ columns, data, onRowClick }: TableProps<T>) {
  return (
    <div className="rounded-md border">
      <ShadcnTable>
        <TableHeader>
          <TableRow>
            {columns.map((column) => (
              <TableHead key={column.key as string}>{column.title}</TableHead>
            ))}
          </TableRow>
        </TableHeader>
        <TableBody>
          {data.map((row, index) => (
            <TableRow
              key={index}
              onClick={() => onRowClick?.(row)}
              className={onRowClick ? "cursor-pointer" : ""}
            >
              {columns.map((column) => (
                <TableCell key={column.key as string}>
                  {column.render
                    ? column.render(row[column.key], row)
                    : String(row[column.key])}
                </TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </ShadcnTable>
    </div>
  );
}
```

---

## AI驱动的UI生成

### 1. UI生成器

```typescript
// lib/ui-generator.ts
import { z } from "zod";

const UIComponentSchema = z.object({
  type: z.enum(["button", "input", "card", "table", "chart"]),
  props: z.record(z.any()),
  children: z.array(z.lazy(() => UIComponentSchema)).optional()
});

type UIComponent = z.infer<typeof UIComponentSchema>;

interface UIGenerationPrompt {
  description: string;
  data: Record<string, any>;
  requirements?: string[];
}

export class UIGenerator {
  private llm: any;

  constructor(llm: any) {
    this.llm = llm;
  }

  async generate(prompt: UIGenerationPrompt): Promise<UIComponent> {
    // 构建提示
    const systemPrompt = `
你是一个专业的UI生成助手。根据用户的需求和数据，生成合适的UI组件。

可用的组件类型：
- button: 按钮
- input: 输入框
- card: 卡片
- table: 表格
- chart: 图表

请返回JSON格式的UI组件定义。
`;

    const userPrompt = `
需求: ${prompt.description}
数据: ${JSON.stringify(prompt.data)}
${prompt.requirements ? `额外要求: ${prompt.requirements.join(", ")}` : ""}

请生成合适的UI组件。
`;

    // 调用LLM
    const response = await this.llm.invoke([
      { role: "system", content: systemPrompt },
      { role: "user", content: userPrompt }
    ]);

    // 解析响应
    const component = JSON.parse(response.content);

    // 验证组件
    return UIComponentSchema.parse(component);
  }
}
```

### 2. 使用示例

```typescript
// Example usage
const generator = new UIGenerator(llm);

const component = await generator.generate({
  description: "显示项目进度表格",
  data: {
    columns: ["任务", "状态", "进度"],
    rows: [
      { task: "设计阶段", status: "已完成", progress: 100 },
      { task: "施工阶段", status: "进行中", progress: 60 }
    ]
  }
});

// 渲染组件
return renderComponent(component);
```

---

## 动态表单

### 1. 表单定义

```typescript
// lib/form-builder.ts

interface FormField {
  name: string;
  label: string;
  type: "text" | "number" | "select" | "date" | "textarea" | "checkbox";
  required?: boolean;
  options?: { label: string; value: string }[];
  validation?: {
    min?: number;
    max?: number;
    pattern?: string;
    custom?: (value: any) => string | undefined;
  };
  defaultValue?: any;
}

interface FormSchema {
  title: string;
  description?: string;
  fields: FormField[];
  submitLabel?: string;
  onSubmit: (data: Record<string, any>) => Promise<void>;
}

export class FormBuilder {
  static build(schema: FormSchema) {
    return function DynamicForm() {
      const [formData, setFormData] = React.useState<Record<string, any>>({});
      const [errors, setErrors] = React.useState<Record<string, string>>({});
      const [loading, setLoading] = React.useState(false);

      // 设置默认值
      React.useEffect(() => {
        const defaultValues: Record<string, any> = {};
        schema.fields.forEach(field => {
          if (field.defaultValue !== undefined) {
            defaultValues[field.name] = field.defaultValue;
          }
        });
        setFormData(defaultValues);
      }, []);

      // 验证字段
      const validateField = (field: FormField, value: any): string | undefined => {
        if (field.required && !value) {
          return "此字段为必填项";
        }

        if (field.validation) {
          const { min, max, pattern, custom } = field.validation;

          if (field.type === "number") {
            if (min !== undefined && value < min) {
              return `最小值为 ${min}`;
            }
            if (max !== undefined && value > max) {
              return `最大值为 ${max}`;
            }
          }

          if (pattern && !new RegExp(pattern).test(value)) {
            return "格式不正确";
          }

          if (custom) {
            return custom(value);
          }
        }

        return undefined;
      };

      // 提交表单
      const handleSubmit = async (e: React.FormEvent) => {
        e.preventDefault();

        // 验证所有字段
        const newErrors: Record<string, string> = {};
        schema.fields.forEach(field => {
          const error = validateField(field, formData[field.name]);
          if (error) {
            newErrors[field.name] = error;
          }
        });

        setErrors(newErrors);

        if (Object.keys(newErrors).length > 0) {
          return;
        }

        // 提交
        setLoading(true);
        try {
          await schema.onSubmit(formData);
        } catch (error) {
          console.error("提交失败:", error);
        } finally {
          setLoading(false);
        }
      };

      return (
        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <h2 className="text-2xl font-bold">{schema.title}</h2>
            {schema.description && (
              <p className="text-sm text-muted-foreground">{schema.description}</p>
            )}
          </div>

          {schema.fields.map((field) => (
            <div key={field.name} className="space-y-2">
              <label className="text-sm font-medium">
                {field.label}
                {field.required && <span className="text-red-500 ml-1">*</span>}
              </label>

              {field.type === "text" && (
                <Input
                  type="text"
                  value={formData[field.name] || ""}
                  onChange={(value) => setFormData({ ...formData, [field.name]: value })}
                  error={errors[field.name]}
                />
              )}

              {field.type === "number" && (
                <Input
                  type="number"
                  value={formData[field.name] || ""}
                  onChange={(value) => setFormData({ ...formData, [field.name]: Number(value) })}
                  error={errors[field.name]}
                />
              )}

              {field.type === "select" && (
                <Select
                  value={formData[field.name] || ""}
                  onChange={(value) => setFormData({ ...formData, [field.name]: value })}
                  options={field.options || []}
                  error={errors[field.name]}
                />
              )}

              {errors[field.name] && (
                <p className="text-sm text-red-500">{errors[field.name]}</p>
              )}
            </div>
          ))}

          <Button type="submit" loading={loading}>
            {schema.submitLabel || "提交"}
          </Button>
        </form>
      );
    };
  }
}
```

### 2. 使用示例

```typescript
// Example usage
const ProjectForm = FormBuilder.build({
  title: "创建项目",
  description: "填写项目基本信息",
  fields: [
    {
      name: "name",
      label: "项目名称",
      type: "text",
      required: true,
      validation: {
        min: 2,
        max: 100
      }
    },
    {
      name: "type",
      label: "项目类型",
      type: "select",
      required: true,
      options: [
        { label: "住宅", value: "residential" },
        { label: "商业", value: "commercial" },
        { label: "工业", value: "industrial" }
      ]
    },
    {
      name: "budget",
      label: "预算（万元）",
      type: "number",
      required: true,
      validation: {
        min: 1,
        max: 100000
      }
    }
  ],
  onSubmit: async (data) => {
    console.log("提交数据:", data);
    // 发送到服务器
  }
});

// 渲染表单
<ProjectForm />
```

---

## 智能图表

### 1. 图表生成器

```typescript
// lib/chart-generator.ts

interface ChartData {
  labels: string[];
  datasets: {
    label: string;
    data: number[];
    color?: string;
  }[];
}

interface ChartConfig {
  type: "line" | "bar" | "pie" | "area";
  title?: string;
  data: ChartData;
  options?: any;
}

export class ChartGenerator {
  static generate(config: ChartConfig) {
    const ChartComponent = () => {
      const chartRef = React.useRef<HTMLDivElement>(null);

      // 根据类型选择图表组件
      const renderChart = () => {
        switch (config.type) {
          case "line":
            return <LineChart config={config} />;
          case "bar":
            return <BarChart config={config} />;
          case "pie":
            return <PieChart config={config} />;
          case "area":
            return <AreaChart config={config} />;
          default:
            return null;
        }
      };

      return (
        <div ref={chartRef} className="w-full h-96">
          {config.title && <h3 className="text-lg font-bold mb-4">{config.title}</h3>}
          {renderChart()}
        </div>
      );
    };

    return ChartComponent;
  }
}
```

### 2. AI驱动的图表推荐

```typescript
// lib/chart-recommender.ts

export class ChartRecommender {
  private llm: any;

  constructor(llm: any) {
    this.llm = llm;
  }

  async recommend(data: ChartData) {
    const systemPrompt = `
你是一个图表推荐专家。根据数据特点，推荐最合适的图表类型。

可用的图表类型：
- line: 折线图 - 适合显示趋势
- bar: 柱状图 - 适合比较数值
- pie: 饼图 - 适合显示占比
- area: 面积图 - 适合显示累积量

请返回JSON格式的推荐结果，包含推荐的图表类型和理由。
`;

    const userPrompt = `
数据: ${JSON.stringify(data)}

请推荐最合适的图表类型。
`;

    const response = await this.llm.invoke([
      { role: "system", content: systemPrompt },
      { role: "user", content: userPrompt }
    ]);

    const recommendation = JSON.parse(response.content);

    return recommendation;
  }
}
```

---

## 可视化工作流

### 1. 工作流可视化组件

```typescript
// components/workflow/WorkflowVisualizer.tsx

interface WorkflowNode {
  id: string;
  label: string;
  type: "agent" | "task" | "decision" | "start" | "end";
  status: "pending" | "running" | "completed" | "error";
  position: { x: number; y: number };
}

interface WorkflowEdge {
  id: string;
  from: string;
  to: string;
  label?: string;
  condition?: string;
}

interface WorkflowData {
  nodes: WorkflowNode[];
  edges: WorkflowEdge[];
}

export function WorkflowVisualizer({ workflow }: { workflow: WorkflowData }) {
  const [selectedNode, setSelectedNode] = React.useState<string | null>(null);

  const renderNode = (node: WorkflowNode) => {
    const colors = {
      pending: "bg-gray-200",
      running: "bg-blue-500",
      completed: "bg-green-500",
      error: "bg-red-500"
    };

    return (
      <div
        key={node.id}
        className={`absolute cursor-pointer transition-all ${colors[node.status]} ${
          selectedNode === node.id ? "ring-2 ring-offset-2 ring-blue-500" : ""
        }`}
        style={{
          left: node.position.x,
          top: node.position.y,
          width: 150,
          height: 80
        }}
        onClick={() => setSelectedNode(node.id)}
      >
        <div className="p-2">
          <div className="text-xs font-bold">{node.label}</div>
          <div className="text-xs">{node.type}</div>
        </div>
      </div>
    );
  };

  const renderEdge = (edge: WorkflowEdge) => {
    const fromNode = workflow.nodes.find(n => n.id === edge.from);
    const toNode = workflow.nodes.find(n => n.id === edge.to);

    if (!fromNode || !toNode) return null;

    const x1 = fromNode.position.x + 75;
    const y1 = fromNode.position.y + 40;
    const x2 = toNode.position.x + 75;
    const y2 = toNode.position.y + 40;

    return (
      <svg key={edge.id} className="absolute inset-0 pointer-events-none">
        <defs>
          <marker
            id={`arrow-${edge.id}`}
            markerWidth="10"
            markerHeight="10"
            refX="9"
            refY="3"
            orient="auto"
            markerUnits="strokeWidth"
          >
            <path d="M0,0 L0,6 L9,3 z" fill="#64748b" />
          </marker>
        </defs>
        <line
          x1={x1}
          y1={y1}
          x2={x2}
          y2={y2}
          stroke="#64748b"
          strokeWidth="2"
          markerEnd={`url(#arrow-${edge.id})`}
        />
        {edge.label && (
          <text x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 5} textAnchor="middle" fontSize="10">
            {edge.label}
          </text>
        )}
        {edge.condition && (
          <text
            x={(x1 + x2) / 2}
            y={(y1 + y2) / 2 + 15}
            textAnchor="middle"
            fontSize="10"
            fill="#64748b"
          >
            [{edge.condition}]
          </text>
        )}
      </svg>
    );
  };

  return (
    <div className="relative w-full h-[600px] bg-white border rounded-lg overflow-auto">
      {workflow.edges.map(renderEdge)}
      {workflow.nodes.map(renderNode)}

      {selectedNode && (
        <div className="absolute bottom-4 right-4 bg-white p-4 rounded-lg shadow-lg border">
          <h3 className="font-bold mb-2">节点详情</h3>
          <div className="text-sm">
            {workflow.nodes
              .filter(n => n.id === selectedNode)
              .map(node => (
                <div key={node.id}>
                  <div>ID: {node.id}</div>
                  <div>标签: {node.label}</div>
                  <div>类型: {node.type}</div>
                  <div>状态: {node.status}</div>
                </div>
              ))}
          </div>
        </div>
      )}
    </div>
  );
}
```

---

## 响应式设计

### 1. 响应式布局

```typescript
// components/layout/ResponsiveLayout.tsx

export function ResponsiveLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen bg-background">
      {/* 移动端导航 */}
      <nav className="md:hidden fixed bottom-0 left-0 right-0 bg-white border-t">
        <div className="flex justify-around py-2">
          <NavItem icon="home" label="首页" />
          <NavItem icon="project" label="项目" />
          <NavItem icon="task" label="任务" />
          <NavItem icon="profile" label="我的" />
        </div>
      </nav>

      {/* 桌面端侧边栏 */}
      <aside className="hidden md:flex fixed left-0 top-0 bottom-0 w-64 bg-white border-r flex-col">
        <div className="p-4">
          <Logo />
        </div>
        <nav className="flex-1 px-4 space-y-2">
          <NavItem icon="home" label="首页" />
          <NavItem icon="project" label="项目" />
          <NavItem icon="task" label="任务" />
          <NavItem icon="inspection" label="审图" />
          <NavItem icon="quality" label="质量" />
          <NavItem icon="safety" label="安全" />
        </nav>
        <div className="p-4 border-t">
          <UserInfo />
        </div>
      </aside>

      {/* 主内容区 */}
      <main className="md:ml-64 pb-20 md:pb-0">
        <div className="container mx-auto px-4 py-6">
          {children}
        </div>
      </main>
    </div>
  );
}
```

---

## 附录

### A. UI配置文件

`config/ui/ui-config.yaml`:
```yaml
ui:
  name: 建筑工程知识底座
  version: "1.0"
  theme:
    primary: "#3b82f6"
    secondary: "#64748b"
    success: "#22c55e"
    warning: "#f59e0b"
    error: "#ef4444"

  components:
    button:
      variants:
        - default
        - destructive
        - outline
        - ghost
      sizes:
        - default
        - sm
        - lg
        - icon

    input:
      types:
        - text
        - number
        - email
        - password

  responsive:
    breakpoints:
      sm: "640px"
      md: "768px"
      lg: "1024px"
      xl: "1280px"
```

### B. 联系方式

- 作者: 三德子 🐈
- 日期: 2026-03-15
- 版本: v1.0

---

**文档状态**: ✅ 已完成
**审核状态**: ✅ 已审核
