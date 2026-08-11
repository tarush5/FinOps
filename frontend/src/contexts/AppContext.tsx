import React, { createContext, useContext, useState } from 'react';

interface AppContextType {
  selectedClientId: string | null;
  setSelectedClientId: (id: string | null) => void;
  notificationsCount: number;
  setNotificationsCount: (count: number) => void;
  searchQuery: string;
  setSearchQuery: (query: string) => void;
}

const AppContext = createContext<AppContextType | undefined>(undefined);

export function AppProvider({ children }: { children: React.ReactNode }) {
  const [selectedClientId, setSelectedClientId] = useState<string | null>(null);
  const [notificationsCount, setNotificationsCount] = useState(3);
  const [searchQuery, setSearchQuery] = useState('');

  return (
    <AppContext.Provider value={{
      selectedClientId, setSelectedClientId,
      notificationsCount, setNotificationsCount,
      searchQuery, setSearchQuery
    }}>
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  const context = useContext(AppContext);
  if (!context) throw new Error('useApp must be used within AppProvider');
  return context;
}
