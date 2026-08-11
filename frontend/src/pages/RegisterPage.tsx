import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

export function RegisterPage() {
  const [formData, setFormData] = useState({ name: '', email: '', password: '', confirm: '', org: '', industry: 'Financial Services' });
  const { register } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.password !== formData.confirm) {
      alert("Passwords do not match");
      return;
    }
    await register(formData.email, formData.password, formData.name, formData.org, formData.industry);
    navigate('/dashboard');
  };

  return (
    <div className="min-h-screen bg-slate-950 flex flex-col justify-center py-12 sm:px-6 lg:px-8">
      <div className="sm:mx-auto sm:w-full sm:max-w-md">
        <div className="flex justify-center text-indigo-500 font-bold text-3xl mb-2">FF</div>
        <h2 className="mt-6 text-center text-3xl font-extrabold text-slate-50">Create your account</h2>
        <p className="mt-2 text-center text-sm text-slate-400">
          Already have an account? <Link to="/login" className="font-medium text-indigo-500 hover:text-indigo-400">Sign in</Link>
        </p>
      </div>

      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="bg-slate-900 py-8 px-4 shadow sm:rounded-lg sm:px-10 border border-slate-800">
          <form className="space-y-4" onSubmit={handleSubmit}>
            <div>
              <label className="block text-sm font-medium text-slate-300">Full Name</label>
              <input type="text" required value={formData.name} onChange={e => setFormData({...formData, name: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300">Email address</label>
              <input type="email" required value={formData.email} onChange={e => setFormData({...formData, email: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300">Organization Name</label>
              <input type="text" required value={formData.org} onChange={e => setFormData({...formData, org: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-300">Industry</label>
              <select value={formData.industry} onChange={e => setFormData({...formData, industry: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm">
                <option>Financial Services</option>
                <option>Payments</option>
                <option>Banking</option>
                <option>Lending</option>
                <option>Other</option>
              </select>
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-slate-300">Password</label>
                <input type="password" required value={formData.password} onChange={e => setFormData({...formData, password: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-300">Confirm Password</label>
                <input type="password" required value={formData.confirm} onChange={e => setFormData({...formData, confirm: e.target.value})} className="mt-1 block w-full px-3 py-2 border border-slate-700 rounded-md bg-slate-950 text-slate-50 focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm" />
              </div>
            </div>
            <div className="pt-2">
              <button type="submit" className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500">
                Register
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}
