import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import Dashboard from './pages/Dashboard';
import InvoiceUpload from './pages/InvoiceUpload';
import InvoiceList from './pages/InvoiceList';
import CustomerList from './pages/CustomerList';
import './index.css';

function App() {
  return (
    <div className="app-container">
      <Sidebar />
      <main className="main-content">
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/upload" element={<InvoiceUpload />} />
          <Route path="/invoices" element={<InvoiceList />} />
          <Route path="/customers" element={<CustomerList />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
