import React from 'react';
import { ProgressBar } from '../../components/ProgressBar';
import { Edit2 } from 'lucide-react';

const phases = [
  { num: 1, name: 'Kickoff', owner: 'Alice', status: 'completed', pct: 100, dates: 'Oct 1 - Oct 3' },
  { num: 2, name: 'Requirements Gathering', owner: 'Bob', status: 'completed', pct: 100, dates: 'Oct 4 - Oct 10' },
  { num: 3, name: 'Data Mapping', owner: 'Charlie', status: 'completed', pct: 100, dates: 'Oct 11 - Oct 15' },
  { num: 4, name: 'System Configuration', owner: 'Alice', status: 'completed', pct: 100, dates: 'Oct 16 - Oct 20' },
  { num: 5, name: 'Integration Setup', owner: 'Bob', status: 'current', pct: 60, dates: 'Oct 21 - Oct 30' },
  { num: 6, name: 'Initial Testing', owner: 'Charlie', status: 'future', pct: 0, dates: 'Nov 1 - Nov 5' },
  { num: 7, name: 'UAT Preparation', owner: 'Alice', status: 'future', pct: 0, dates: 'Nov 6 - Nov 10' },
  { num: 8, name: 'UAT Execution', owner: 'Client', status: 'future', pct: 0, dates: 'Nov 11 - Nov 20' },
  { num: 9, name: 'Go-Live Readiness', owner: 'Bob', status: 'future', pct: 0, dates: 'Nov 21 - Nov 25' },
  { num: 10, name: 'Production Deployment', owner: 'Alice', status: 'future', pct: 0, dates: 'Nov 26 - Nov 28' },
  { num: 11, name: 'Post-Live Support', owner: 'Charlie', status: 'future', pct: 0, dates: 'Nov 29 - Dec 15' },
  { num: 12, name: 'Project Closure', owner: 'Alice', status: 'future', pct: 0, dates: 'Dec 16 - Dec 20' },
];

export function ClientImplementation() {
  return (
    <div className="p-4 space-y-6">
      <div className="bg-slate-900 border border-slate-700 p-4 rounded-lg">
        <h2 className="text-lg font-medium text-slate-200 mb-2">Overall Progress</h2>
        <ProgressBar progress={80} label="Implementation Completion" className="mb-2" />
      </div>
      
      <div className="space-y-4">
        {phases.map(p => {
          let color = 'border-slate-700 bg-slate-900/50';
          let statusText = 'text-slate-400';
          if (p.status === 'completed') { color = 'border-emerald-500/50 bg-emerald-500/5'; statusText = 'text-emerald-500'; }
          if (p.status === 'current') { color = 'border-indigo-500/50 bg-indigo-500/10 border-l-4 border-l-indigo-500'; statusText = 'text-indigo-400'; }
          if (p.status === 'blocked') { color = 'border-rose-500/50 bg-rose-500/5'; statusText = 'text-rose-500'; }

          return (
            <div key={p.num} className={`p-4 rounded-lg border ${color} flex items-center justify-between`}>
              <div className="flex items-center gap-4">
                <div className="w-8 h-8 rounded-full bg-slate-800 flex items-center justify-center font-bold text-slate-300">
                  {p.num}
                </div>
                <div>
                  <h4 className="font-medium text-slate-200">{p.name}</h4>
                  <div className="text-xs text-slate-400 flex gap-3 mt-1">
                    <span>Owner: {p.owner}</span>
                    <span>•</span>
                    <span>{p.dates}</span>
                  </div>
                </div>
              </div>
              <div className="flex items-center gap-6">
                <div className="text-right">
                  <div className={`text-sm font-medium capitalize ${statusText}`}>{p.status}</div>
                  <div className="text-xs text-slate-400">{p.pct}%</div>
                </div>
                <button className="text-slate-500 hover:text-slate-300 transition-colors">
                  <Edit2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
