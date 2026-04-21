import React, { useState, useEffect } from 'react';
import api from '../api';

function InvoiceList() {
  const [invoices, setInvoices] = useState([]);
  const [paymentModal, setPaymentModal] = useState(null);
  const [amountPaid, setAmountPaid] = useState('');

  useEffect(() => {
    fetchInvoices();
  }, []);

  const fetchInvoices = async () => {
    try {
      const response = await api.get('/invoices/');
      setInvoices(response.data);
    } catch (error) {
      console.error("Error fetching invoices:", error);
    }
  };

  const getStatusBadge = (status) => {
    switch(status) {
      case 'Paid': return <span className="badge badge-success">Paid</span>;
      case 'Pending': return <span className="badge badge-warning">Pending</span>;
      case 'Overdue': return <span className="badge badge-danger">Overdue</span>;
      case 'Rejected': return <span className="badge badge-danger">Rejected</span>;
      default: return <span className="badge">{status}</span>;
    }
  };

  const handlePayment = async () => {
    try {
      await api.post('/payments/', {
        invoice_id: paymentModal.id,
        amount_paid: parseFloat(amountPaid)
      });
      alert("Payment posted successfully. AR Balance updated.");
      setPaymentModal(null);
      setAmountPaid('');
      fetchInvoices();
    } catch (error) {
      alert("Error posting payment: " + (error.response?.data?.detail || error.message));
    }
  };

  return (
    <div>
      <div className="page-header">
        <h2>Invoices (Accounts Receivable)</h2>
      </div>

      <div className="card table-container">
        <table>
          <thead>
            <tr>
              <th>Invoice No</th>
              <th>Date</th>
              <th>Amount</th>
              <th>Tax</th>
              <th>Total</th>
              <th>Status</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {invoices.map((inv) => (
              <tr key={inv.id}>
                <td>{inv.invoice_number}</td>
                <td>{inv.date}</td>
                <td>${inv.amount.toFixed(2)}</td>
                <td>${inv.tax.toFixed(2)}</td>
                <td><strong>${inv.total_amount.toFixed(2)}</strong></td>
                <td>{getStatusBadge(inv.status)}</td>
                <td>
                  {inv.status === 'Pending' && (
                    <button 
                      className="btn btn-primary" 
                      style={{ padding: '0.25rem 0.75rem', fontSize: '0.875rem' }}
                      onClick={() => setPaymentModal(inv)}
                    >
                      Post Payment
                    </button>
                  )}
                </td>
              </tr>
            ))}
            {invoices.length === 0 && (
              <tr>
                <td colSpan="7" style={{ textAlign: 'center', padding: '2rem' }}>No invoices found.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      {paymentModal && (
        <div style={{
          position: 'fixed', top: 0, left: 0, right: 0, bottom: 0, 
          backgroundColor: 'rgba(0,0,0,0.5)', display: 'flex', 
          justifyContent: 'center', alignItems: 'center', zIndex: 1000
        }}>
          <div className="card" style={{ width: '400px' }}>
            <h3>Post Incoming Payment</h3>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '1.5rem' }}>
              Invoice: {paymentModal.invoice_number} <br/>
              Total Due: ${paymentModal.total_amount.toFixed(2)}
            </p>
            
            <div style={{ marginBottom: '1.5rem' }}>
              <label>Amount to Pay</label>
              <input 
                type="number" 
                value={amountPaid} 
                onChange={(e) => setAmountPaid(e.target.value)} 
                placeholder={`e.g. ${paymentModal.total_amount}`}
              />
            </div>

            <div style={{ display: 'flex', gap: '1rem', justifyContent: 'flex-end' }}>
              <button className="btn btn-secondary" onClick={() => setPaymentModal(null)}>Cancel</button>
              <button className="btn btn-primary" onClick={handlePayment}>Post (Clear AR)</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default InvoiceList;
