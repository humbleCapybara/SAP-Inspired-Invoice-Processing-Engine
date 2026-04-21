import React, { useState } from 'react';
import api from '../api';
import { Upload, CheckCircle } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

function InvoiceUpload() {
  const [file, setFile] = useState(null);
  const [extracting, setExtracting] = useState(false);
  const [extractedData, setExtractedData] = useState(null);
  const [saving, setSaving] = useState(false);
  const navigate = useNavigate();

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setExtractedData(null);
  };

  const handleUpload = async () => {
    if (!file) return;
    setExtracting(true);
    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await api.post('/invoices/upload', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setExtractedData(response.data.data);
    } catch (error) {
      console.error("Upload error", error);
      alert("Error extracting data: " + (error.response?.data?.detail || error.message));
    } finally {
      setExtracting(false);
    }
  };

  const handleSaveInvoice = async () => {
    setSaving(true);
    try {
      await api.post('/invoices/', extractedData);
      alert("Invoice processed successfully (SAP AR & Revenue updated).");
      navigate('/invoices');
    } catch (error) {
      alert("Error saving invoice: " + (error.response?.data?.detail || error.message));
    } finally {
      setSaving(false);
    }
  };

  const handleInputChange = (e) => {
    setExtractedData({ ...extractedData, [e.target.name]: e.target.value });
  };

  return (
    <div>
      <div className="page-header">
        <h2>Upload Invoice</h2>
      </div>

      {!extractedData ? (
        <div className="card">
          <div className="dropzone" onClick={() => document.getElementById('fileInput').click()}>
            <Upload size={48} color="var(--primary-color)" style={{ marginBottom: '1rem' }} />
            <h3>Drag & drop an invoice or click to browse</h3>
            <p style={{ color: 'var(--text-secondary)', marginTop: '0.5rem' }}>Supports PDF, JPG, PNG</p>
            <input 
              type="file" 
              id="fileInput" 
              style={{ display: 'none' }} 
              onChange={handleFileChange}
              accept=".pdf,image/*"
            />
          </div>
          
          {file && (
            <div style={{ marginTop: '1.5rem', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span>Selected file: <strong>{file.name}</strong></span>
              <button 
                className="btn btn-primary" 
                onClick={handleUpload}
                disabled={extracting}
              >
                {extracting ? 'Extracting Data...' : 'Extract Data via OCR'}
              </button>
            </div>
          )}
        </div>
      ) : (
        <div className="card" style={{ maxWidth: '600px', margin: '0 auto' }}>
          <h3 style={{ marginBottom: '1.5rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <CheckCircle color="var(--success-color)" /> Extracted Data
          </h3>
          
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            <div>
              <label>Invoice Number</label>
              <input type="text" name="invoice_number" value={extractedData.invoice_number} onChange={handleInputChange} />
            </div>
            <div>
              <label>Customer Name</label>
              <input type="text" name="customer_name" value={extractedData.customer_name} onChange={handleInputChange} />
            </div>
            <div>
              <label>Amount ($)</label>
              <input type="number" name="amount" value={extractedData.amount} onChange={handleInputChange} />
            </div>
            <div>
              <label>Tax ($)</label>
              <input type="number" name="tax" value={extractedData.tax} onChange={handleInputChange} />
            </div>
            <div>
              <label>Date</label>
              <input type="date" name="date" value={extractedData.date} onChange={handleInputChange} />
            </div>
          </div>

          <div style={{ marginTop: '2rem', display: 'flex', gap: '1rem', justifyContent: 'flex-end' }}>
            <button className="btn btn-secondary" onClick={() => setExtractedData(null)}>Cancel</button>
            <button className="btn btn-primary" onClick={handleSaveInvoice} disabled={saving}>
              {saving ? 'Processing...' : 'Approve & Post to Accounting'}
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

export default InvoiceUpload;
