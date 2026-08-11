import React, { useState } from 'react';
import { Upload, File, CheckCircle2, ArrowRight } from 'lucide-react';

export function DataUploadPage() {
  const [step, setStep] = useState(1);

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-50">Data Upload Tool</h1>
      
      {step === 1 && (
        <div className="space-y-6">
          <div className="max-w-md">
            <label className="block text-sm font-medium text-slate-300 mb-2">Select Client</label>
            <select className="w-full bg-slate-900 border border-slate-700 rounded-md py-2 px-3 text-sm text-slate-300 focus:outline-none focus:border-indigo-500">
              <option>ABC FinTech</option>
              <option>SecureLending</option>
            </select>
          </div>

          <div 
            onClick={() => setStep(2)}
            className="border-2 border-dashed border-indigo-500/50 rounded-lg p-16 flex flex-col items-center justify-center text-center bg-indigo-500/5 hover:bg-indigo-500/10 transition-colors cursor-pointer"
          >
            <div className="w-16 h-16 bg-slate-900 border border-slate-700 rounded-full flex items-center justify-center mb-4">
              <Upload className="w-8 h-8 text-indigo-400" />
            </div>
            <h3 className="text-lg font-medium text-slate-200">Drag and drop files here to upload</h3>
            <p className="text-sm text-slate-400 mt-2 max-w-sm">Support for CSV, Excel (.xlsx), and JSON. Maximum file size: 50MB.</p>
            <button className="mt-6 px-4 py-2 bg-indigo-600 rounded-md text-sm font-medium text-white hover:bg-indigo-700 transition-colors">
              Browse Files
            </button>
          </div>
        </div>
      )}

      {step === 2 && (
        <div className="space-y-6">
          <div className="flex items-center gap-4 p-4 bg-emerald-500/10 border border-emerald-500/20 rounded-lg text-emerald-400">
            <CheckCircle2 className="w-6 h-6" />
            <div>
              <h3 className="font-medium">File Uploaded Successfully</h3>
              <p className="text-sm opacity-80">bank_statement_oct2023.csv (2.4 MB) • 14,230 rows detected</p>
            </div>
          </div>

          <div className="bg-slate-900 border border-slate-700 rounded-lg overflow-hidden">
            <div className="p-4 border-b border-slate-800 flex justify-between items-center">
              <h3 className="font-medium text-slate-200">Data Preview & Validation</h3>
              <div className="flex gap-2">
                <span className="text-xs px-2 py-1 bg-emerald-500/10 text-emerald-500 rounded border border-emerald-500/20">Valid: 14,230</span>
                <span className="text-xs px-2 py-1 bg-slate-800 text-slate-400 rounded border border-slate-700">Invalid: 0</span>
              </div>
            </div>
            <div className="overflow-x-auto">
              <table className="w-full text-sm text-left whitespace-nowrap">
                <thead className="text-xs text-slate-400 uppercase bg-slate-900/80 border-b border-slate-700">
                  <tr>
                    <th className="px-6 py-3 font-medium">Txn ID <div className="text-[10px] text-indigo-400 normal-case mt-1">String</div></th>
                    <th className="px-6 py-3 font-medium">Date <div className="text-[10px] text-indigo-400 normal-case mt-1">Date (ISO)</div></th>
                    <th className="px-6 py-3 font-medium">Amount <div className="text-[10px] text-indigo-400 normal-case mt-1">Decimal</div></th>
                    <th className="px-6 py-3 font-medium">Description <div className="text-[10px] text-indigo-400 normal-case mt-1">String</div></th>
                  </tr>
                </thead>
                <tbody className="text-slate-300 font-mono text-xs">
                  <tr className="border-b border-slate-800">
                    <td className="px-6 py-3">TX-1001</td><td className="px-6 py-3">2023-10-01</td><td className="px-6 py-3">150.00</td><td className="px-6 py-3">Stripe Payout</td>
                  </tr>
                  <tr className="border-b border-slate-800">
                    <td className="px-6 py-3">TX-1002</td><td className="px-6 py-3">2023-10-01</td><td className="px-6 py-3">-25.00</td><td className="px-6 py-3">Fee</td>
                  </tr>
                  <tr>
                    <td className="px-6 py-3">TX-1003</td><td className="px-6 py-3">2023-10-02</td><td className="px-6 py-3">450.00</td><td className="px-6 py-3">Stripe Payout</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>

          <div className="flex justify-end gap-3">
            <button onClick={() => setStep(1)} className="px-4 py-2 border border-slate-700 text-slate-300 rounded text-sm font-medium hover:bg-slate-800 transition-colors">
              Cancel
            </button>
            <button className="flex items-center gap-2 px-4 py-2 bg-indigo-600 text-white rounded text-sm font-medium hover:bg-indigo-700 transition-colors">
              Transform & Load <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
