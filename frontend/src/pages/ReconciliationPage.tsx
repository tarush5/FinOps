import React from 'react';
import { DataTable } from '../components/DataTable';
import { StatusBadge } from '../components/StatusBadge';

const runs = [
  { id: 'R-200', client: 'ABC FinTech', date: '2023-11-05 08:00 AM', status: 'Completed', matchRate: '99.5%', exceptions: 25 },
  { id: 'R-199', client: 'SecureLending', date: '2023-11-05 07:30 AM', status: 'Completed', matchRate: '100%', exceptions: 0 },
  { id: 'R-198', client: 'Global Payments', date: '2023-11-04 18:00 PM', status: 'Failed', matchRate: '0%', exceptions: 0 },
];

export function ReconciliationPage() {
  const columns = [
    { key: 'id', header: 'Run ID', render: (r: any) => <span className="font-mono text-indigo-400 text-xs">{r.id}</span> },
    { key: 'client', header: 'Client', render: (r: any) => <span className="font-medium text-slate-200">{r.client}</span> },
    { key: 'date', header: 'Date & Time' },
    { key: 'status', header: 'Status', render: (r: any) => <StatusBadge status={r.status} /> },
    { key: 'matchRate', header: 'Match Rate', render: (r: any) => <span className={`font-medium ${r.matchRate === '100%' ? 'text-emerald-500' : r.matchRate === '0%' ? 'text-rose-500' : 'text-slate-200'}`}>{r.matchRate}</span> },
    { key: 'exceptions', header: 'Exceptions', render: (r: any) => <span className={`${r.exceptions > 0 ? 'text-rose-500' : 'text-slate-400'}`}>{r.exceptions}</span> },
  ];

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-50">Global Reconciliation</h1>
      
      <div className="grid grid-cols-3 gap-4 mb-6">
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-5">
          <div className="text-sm text-slate-400 mb-2">Runs Today</div>
          <div className="text-3xl font-bold text-slate-50">14</div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-5">
          <div className="text-sm text-slate-400 mb-2">Avg Match Rate</div>
          <div className="text-3xl font-bold text-emerald-500">98.2%</div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded-lg p-5">
          <div className="text-sm text-slate-400 mb-2">Total Exceptions</div>
          <div className="text-3xl font-bold text-rose-500">89</div>
        </div>
      </div>

      <h3 className="text-lg font-medium text-slate-200">Recent Runs</h3>
      <DataTable columns={columns} data={runs} />
    </div>
  );
}
