import React from 'react';

type StatusType = 'success' | 'warning' | 'error' | 'info' | 'default';

interface StatusBadgeProps {
  status: string;
  type?: StatusType;
}

export function StatusBadge({ status, type = 'default' }: StatusBadgeProps) {
  const styles = {
    success: 'bg-emerald-500/10 text-emerald-500 border-emerald-500/20',
    warning: 'bg-amber-500/10 text-amber-500 border-amber-500/20',
    error: 'bg-rose-500/10 text-rose-500 border-rose-500/20',
    info: 'bg-sky-500/10 text-sky-500 border-sky-500/20',
    default: 'bg-slate-700/50 text-slate-300 border-slate-600',
  };

  const getAutoType = (s: string): StatusType => {
    const lower = s.toLowerCase();
    if (['active', 'completed', 'resolved', 'matched', 'pass'].includes(lower)) return 'success';
    if (['pending', 'in progress', 'investigating', 'warning'].includes(lower)) return 'warning';
    if (['failed', 'blocked', 'error', 'escalated', 'mismatched', 'missing'].includes(lower)) return 'error';
    if (['new', 'open'].includes(lower)) return 'info';
    return 'default';
  };

  const activeType = type !== 'default' ? type : getAutoType(status);

  return (
    <span className={`px-2.5 py-0.5 rounded-full text-xs font-medium border ${styles[activeType]}`}>
      {status}
    </span>
  );
}
