import React from 'react';
import { MetricCard } from '../../components/MetricCard';
import { Activity, CheckCircle, AlertTriangle, Cpu } from 'lucide-react';

export function ClientOverview() {
  return (
    <div className="space-y-6 p-4">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <MetricCard title="Transactions" value="24,500" icon={<Activity className="w-5 h-5 text-indigo-500" />} />
        <MetricCard title="Match Rate" value="98.5%" icon={<CheckCircle className="w-5 h-5 text-emerald-500" />} trend={{ value: 2.1, isPositive: true }} />
        <MetricCard title="Exceptions" value="12" icon={<AlertTriangle className="w-5 h-5 text-rose-500" />} trend={{ value: 5, isPositive: false }} />
        <MetricCard title="Implementation" value="80%" icon={<Cpu className="w-5 h-5 text-sky-500" />} />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-4">
          <h3 className="text-lg font-medium text-slate-200 mb-4">Recent Activity</h3>
          <div className="space-y-4">
            {[1, 2, 3].map(i => (
              <div key={i} className="flex gap-4">
                <div className="w-2 h-2 mt-2 rounded-full bg-indigo-500"></div>
                <div>
                  <p className="text-sm font-medium text-slate-200">Reconciliation Run Completed</p>
                  <p className="text-xs text-slate-400">2 hours ago by System</p>
                </div>
              </div>
            ))}
          </div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-4">
          <h3 className="text-lg font-medium text-slate-200 mb-4">Data Sources Status</h3>
          <div className="space-y-3">
            {['Bank Statement', 'Payment Gateway', 'ERP Ledger'].map(src => (
              <div key={src} className="flex justify-between items-center p-3 bg-slate-950 rounded border border-slate-800">
                <span className="text-sm font-medium text-slate-200">{src}</span>
                <span className="px-2 py-1 text-xs font-medium rounded-full bg-emerald-500/10 text-emerald-500 border border-emerald-500/20">Active</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
