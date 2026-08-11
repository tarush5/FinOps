import React from 'react';
import { mockExceptions } from '../services/api';
import { DataTable } from '../components/DataTable';
import { StatusBadge } from '../components/StatusBadge';

export function ExceptionsPage() {
  const columns = [
    { key: 'id', header: 'ID', render: (e: any) => <span className="font-mono text-indigo-400 text-xs">{e.id}</span> },
    { key: 'client_id', header: 'Client', render: (e: any) => <span className="font-medium text-slate-200">{e.client_id === 'c-1' ? 'ABC FinTech' : 'SecureLending'}</span> },
    { key: 'type', header: 'Exception Type' },
    { key: 'severity', header: 'Severity', render: (e: any) => (
      <span className={`text-xs px-2 py-1 rounded ${e.severity === 'High' ? 'bg-rose-500/20 text-rose-400' : 'bg-amber-500/20 text-amber-400'}`}>{e.severity}</span>
    )},
    { key: 'status', header: 'Status', render: (e: any) => <StatusBadge status={e.status} /> },
    { key: 'date', header: 'Date Detected' },
  ];

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-50">Global Exceptions Manager</h1>
      
      <div className="flex gap-4 p-4 bg-slate-900 border border-slate-700 rounded-lg">
        <div className="flex-1 text-center border-r border-slate-700">
          <div className="text-2xl font-bold text-rose-500">24</div>
          <div className="text-xs text-slate-400 uppercase tracking-wider">Open</div>
        </div>
        <div className="flex-1 text-center border-r border-slate-700">
          <div className="text-2xl font-bold text-amber-500">12</div>
          <div className="text-xs text-slate-400 uppercase tracking-wider">Investigating</div>
        </div>
        <div className="flex-1 text-center border-r border-slate-700">
          <div className="text-2xl font-bold text-emerald-500">145</div>
          <div className="text-xs text-slate-400 uppercase tracking-wider">Resolved (7d)</div>
        </div>
        <div className="flex-1 text-center">
          <div className="text-2xl font-bold text-indigo-500">5</div>
          <div className="text-xs text-slate-400 uppercase tracking-wider">Escalated</div>
        </div>
      </div>

      <div className="flex gap-2">
        <input type="text" placeholder="Filter by Client..." className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded px-3 py-1.5 focus:outline-none focus:border-indigo-500" />
        <select className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded px-3 py-1.5 focus:outline-none focus:border-indigo-500">
          <option>All Types</option>
          <option>Amount Mismatch</option>
          <option>Missing in Gateway</option>
        </select>
        <select className="bg-slate-900 border border-slate-700 text-slate-300 text-sm rounded px-3 py-1.5 focus:outline-none focus:border-indigo-500">
          <option>All Statuses</option>
          <option>Open</option>
          <option>Investigating</option>
        </select>
      </div>

      <DataTable columns={columns} data={mockExceptions} />
    </div>
  );
}
