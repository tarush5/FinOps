import React from 'react';
import { Check, X, ShieldAlert } from 'lucide-react';

const checks = [
  { id: 1, name: 'Requirements approved', status: true, critical: true },
  { id: 2, name: 'Data mappings approved', status: true, critical: true },
  { id: 3, name: 'Validation passed', status: true, critical: true },
  { id: 4, name: 'Business rules approved', status: true, critical: true },
  { id: 5, name: 'Reconciliation tested', status: true, critical: true },
  { id: 6, name: 'UAT completed', status: false, critical: true },
  { id: 7, name: 'Exceptions resolved', status: false, critical: true },
  { id: 8, name: 'Reports verified', status: true, critical: false },
  { id: 9, name: 'Access controls verified', status: true, critical: true },
  { id: 10, name: 'Audit logging verified', status: true, critical: false },
];

export function ClientProductionReadiness() {
  const isReady = checks.filter(c => c.critical).every(c => c.status);

  return (
    <div className="p-4 space-y-6 max-w-3xl">
      <div className="flex justify-between items-center p-6 bg-slate-900 border border-slate-700 rounded-lg">
        <div>
          <h2 className="text-xl font-bold text-slate-50 mb-1">Production Readiness</h2>
          <p className="text-sm text-slate-400">Complete all critical checks to enable Go-Live.</p>
        </div>
        <div className="text-right">
          <div className={`text-lg font-bold mb-2 ${isReady ? 'text-emerald-500' : 'text-amber-500'}`}>
            {isReady ? 'READY FOR PRODUCTION' : 'NOT READY'}
          </div>
          <button 
            disabled={!isReady}
            className={`px-6 py-2 rounded font-medium transition-colors ${isReady ? 'bg-emerald-600 hover:bg-emerald-700 text-white' : 'bg-slate-800 text-slate-500 cursor-not-allowed'}`}
          >
            Go-Live
          </button>
        </div>
      </div>

      <div className="bg-slate-900 border border-slate-700 rounded-lg overflow-hidden">
        <div className="p-4 border-b border-slate-800 bg-slate-900/50">
          <h3 className="font-medium text-slate-200">Readiness Checklist</h3>
        </div>
        <div className="divide-y divide-slate-800">
          {checks.map(c => (
            <div key={c.id} className="p-4 flex items-center justify-between hover:bg-slate-800/30">
              <div className="flex items-center gap-3">
                {c.status ? (
                  <div className="w-6 h-6 rounded-full bg-emerald-500/20 text-emerald-500 flex items-center justify-center">
                    <Check className="w-4 h-4" />
                  </div>
                ) : (
                  <div className="w-6 h-6 rounded-full bg-slate-800 text-slate-500 flex items-center justify-center border border-slate-700">
                    <X className="w-4 h-4" />
                  </div>
                )}
                <span className={`text-sm ${c.status ? 'text-slate-300' : 'text-slate-400'}`}>{c.name}</span>
                {c.critical && <span className="text-[10px] uppercase bg-rose-500/10 text-rose-400 px-1.5 py-0.5 rounded border border-rose-500/20">Critical</span>}
              </div>
              {!c.status && c.critical && (
                <div className="text-amber-500 text-xs flex items-center gap-1">
                  <ShieldAlert className="w-3 h-3" /> Blocking Go-Live
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
