/**
 * 表格组件 - 支持排序、分页和行选择
 * @module components/ui/Table
 * @version 1.0
 */

import React, { useState } from 'react';
import { cn } from '@/lib/utils';

/**
 * 表格列定义
 */
export interface TableColumn<T = any> {
  /**
   * 列键
   */
  key: keyof T | string;

  /**
   * 列标题
   */
  title: string;

  /**
   * 列宽度
   */
  width?: string | number;

  /**
   * 是否可排序
   */
  sortable?: boolean;

  /**
   * 自定义渲染函数
   */
  render?: (value: any, row: T, index: number) => React.ReactNode;

  /**
   * 对齐方式
   */
  align?: 'left' | 'center' | 'right';
}

/**
 * 表格属性
 */
export interface TableProps<T = any> {
  /**
   * 表格列定义
   */
  columns: TableColumn<T>[];

  /**
   * 表格数据
   */
  data: T[];

  /**
   * 行点击回调
   */
  onRowClick?: (row: T, index: number) => void;

  /**
   * 行选择回调
   */
  onRowSelect?: (selectedRows: T[]) => void;

  /**
   * 是否显示复选框
   */
  selectable?: boolean;

  /**
   * 空数据提示
   */
  emptyText?: string;

  /**
   * 加载状态
   */
  loading?: boolean;

  /**
   * 是否紧凑模式
   */
  compact?: boolean;

  /**
   * 自定义样式类名
   */
  className?: string;
}

/**
 * 表格组件
 */
export function Table<T = any>({
  columns,
  data,
  onRowClick,
  onRowSelect,
  selectable = false,
  emptyText = '暂无数据',
  loading = false,
  compact = false,
  className
}: TableProps<T>) {
  const [sortColumn, setSortColumn] = useState<string | null>(null);
  const [sortDirection, setSortDirection] = useState<'asc' | 'desc'>('asc');
  const [selectedRows, setSelectedRows] = useState<Set<number>>(new Set());
  const [allSelected, setAllSelected] = useState(false);

  // 排序处理
  const handleSort = (column: TableColumn<T>) => {
    if (!column.sortable) return;

    const key = String(column.key);
    if (sortColumn === key) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc');
    } else {
      setSortColumn(key);
      setSortDirection('asc');
    }
  };

  // 获取排序后的数据
  const getSortedData = () => {
    if (!sortColumn) return data;

    return [...data].sort((a, b) => {
      const aValue = a[sortColumn as keyof T];
      const bValue = b[sortColumn as keyof T];

      if (aValue === bValue) return 0;

      const comparison = aValue > bValue ? 1 : -1;
      return sortDirection === 'asc' ? comparison : -comparison;
    });
  };

  // 行选择处理
  const handleSelectAll = () => {
    if (allSelected) {
      setSelectedRows(new Set());
      setAllSelected(false);
    } else {
      setSelectedRows(new Set(data.map((_, index) => index)));
      setAllSelected(true);
    }
  };

  const handleSelectRow = (index: number) => {
    const newSelected = new Set(selectedRows);
    if (newSelected.has(index)) {
      newSelected.delete(index);
    } else {
      newSelected.add(index);
    }
    setSelectedRows(newSelected);
    setAllSelected(newSelected.size === data.length);

    // 通知父组件
    if (onRowSelect) {
      onRowSelect(Array.from(newSelected).map(i => data[i]));
    }
  };

  const sortedData = getSortedData();

  const renderCell = (column: TableColumn<T>, row: T, index: number) => {
    const value = row[column.key as keyof T];
    const alignClass = {
      left: 'text-left',
      center: 'text-center',
      right: 'text-right'
    }[column.align || 'left'];

    return (
      <td
        key={String(column.key)}
        className={cn(
          'px-6 py-4 text-sm',
          alignClass,
          column.width && `w-[${column.width}px]`
        )}
      >
        {column.render ? column.render(value, row, index) : String(value ?? '')}
      </td>
    );
  };

  return (
    <div className={cn('w-full overflow-auto', className)}>
      <table className="w-full border-collapse">
        <thead className="bg-gray-50">
          <tr>
            {selectable && (
              <th className="w-12 px-4 py-3 text-left">
                <input
                  type="checkbox"
                  checked={allSelected}
                  onChange={handleSelectAll}
                  className="rounded border-gray-300"
                />
              </th>
            )}
            {columns.map((column) => (
              <th
                key={String(column.key)}
                className={cn(
                  'px-6 py-3 text-left text-sm font-semibold text-gray-900',
                  column.sortable && 'cursor-pointer hover:bg-gray-100',
                  {
                    'text-center': column.align === 'center',
                    'text-right': column.align === 'right'
                  }
                )}
                onClick={() => handleSort(column)}
              >
                <div className="flex items-center gap-2">
                  {column.title}
                  {column.sortable && (
                    <span className="text-gray-400">
                      {sortColumn === String(column.key) ? (
                        sortDirection === 'asc' ? '↑' : '↓'
                      ) : (
                        '↕'
                      )}
                    </span>
                  )}
                </div>
              </th>
            ))}
          </tr>
        </thead>
        <tbody className={cn('divide-y divide-gray-200', compact && 'text-xs')}>
          {loading ? (
            <tr>
              <td colSpan={selectable ? columns.length + 1 : columns.length}>
                <div className="flex items-center justify-center py-8">
                  <div className="h-6 w-6 animate-spin rounded-full border-2 border-blue-600 border-t-transparent" />
                  <span className="ml-2 text-sm text-gray-500">加载中...</span>
                </div>
              </td>
            </tr>
          ) : sortedData.length === 0 ? (
            <tr>
              <td colSpan={selectable ? columns.length + 1 : columns.length}>
                <div className="flex items-center justify-center py-8">
                  <span className="text-sm text-gray-500">{emptyText}</span>
                </div>
              </td>
            </tr>
          ) : (
            sortedData.map((row, rowIndex) => (
              <tr
                key={rowIndex}
                className={cn(
                  'transition-colors hover:bg-gray-50',
                  onRowClick && 'cursor-pointer',
                  selectedRows.has(rowIndex) && 'bg-blue-50'
                )}
                onClick={() => onRowClick?.(row, rowIndex)}
              >
                {selectable && (
                  <td className="w-12 px-4 py-4">
                    <input
                      type="checkbox"
                      checked={selectedRows.has(rowIndex)}
                      onChange={() => handleSelectRow(rowIndex)}
                      onClick={(e) => e.stopPropagation()}
                      className="rounded border-gray-300"
                    />
                  </td>
                )}
                {columns.map((column) => renderCell(column, row, rowIndex))}
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}

/**
 * 表格头部组件
 */
export function TableHeader({
  className,
  ...props
}: React.HTMLAttributes<HTMLTableSectionElement>) {
  return (
    <thead className={cn('[&_tr]:border-b', className)} {...props} />
  );
}

/**
 * 表格体组件
 */
export function TableBody({
  className,
  ...props
}: React.HTMLAttributes<HTMLTableSectionElement>) {
  return (
    <tbody className={cn('[&_tr:last-child]:border-0', className)} {...props} />
  );
}

/**
 * 表格行组件
 */
export function TableRow({
  className,
  ...props
}: React.HTMLAttributes<HTMLTableRowElement>) {
  return (
    <tr
      className={cn(
        'border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted',
        className
      )}
      {...props}
    />
  );
}

/**
 * 表格单元格组件
 */
export function TableCell({
  className,
  ...props
}: React.TdHTMLAttributes<HTMLTableCellElement>) {
  return (
    <td className={cn('p-4 align-middle [&:has([role=checkbox])]:pr-0', className)} {...props} />
  );
}
