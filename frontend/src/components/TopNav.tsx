import React from 'react';
import { Search, Bell, User as UserIcon } from 'lucide-react';
import { useAuth } from '../contexts/AuthContext';

export function TopNav() {
  const { user, logout } = useAuth();
  
  return (
    <div className="h-14 bg-slate-950 border-b border-slate-800 flex items-center justify-between px-6 sticky top-0 z-10">
      <div className="flex items-center text-sm text-slate-400">
        <span>Platform</span>
        <span className="mx-2">/</span>
        <span className="text-slate-200">Workspace</span>
      </div>
      
      <div className="flex items-center gap-4">
        <div className="relative">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input 
            type="text" 
            placeholder="Search anything..." 
            className="w-64 bg-slate-900 border border-slate-700 rounded-md py-1.5 pl-9 pr-3 text-sm text-slate-300 focus:outline-none focus:border-indigo-500"
          />
        </div>
        
        <button className="relative p-2 text-slate-400 hover:text-slate-200 transition-colors">
          <Bell className="w-5 h-5" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 bg-rose-500 rounded-full border border-slate-950"></span>
        </button>
        
        <div className="h-6 w-px bg-slate-800 mx-1"></div>
        
        <div className="flex items-center gap-3 cursor-pointer group">
          <div className="w-8 h-8 rounded-full bg-slate-800 flex items-center justify-center border border-slate-700 group-hover:border-slate-600 transition-colors">
            <UserIcon className="w-4 h-4 text-slate-400" />
          </div>
          <div className="flex flex-col">
            <span className="text-sm font-medium text-slate-200 leading-none mb-1">{user?.full_name || 'Admin'}</span>
            <span className="text-xs text-slate-500 leading-none cursor-pointer hover:text-indigo-400" onClick={logout}>Sign out</span>
          </div>
        </div>
      </div>
    </div>
  );
}
