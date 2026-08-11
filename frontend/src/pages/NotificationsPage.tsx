import React, { useState } from 'react';
import { Bell, CheckCircle2 } from 'lucide-react';

const mockNotifications = [
  { id: 1, title: 'Reconciliation Run Failed', message: 'Run R-198 for Global Payments failed due to missing Gateway data.', date: '1 hour ago', read: false },
  { id: 2, title: 'New High Severity Exception', message: 'Amount Mismatch ($10,000) detected for SecureLending.', date: '3 hours ago', read: false },
  { id: 3, title: 'UAT Sign-off Completed', message: 'Client ABC FinTech has signed off on UAT.', date: '1 day ago', read: true },
  { id: 4, title: 'System Maintenance', message: 'Scheduled maintenance will occur on Nov 10 at 02:00 AM UTC.', date: '2 days ago', read: true },
];

export function NotificationsPage() {
  const [notifs, setNotifs] = useState(mockNotifications);

  const markAllRead = () => {
    setNotifs(notifs.map(n => ({ ...n, read: true })));
  };

  const markRead = (id: number) => {
    setNotifs(notifs.map(n => n.id === id ? { ...n, read: true } : n));
  };

  return (
    <div className="space-y-6 max-w-4xl mx-auto">
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-slate-50 flex items-center gap-2">
          <Bell className="w-6 h-6 text-indigo-400" /> Notifications
        </h1>
        <button onClick={markAllRead} className="text-sm font-medium text-indigo-400 hover:text-indigo-300 transition-colors flex items-center gap-1">
          <CheckCircle2 className="w-4 h-4" /> Mark All Read
        </button>
      </div>

      <div className="bg-slate-900 border border-slate-700 rounded-lg overflow-hidden flex flex-col divide-y divide-slate-800">
        {notifs.map(n => (
          <div key={n.id} className={`p-4 hover:bg-slate-800/50 transition-colors flex justify-between items-start ${!n.read ? 'border-l-4 border-l-indigo-500 bg-slate-800/20' : 'pl-5'}`}>
            <div>
              <h4 className={`text-sm ${!n.read ? 'font-bold text-slate-50' : 'font-medium text-slate-300'}`}>{n.title}</h4>
              <p className={`text-sm mt-1 ${!n.read ? 'text-slate-300' : 'text-slate-400'}`}>{n.message}</p>
              <div className="text-xs text-slate-500 mt-2">{n.date}</div>
            </div>
            {!n.read && (
              <button onClick={() => markRead(n.id)} className="text-xs text-slate-400 hover:text-slate-200 border border-slate-700 rounded px-2 py-1 transition-colors">
                Mark Read
              </button>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
