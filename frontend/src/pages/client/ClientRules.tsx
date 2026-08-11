import React from 'react';
import { DataTable } from '../../components/DataTable';
import { Plus } from 'lucide-react';

const rules = [
  { id: '1', name: 'Exact Match on Amount & ID', type: '1-to-1', field: 'Amount, Ref', condition: 'Equals', threshold: '0', active: true },
  { id: '2', name: 'Tolerance Match', type: '1-to-1', field: 'Amount', condition: 'Within Tolerance', threshold: '± 0.05', active: true },
  { id: '3', name: 'Many-to-1 Gateway Settlement', type: 'Many-to-1', field: 'Date, Amount', condition: 'Sum Equals', threshold: '0', active: false },
  { id: '4', name: 'Exclude Internal Transfers', type: 'Filter', field: 'Description', condition: 'Contains', threshold: '"Internal"', active: true },
];

export function ClientRules() {
  const columns = [
    { key: 'name', header: 'Rule Name', render: (r: any) => <span className="font-medium text-slate-200">{r.name}</span> },
    { key: 'type', header: 'Type' },
    { key: 'field', header: 'Fields' },
    { key: 'condition', header: 'Condition' },
    { key: 'threshold', header: 'Threshold' },
    { key: 'active', header: 'Active', render: (r: any) => (
      <div className={`w-10 h-5 rounded-full p-1 cursor-pointer transition-colors ${r.active ? 'bg-emerald-500' : 'bg-slate-700'}`}>
        <div className={`w-3 h-3 bg-white rounded-full transition-transform ${r.active ? 'translate-x-5' : 'translate-x-0'}`} />
      </div>
    )}
  ];

  return (
    <div className="p-4 space-y-4">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-lg font-medium text-slate-200">Business Rules</h2>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded text-sm transition-colors">
          <Plus className="w-4 h-4" /> Add Rule
        </button>
      </div>
      <DataTable columns={columns} data={rules} />
    </div>
  );
}
