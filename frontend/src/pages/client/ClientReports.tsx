import React from 'react';
import { Download, Plus } from 'lucide-react';
import { DataTable } from '../../components/DataTable';
import { StatusBadge } from '../../components/StatusBadge';

const reports = [
  { id: '1', name: 'Daily Reconciliation Summary', type: 'Reconciliation', date: '2023-10-25', status: 'Generated' },
  { id: '2', name: 'Monthly Exceptions Log', type: 'Exceptions', date: '2023-10-01', status: 'Generated' },
  { id: '3', name: 'UAT Sign-off Report', type: 'Compliance', date: '2023-09-15', status: 'Generated' },
];

export function ClientReports() {
  const columns = [
    { key: 'name', header: 'Report Name', render: (r: any) => <span className="font-medium text-slate-200">{r.name}</span> },
    { key: 'type', header: 'Type' },
    { key: 'date', header: 'Date Generated' },
    { key: 'status', header: 'Status', render: (r: any) => <StatusBadge status={r.status} type="success" /> },
    { key: 'dl', header: '', render: () => (
      <button className="text-slate-400 hover:text-indigo-400 transition-colors flex items-center gap-1 text-xs">
        <Download className="w-4 h-4" /> PDF
      </button>
    )}
  ];

  return (
    <div className="p-4 space-y-4">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-lg font-medium text-slate-200">Reports</h2>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded text-sm transition-colors">
          <Plus className="w-4 h-4" /> Generate Report
        </button>
      </div>
      <DataTable columns={columns} data={reports} />
    </div>
  );
}
