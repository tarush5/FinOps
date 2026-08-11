import React, { createContext, useContext, useState, useEffect } from 'react';
import { User } from '../types';

interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (e: string, p: string) => Promise<void>;
  register: (e: string, p: string, f: string, o: string, i: string) => Promise<void>;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('token');
    if (token) {
      // Mock user restore
      setUser({
        id: 'u-1',
        email: 'admin@finopsflow.com',
        full_name: 'Admin User',
        role: 'admin',
        org_id: 'org-1',
        org_name: 'FinOpsFlow Corp'
      });
    }
    setIsLoading(false);
  }, []);

  const login = async (email: string) => {
    localStorage.setItem('token', 'mock-token');
    setUser({
      id: 'u-1',
      email,
      full_name: 'Admin User',
      role: 'admin',
      org_id: 'org-1',
      org_name: 'FinOpsFlow Corp'
    });
  };

  const register = async (email: string, _p: string, fullName: string, orgName: string) => {
    localStorage.setItem('token', 'mock-token');
    setUser({
      id: 'u-1',
      email,
      full_name: fullName,
      role: 'admin',
      org_id: 'org-1',
      org_name: orgName
    });
  };

  const logout = () => {
    localStorage.removeItem('token');
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, isAuthenticated: !!user, isLoading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) throw new Error('useAuth must be used within AuthProvider');
  return context;
}
