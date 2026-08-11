import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { DataTable } from '../components/DataTable';
import { StatusBadge } from '../components/StatusBadge';
import { ProgressBar } from '../components/ProgressBar';
import { apiService } from '../services/api';
import { Client } from '../types';
import { Plus } from 'lucide-react';

export function ClientsPage() {
  const [clients, setClients] = useState<Client[]>([]);
  const navigate = useNavigate();

  useEffect(() => {
    apiService.getClients().then(setClients);
  }, []);

  const columns = [
    { key: 'name', header: 'Company Name', render: (c: Client) => <span className="font-medium text-slate-200">{c.name}</span> },
    { key: 'industry', header: 'Industry' },
    { key: 'status', header: 'Status', render: (c: Client) => <StatusBadge status={c.status} /> },
    { key: 'contact_name', header: 'Primary Contact' },
    { key: 'implementation_progress', header: 'Progress', render: (c: Client) => <ProgressBar progress={c.implementation_progress} /> },
    { key: 'match_rate', header: 'Match Rate', render: (c: Client) => `${c.match_rate}%` }
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-2xl font-bold text-slate-50">Clients</h1>
          <p className="text-sm text-slate-400 mt-1">Manage organizations and implementation status</p>
        </div>
        <button className="flex items-center gap-2 bg-indigo-600 hover:bg-indigo-700 text-white px-4 py-2 rounded-md text-sm font-medium transition-colors">
          <Plus className="w-4 h-4" />
          Add Client
        </button>
      </div>
      
      <DataTable 
        columns={columns} 
        data={clients} 
        onRowClick={(client) => navigate(`/clients/${client.id}`)}
      />
    </div>
  );
}
