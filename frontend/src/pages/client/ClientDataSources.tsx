import React from 'react';
import { Database, Plus } from 'lucide-react';

const sources = [
  { id: 1, name: 'Bank Statement (CSV)', provider: 'Chase Bank', freq: 'Daily', lastSync: '2 hours ago', status: 'Active' },
  { id: 2, name: 'Payment Gateway', provider: 'Stripe API', freq: 'Hourly', lastSync: '15 mins ago', status: 'Active' },
  { id: 3, name: 'ERP Ledger', provider: 'NetSuite', freq: 'Daily', lastSync: '1 day ago', status: 'Warning' },
];

export function ClientDataSources() {
  return (
    <div className="p-4 space-y-4">
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-lg font-medium text-slate-200">Data Sources</h2>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded text-sm transition-colors">
          <Plus className="w-4 h-4" /> Add Source
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {sources.map(s => (
          <div key={s.id} className="bg-slate-900 border border-slate-700 rounded-lg p-5">
            <div className="flex justify-between items-start mb-4">
              <div className="p-2 bg-slate-800 rounded">
                <Database className="w-5 h-5 text-indigo-400" />
              </div>
              <span className={`text-xs px-2 py-1 rounded-full border ${s.status === 'Active' ? 'bg-emerald-500/10 text-emerald-500 border-emerald-500/20' : 'bg-amber-500/10 text-amber-500 border-amber-500/20'}`}>
                {s.status}
              </span>
            </div>
            <h3 className="font-medium text-slate-200">{s.name}</h3>
            <p className="text-sm text-slate-400 mb-4">{s.provider}</p>
            <div className="space-y-2 text-sm text-slate-300">
              <div className="flex justify-between">
                <span className="text-slate-500">Frequency:</span>
                <span>{s.freq}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-500">Last Sync:</span>
                <span>{s.lastSync}</span>
              </div>
            </div>
            <button className="mt-4 w-full py-2 text-sm text-slate-300 border border-slate-700 rounded hover:bg-slate-800 transition-colors">
              Configure
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
