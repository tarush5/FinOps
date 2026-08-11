import axios from 'axios';
import { Client, DashboardSummary, Exception } from '../types';

// Mock Data
export const mockClients: Client[] = [
  { id: 'c-1', name: 'ABC FinTech', industry: 'Financial Services', status: 'Active', contact_name: 'Jane Doe', implementation_progress: 80, match_rate: 98.5 },
  { id: 'c-2', name: 'Global Payments', industry: 'Payments', status: 'Implementation', contact_name: 'John Smith', implementation_progress: 45, match_rate: 0 },
  { id: 'c-3', name: 'SecureLending', industry: 'Lending', status: 'Active', contact_name: 'Alice Johnson', implementation_progress: 100, match_rate: 99.2 },
  { id: 'c-4', name: 'NeoBank', industry: 'Banking', status: 'Onboarding', contact_name: 'Bob Wilson', implementation_progress: 10, match_rate: 0 },
];

export const mockExceptions: Exception[] = [
  { id: 'e-1', client_id: 'c-1', type: 'Amount Mismatch', severity: 'High', status: 'Open', date: '2023-11-01T10:00:00Z', details: 'Txn 12345 variance $50' },
  { id: 'e-2', client_id: 'c-3', type: 'Missing in Gateway', severity: 'Medium', status: 'Investigating', date: '2023-11-02T11:00:00Z', details: 'Txn 99882 not found' },
];

export const mockDashboard: DashboardSummary = {
  total_clients: 4,
  active_implementations: 2,
  transactions_processed: 1250000,
  match_rate: 98.8,
  exception_rate: 1.2,
  automation_rate: 95.5
};

const api = axios.create({
  baseURL: '/api'
});

api.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export const apiService = {
  // MOCK WRAPPERS
  getDashboard: async () => mockDashboard,
  getClients: async () => mockClients,
  getClient: async (id: string) => mockClients.find(c => c.id === id),
  getExceptions: async () => mockExceptions,
};
