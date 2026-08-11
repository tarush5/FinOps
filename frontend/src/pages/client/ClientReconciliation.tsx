import React from 'react';
import { Play } from 'lucide-react';
import { DataTable } from '../../components/DataTable';
import { StatusBadge } from '../../components/StatusBadge';

const history = [
  { id: 'R-101', date: '2023-10-25 08:00 AM', status: 'Completed', matched: 4950, mismatched: 25, missing: 10, dupes: 0 },
  { id: 'R-100', date: '2023-10-24 08:00 AM', status: 'Completed', matched: 4800, mismatched: 15, missing: 5, dupes: 2 },
  { id: 'R-099', date: '2023-10-23 08:00 AM', status: 'Failed', matched: 0, mismatched: 0, missing: 0, dupes: 0 },
];

export function ClientReconciliation() {
  const columns = [
    { key: 'id', header: 'Run ID', render: (h: any) => <span className="text-indigo-400">{h.id}</span> },
    { key: 'date', header: 'Date' },
    { key: 'status', header: 'Status', render: (h: any) => <StatusBadge status={h.status} /> },
    { key: 'matched', header: 'Matched', render: (h: any) => <span className="text-emerald-500">{h.matched}</span> },
    { key: 'mismatched', header: 'Mismatched', render: (h: any) => <span className="text-rose-500">{h.mismatched}</span> },
    { key: 'missing', header: 'Missing', render: (h: any) => <span className="text-amber-500">{h.missing}</span> },
    { key: 'dupes', header: 'Duplicates' },
  ];

  return (
    <div className="p-4 space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-lg font-medium text-slate-200">Reconciliation Console</h2>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded font-medium text-sm transition-colors">
          <Play className="w-4 h-4" /> Run Reconciliation
        </button>
      </div>

      <div className="grid grid-cols-4 gap-4 mb-6">
        <div className="bg-slate-900 border border-slate-700 rounded p-4 text-center">
          <div className="text-sm text-slate-400 mb-1">Matched</div>
          <div className="text-2xl font-bold text-emerald-500">4,950</div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded p-4 text-center">
          <div className="text-sm text-slate-400 mb-1">Mismatched</div>
          <div className="text-2xl font-bold text-rose-500">25</div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded p-4 text-center">
          <div className="text-sm text-slate-400 mb-1">Missing</div>
          <div className="text-2xl font-bold text-amber-500">10</div>
        </div>
        <div className="bg-slate-900 border border-slate-700 rounded p-4 text-center">
          <div className="text-sm text-slate-400 mb-1">Match Rate</div>
          <div className="text-2xl font-bold text-slate-50">99.3%</div>
        </div>
      </div>

      <h3 className="text-md font-medium text-slate-200 mb-2">Run History</h3>
      <DataTable columns={columns} data={history} />
    </div>
  );
}
