import React from 'react';
import { DataTable } from '../../components/DataTable';
import { StatusBadge } from '../../components/StatusBadge';
import { Plus } from 'lucide-react';

const mockReqs = [
  { id: '1', code: 'REQ-001', title: 'Daily Bank Statement Ingestion', priority: 'High', status: 'Completed', owner: 'Alice', due_date: '2023-10-01' },
  { id: '2', code: 'REQ-002', title: 'Payment Gateway Integration', priority: 'High', status: 'In Progress', owner: 'Bob', due_date: '2023-10-15' },
  { id: '3', code: 'REQ-003', title: 'ERP Ledger Export', priority: 'Medium', status: 'Pending', owner: 'Charlie', due_date: '2023-10-20' },
  { id: '4', code: 'REQ-004', title: 'Fee Reconciliation Rule', priority: 'High', status: 'Completed', owner: 'Alice', due_date: '2023-09-25' },
  { id: '5', code: 'REQ-005', title: 'Multi-currency Support', priority: 'Medium', status: 'In Progress', owner: 'Bob', due_date: '2023-10-30' },
  { id: '6', code: 'REQ-006', title: 'Exception Workflow Setup', priority: 'High', status: 'Completed', owner: 'Alice', due_date: '2023-09-20' },
  { id: '7', code: 'REQ-007', title: 'Custom Reporting Dashboard', priority: 'Low', status: 'Pending', owner: 'Charlie', due_date: '2023-11-15' },
  { id: '8', code: 'REQ-008', title: 'UAT Sign-off', priority: 'High', status: 'Pending', owner: 'Bob', due_date: '2023-11-30' },
];

export function ClientRequirements() {
  const columns = [
    { key: 'code', header: 'Code', render: (r: any) => <span className="font-medium text-slate-200">{r.code}</span> },
    { key: 'title', header: 'Title' },
    { key: 'priority', header: 'Priority', render: (r: any) => <span className={`text-xs px-2 py-1 rounded ${r.priority === 'High' ? 'bg-rose-500/20 text-rose-400' : 'bg-slate-800 text-slate-300'}`}>{r.priority}</span> },
    { key: 'status', header: 'Status', render: (r: any) => <StatusBadge status={r.status} /> },
    { key: 'owner', header: 'Owner' },
    { key: 'due_date', header: 'Due Date' },
  ];

  return (
    <div className="p-4 space-y-4">
      <div className="flex justify-between items-center">
        <h2 className="text-lg font-medium text-slate-200">Requirements</h2>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-3 py-1.5 rounded text-sm transition-colors">
          <Plus className="w-4 h-4" /> Add Requirement
        </button>
      </div>
      <DataTable columns={columns} data={mockReqs} />
    </div>
  );
}
