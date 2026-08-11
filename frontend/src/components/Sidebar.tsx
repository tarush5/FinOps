import React from 'react';
import { NavLink } from 'react-router-dom';
import { 
  LayoutDashboard, Users, Upload, CheckSquare, 
  AlertTriangle, FileText, Activity, Bell, Settings
} from 'lucide-react';

export function Sidebar() {
  const navItems = [
    { section: 'OVERVIEW' },
    { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
    { section: 'CLIENTS' },
    { name: 'Clients', path: '/clients', icon: Users },
    { section: 'DATA' },
    { name: 'Data Upload', path: '/upload', icon: Upload },
    { section: 'RECONCILIATION' },
    { name: 'Reconciliation', path: '/reconciliation', icon: CheckSquare },
    { name: 'Exceptions', path: '/exceptions', icon: AlertTriangle },
    { section: 'REPORTS' },
    { name: 'Reports', path: '/reports', icon: FileText },
    { section: 'SYSTEM' },
    { name: 'Audit Logs', path: '/audit', icon: Activity },
    { name: 'Notifications', path: '/notifications', icon: Bell },
    { name: 'Settings', path: '/settings', icon: Settings },
  ];

  return (
    <div className="w-64 bg-slate-950 border-r border-slate-800 h-screen flex flex-col flex-shrink-0">
      <div className="p-4 border-b border-slate-800 flex items-center gap-2">
        <div className="w-8 h-8 bg-indigo-500 rounded flex items-center justify-center font-bold text-white">
          FF
        </div>
        <span className="text-lg font-semibold text-slate-50 tracking-tight">FinOpsFlow</span>
      </div>
      <div className="flex-1 overflow-y-auto py-4">
        <nav className="space-y-1">
          {navItems.map((item, idx) => {
            if (item.section) {
              return (
                <div key={idx} className="px-4 pt-4 pb-2 text-xs font-semibold text-slate-500 tracking-wider">
                  {item.section}
                </div>
              );
            }
            const Icon = item.icon!;
            return (
              <NavLink
                key={item.path}
                to={item.path!}
                className={({ isActive }) =>
                  `flex items-center gap-3 px-4 py-2 text-sm font-medium transition-colors border-l-2 ${
                    isActive
                      ? 'border-indigo-500 bg-slate-900 text-indigo-400'
                      : 'border-transparent text-slate-400 hover:bg-slate-900/50 hover:text-slate-200'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                {item.name}
              </NavLink>
            );
          })}
        </nav>
      </div>
    </div>
  );
}
