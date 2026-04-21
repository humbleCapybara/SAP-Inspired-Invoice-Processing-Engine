import React, { useState, useEffect } from 'react';
import api from '../api';
import { DollarSign, FileText, AlertCircle, CheckCircle } from 'lucide-react';

function Dashboard() {
  const [stats, setStats] = useState({
    total_revenue: 0,
    pending_amount: 0,
    total_invoices: 0,
    pending_invoices: 0
  });

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await api.get('/dashboard/stats');
      setStats(response.data);
    } catch (error) {
      console.error("Error fetching stats:", error);
    }
  };

  return (
    <div>
      <div className="page-header">
        <h2>Dashboard</h2>
      </div>

      <div className="dashboard-grid">
        <div className="card stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="stat-title">Total Revenue</span>
            <DollarSign color="var(--success-color)" size={24} />
          </div>
          <span className="stat-value">${stats.total_revenue.toLocaleString()}</span>
        </div>

        <div className="card stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="stat-title">Pending Amount</span>
            <AlertCircle color="var(--warning-color)" size={24} />
          </div>
          <span className="stat-value">${stats.pending_amount.toLocaleString()}</span>
        </div>

        <div className="card stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="stat-title">Total Invoices</span>
            <FileText color="var(--primary-color)" size={24} />
          </div>
          <span className="stat-value">{stats.total_invoices}</span>
        </div>

        <div className="card stat-card">
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <span className="stat-title">Pending Invoices</span>
            <AlertCircle color="var(--warning-color)" size={24} />
          </div>
          <span className="stat-value">{stats.pending_invoices}</span>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
