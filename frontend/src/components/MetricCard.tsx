import React from 'react';

interface MetricCardProps {
  title: string;
  value: string | number;
  icon: React.ReactNode;
  trend?: { value: number; isPositive: boolean };
}

export function MetricCard({ title, value, icon, trend }: MetricCardProps) {
  return (
    <div className="bg-slate-900 border border-slate-700 rounded-lg p-4 flex flex-col justify-between">
      <div className="flex justify-between items-center mb-4">
        <h3 className="text-sm font-medium text-slate-400">{title}</h3>
        <div className="text-slate-400">{icon}</div>
      </div>
      <div>
        <div className="text-2xl font-semibold text-slate-50">{value}</div>
        {trend && (
          <div className={`text-xs mt-2 ${trend.isPositive ? 'text-emerald-500' : 'text-rose-500'}`}>
            {trend.isPositive ? '↑' : '↓'} {Math.abs(trend.value)}% from last month
          </div>
        )}
      </div>
    </div>
  );
}
