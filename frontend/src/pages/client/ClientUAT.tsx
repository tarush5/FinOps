import React from 'react';
import { ProgressBar } from '../../components/ProgressBar';
import { DataTable } from '../../components/DataTable';
import { Plus } from 'lucide-react';

const cases = [
  { id: 'TC-01', scenario: 'Successful exact match', expected: 'Matched', actual: 'Matched', status: 'Pass', tester: 'Alice' },
  { id: 'TC-02', scenario: 'Tolerance threshold variance', expected: 'Matched', actual: 'Matched', status: 'Pass', tester: 'Alice' },
  { id: 'TC-03', scenario: 'Missing transaction in gateway', expected: 'Exception', actual: 'Exception', status: 'Pass', tester: 'Bob' },
  { id: 'TC-04', scenario: 'Multi-currency conversion', expected: 'Matched', actual: 'Amount Mismatch', status: 'Fail', tester: 'Bob' },
  { id: 'TC-05', scenario: 'Duplicate transaction detection', expected: 'Exception', actual: '-', status: 'Pending', tester: 'Charlie' },
];

export function ClientUAT() {
  const columns = [
    { key: 'id', header: 'TC ID', render: (c: any) => <span className="font-mono text-xs text-indigo-400">{c.id}</span> },
    { key: 'scenario', header: 'Scenario', render: (c: any) => <span className="text-slate-200">{c.scenario}</span> },
    { key: 'expected', header: 'Expected' },
    { key: 'actual', header: 'Actual' },
    { key: 'tester', header: 'Tester' },
    { key: 'status', header: 'Status', render: (c: any) => (
      <span className={`text-xs px-2 py-1 rounded ${c.status === 'Pass' ? 'bg-emerald-500/20 text-emerald-400' : c.status === 'Fail' ? 'bg-rose-500/20 text-rose-400' : 'bg-slate-800 text-slate-400'}`}>
        {c.status}
      </span>
    )},
    { key: 'actions', header: 'Actions', render: () => (
      <div className="flex gap-2">
        <button className="text-xs px-2 py-1 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 rounded hover:bg-emerald-500/20 transition-colors">Pass</button>
        <button className="text-xs px-2 py-1 bg-rose-500/10 text-rose-500 border border-rose-500/20 rounded hover:bg-rose-500/20 transition-colors">Fail</button>
      </div>
    )}
  ];

  return (
    <div className="p-4 space-y-6">
      <div className="bg-slate-900 border border-slate-700 p-4 rounded-lg">
        <h2 className="text-lg font-medium text-slate-200 mb-2">UAT Progress</h2>
        <ProgressBar progress={60} label="Test Execution" />
        <div className="flex gap-4 mt-4 text-sm">
          <span className="text-slate-400">Total: <span className="text-slate-200">5</span></span>
          <span className="text-emerald-500">Pass: 3</span>
          <span className="text-rose-500">Fail: 1</span>
          <span className="text-slate-500">Pending: 1</span>
        </div>
      </div>

      <div className="flex justify-between items-center">
        <h3 className="text-md font-medium text-slate-200">Test Cases</h3>
        <button className="flex items-center gap-2 bg-slate-800 hover:bg-slate-700 text-slate-200 px-3 py-1.5 rounded text-sm transition-colors border border-slate-700">
          <Plus className="w-4 h-4" /> Add Test Case
        </button>
      </div>

      <DataTable columns={columns} data={cases} />
    </div>
  );
}
