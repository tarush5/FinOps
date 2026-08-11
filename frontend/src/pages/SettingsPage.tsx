import React from 'react';

export function SettingsPage() {
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-slate-50">Settings</h1>
      <div className="bg-slate-900 border border-slate-700 rounded-lg p-6">
        <h3 className="text-lg font-medium text-slate-200 mb-4">Profile Settings</h3>
        <div className="text-slate-400 text-sm">Update your personal information and preferences.</div>
      </div>
    </div>
  );
}
