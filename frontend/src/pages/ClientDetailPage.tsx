import React, { useEffect, useState } from 'react';
import { useParams, Routes, Route, NavLink, Navigate } from 'react-router-dom';
import { apiService } from '../services/api';
import { Client } from '../types';

import { ClientOverview } from './client/ClientOverview';
import { ClientRequirements } from './client/ClientRequirements';
import { ClientImplementation } from './client/ClientImplementation';
import { ClientDataSources } from './client/ClientDataSources';
import { ClientMappings } from './client/ClientMappings';
import { ClientRules } from './client/ClientRules';
import { ClientReconciliation } from './client/ClientReconciliation';
import { ClientExceptions } from './client/ClientExceptions';
import { ClientReports } from './client/ClientReports';
import { ClientUAT } from './client/ClientUAT';
import { ClientProductionReadiness } from './client/ClientProductionReadiness';

export function ClientDetailPage() {
  const { id } = useParams();
  const [client, setClient] = useState<Client | null>(null);

  useEffect(() => {
    if (id) apiService.getClient(id).then(c => { if(c) setClient(c); });
  }, [id]);

  if (!client) return <div className="text-slate-400">Loading client data...</div>;

  const tabs = [
    { name: 'Overview', path: '' },
    { name: 'Requirements', path: 'requirements' },
    { name: 'Implementation', path: 'implementation' },
    { name: 'Data Sources', path: 'sources' },
    { name: 'Mappings', path: 'mappings' },
    { name: 'Rules', path: 'rules' },
    { name: 'Reconciliation', path: 'reconciliation' },
    { name: 'Exceptions', path: 'exceptions' },
    { name: 'Reports', path: 'reports' },
    { name: 'UAT', path: 'uat' },
    { name: 'Readiness', path: 'readiness' }
  ];

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-start">
        <div>
          <h1 className="text-2xl font-bold text-slate-50">{client.name}</h1>
          <div className="flex items-center gap-4 mt-2 text-sm text-slate-400">
            <span>{client.industry}</span>
            <span>•</span>
            <span className="text-slate-300 font-medium">{client.contact_name}</span>
          </div>
        </div>
        <div className="px-3 py-1 rounded bg-indigo-500/10 text-indigo-400 text-sm font-medium border border-indigo-500/20">
          {client.status}
        </div>
      </div>

      <div className="border-b border-slate-800">
        <nav className="flex space-x-6 overflow-x-auto">
          {tabs.map((tab) => (
            <NavLink
              key={tab.name}
              to={tab.path}
              end={tab.path === ''}
              className={({ isActive }) =>
                `whitespace-nowrap py-3 px-1 border-b-2 font-medium text-sm transition-colors ${
                  isActive
                    ? 'border-indigo-500 text-indigo-400'
                    : 'border-transparent text-slate-400 hover:text-slate-200 hover:border-slate-600'
                }`
              }
            >
              {tab.name}
            </NavLink>
          ))}
        </nav>
      </div>

      <div className="mt-4 bg-slate-950 min-h-[500px]">
        <Routes>
          <Route path="" element={<ClientOverview />} />
          <Route path="requirements" element={<ClientRequirements />} />
          <Route path="implementation" element={<ClientImplementation />} />
          <Route path="sources" element={<ClientDataSources />} />
          <Route path="mappings" element={<ClientMappings />} />
          <Route path="rules" element={<ClientRules />} />
          <Route path="reconciliation" element={<ClientReconciliation />} />
          <Route path="exceptions" element={<ClientExceptions />} />
          <Route path="reports" element={<ClientReports />} />
          <Route path="uat" element={<ClientUAT />} />
          <Route path="readiness" element={<ClientProductionReadiness />} />
          <Route path="*" element={<Navigate to="" replace />} />
        </Routes>
      </div>
    </div>
  );
}
