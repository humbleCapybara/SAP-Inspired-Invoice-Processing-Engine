import React, { useState, useEffect } from 'react';
import api from '../api';

function CustomerList() {
  const [customers, setCustomers] = useState([]);

  useEffect(() => {
    fetchCustomers();
  }, []);

  const fetchCustomers = async () => {
    try {
      const response = await api.get('/customers/');
      setCustomers(response.data);
    } catch (error) {
      console.error("Error fetching customers:", error);
    }
  };

  return (
    <div>
      <div className="page-header">
        <h2>Customer Master Data</h2>
      </div>

      <div className="card table-container">
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Customer Name</th>
              <th>Credit Limit</th>
              <th>Current Balance (AR)</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {customers.map((cust) => {
              const isOverLimit = cust.balance > cust.credit_limit;
              const ratio = cust.credit_limit > 0 ? (cust.balance / cust.credit_limit) * 100 : 0;
              
              return (
                <tr key={cust.id}>
                  <td>{cust.id}</td>
                  <td><strong>{cust.name}</strong></td>
                  <td>${cust.credit_limit.toLocaleString()}</td>
                  <td style={{ color: isOverLimit ? 'var(--danger-color)' : 'inherit' }}>
                    ${cust.balance.toLocaleString()}
                  </td>
                  <td>
                    {ratio >= 100 ? (
                      <span className="badge badge-danger">Credit Blocked</span>
                    ) : ratio > 80 ? (
                      <span className="badge badge-warning">Near Limit</span>
                    ) : (
                      <span className="badge badge-success">Good Standing</span>
                    )}
                  </td>
                </tr>
              );
            })}
            {customers.length === 0 && (
              <tr>
                <td colSpan="5" style={{ textAlign: 'center', padding: '2rem' }}>No customers found.</td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default CustomerList;
