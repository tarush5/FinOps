import React from 'react';
import { DataTable } from '../components/DataTable';

const mockLogs = [
  { id: '1', timestamp: '2023-11-05 10:23:11', user: 'Admin User', action: 'Update', entity_type: 'Client', entity_id: 'c-1', details: 'Updated implementation status to 80%' },
  { id: '2', timestamp: '2023-11-05 09:15:00', user: 'System', action: 'Execute', entity_type: 'Reconciliation', entity_id: 'R-101', details: 'Started auto-reconciliation run' },
  { id: '3', timestamp: '2023-11-04 16:45:22', user: 'Jane Doe', action: 'Create', entity_type: 'BusinessRule', entity_id: 'br-12', details: 'Created exact match rule' },
  { id: '4', timestamp: '2023-11-04 14:30:00', user: 'Jane Doe', action: 'Resolve', entity_type: 'Exception', entity_id: 'e-45', details: 'Resolved exception with manual match' },
];

export function AuditLogsPage() {
  const columns = [
    { key: 'timestamp', header: 'Timestamp', render: (l: any) => <span className="text-slate-400 font-mono text-xs">{l.timestamp}</span> },
    { key: 'user', header: 'User', render: (l: any) => <span className="font-medium text-slate-200">{l.user}</span> },
    { key: 'action', header: 'Action', render: (l: any) => (
      <span className={`text-xs px-2 py-1 rounded border ${l.action === 'Create' ? 'bg-emerald-500/10 text-emerald-500 border-emerald-500/20' : l.action === 'Update' ? 'bg-sky-500/10 text-sky-500 border-sky-500/20' : l.action === 'Execute' ? 'bg-indigo-500/10 text-indigo-400 border-indigo-500/20' : 'bg-slate-800 text-slate-300 border-slate-700'}`}>{l.action}</span>
    )},
    { key: 'entity_type', header: 'Entity Type' },
    { key: 'entity_id', header: 'Entity ID', render: (l: any) => <span className="font-mono text-xs text-slate-400">{l.entity_id}</span> },
    { key: 'details', header: 'Details', render: (l: any) => <span className="text-slate-400 truncate max-w-xs block">{l.details}</span> },
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-slate-50">Audit Logs</h1>
        <div className="flex gap-2">
          <select className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded px-3 py-1.5 focus:outline-none focus:border-indigo-500">
            <option>All Entities</option>
            <option>Client</option>
            <option>Reconciliation</option>
            <option>Exception</option>
          </select>
          <select className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded px-3 py-1.5 focus:outline-none focus:border-indigo-500">
            <option>Last 7 Days</option>
            <option>Last 30 Days</option>
          </select>
        </div>
      </div>
      <DataTable columns={columns} data={mockLogs} />
    </div>
  );
}
