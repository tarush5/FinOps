import React, { useEffect, useState } from 'react';
import { MetricCard } from '../components/MetricCard';
import { Users, Activity, CheckCircle, AlertTriangle, Cpu, TrendingUp } from 'lucide-react';
import { apiService } from '../services/api';
import { DashboardSummary } from '../types';

export function DashboardPage() {
  const [data, setData] = useState<DashboardSummary | null>(null);

  useEffect(() => {
    apiService.getDashboard().then(setData);
  }, []);

  if (!data) return <div className="text-slate-400">Loading...</div>;

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-slate-50">Executive Dashboard</h1>
        <div className="flex gap-2">
          <select className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded-md px-3 py-1.5 focus:outline-none focus:border-indigo-500">
            <option>Last 30 Days</option>
            <option>Last Quarter</option>
            <option>Year to Date</option>
          </select>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <MetricCard title="Total Clients" value={data.total_clients} icon={<Users className="w-5 h-5" />} trend={{ value: 12, isPositive: true }} />
        <MetricCard title="Active Implementations" value={data.active_implementations} icon={<Activity className="w-5 h-5" />} />
        <MetricCard title="Transactions Processed" value={data.transactions_processed.toLocaleString()} icon={<TrendingUp className="w-5 h-5" />} trend={{ value: 5.4, isPositive: true }} />
        <MetricCard title="Overall Match Rate" value={`${data.match_rate}%`} icon={<CheckCircle className="w-5 h-5 text-emerald-500" />} />
        <MetricCard title="Exception Rate" value={`${data.exception_rate}%`} icon={<AlertTriangle className="w-5 h-5 text-rose-500" />} trend={{ value: 0.2, isPositive: false }} />
        <MetricCard title="Automation Rate" value={`${data.automation_rate}%`} icon={<Cpu className="w-5 h-5 text-indigo-500" />} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mt-6">
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-4 h-80 flex items-center justify-center text-slate-500">
          [Match Rate Trend Chart - Placeholder]
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-4 h-80 flex items-center justify-center text-slate-500">
          [Exceptions by Type - Placeholder]
        </div>
      </div>
    </div>
  );
}
