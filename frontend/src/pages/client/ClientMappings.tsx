import React from 'react';
import { ArrowRight, Wand2, Plus } from 'lucide-react';

const mappings = [
  { id: 1, source: 'txn_id', target: 'transaction_reference', transform: 'None', status: 'Valid' },
  { id: 2, source: 'amount_cents', target: 'amount', transform: 'Divide by 100', status: 'Valid' },
  { id: 3, source: 'created_at', target: 'date', transform: 'Parse ISO-8601', status: 'Valid' },
  { id: 4, source: 'currency', target: 'currency_code', transform: 'Uppercase', status: 'Valid' },
  { id: 5, source: 'customer_email', target: 'metadata.email', transform: 'None', status: 'Warning' },
];

export function ClientMappings() {
  return (
    <div className="p-4 space-y-4">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-lg font-medium text-slate-200">Field Mappings</h2>
        <div className="flex gap-2">
          <button className="flex items-center gap-2 bg-slate-800 hover:bg-slate-700 text-slate-200 px-3 py-1.5 rounded text-sm transition-colors border border-slate-700">
            <Wand2 className="w-4 h-4 text-indigo-400" /> Auto-Suggest
          </button>
          <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded text-sm transition-colors">
            <Plus className="w-4 h-4" /> Add Mapping
          </button>
        </div>
      </div>

      <div className="bg-slate-900 border border-slate-700 rounded-lg overflow-hidden">
        <table className="w-full text-sm text-left">
          <thead className="text-xs text-slate-400 uppercase bg-slate-900/80 border-b border-slate-700">
            <tr>
              <th className="px-6 py-3 font-medium">Source Field</th>
              <th className="px-6 py-3 font-medium w-10"></th>
              <th className="px-6 py-3 font-medium">Target Field</th>
              <th className="px-6 py-3 font-medium">Transformation</th>
              <th className="px-6 py-3 font-medium text-right">Status</th>
            </tr>
          </thead>
          <tbody>
            {mappings.map(m => (
              <tr key={m.id} className="border-b border-slate-800 hover:bg-slate-800/50">
                <td className="px-6 py-4 text-slate-300 font-mono text-xs">{m.source}</td>
                <td className="px-6 py-4 text-slate-500"><ArrowRight className="w-4 h-4" /></td>
                <td className="px-6 py-4 text-indigo-400 font-mono text-xs">{m.target}</td>
                <td className="px-6 py-4 text-slate-400">{m.transform}</td>
                <td className="px-6 py-4 text-right">
                  <span className={`text-xs px-2 py-1 rounded ${m.status === 'Valid' ? 'bg-emerald-500/10 text-emerald-500' : 'bg-amber-500/10 text-amber-500'}`}>
                    {m.status}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
