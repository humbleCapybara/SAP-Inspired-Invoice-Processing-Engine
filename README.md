# Automated Invoice Processing System (SAP O2C Model)

This project is a full-stack, enterprise-grade Automated Invoice Processing System modeled after the SAP Order-to-Cash (O2C) cycle. It provides an end-to-end solution for managing the invoice lifecycle, including customer management, OCR-based invoice data extraction, payment tracking, and financial entity validation.

## Features

- **Order-to-Cash (O2C) Simulation**: Simulates real-world enterprise business processes including customer credit limit validation and financial entry simulation.
- **OCR Data Extraction**: Automated extraction of data from uploaded invoice documents using PyTesseract.
- **Dashboard & Administration**: A responsive React frontend for tracking key metrics, managing customers, reviewing invoices, and processing payments.
- **RESTful API**: A robust backend powered by FastAPI and SQLAlchemy for seamless integration and scalability.

## Technology Stack

### Backend
- **Framework**: FastAPI
- **Database**: SQLite (via SQLAlchemy ORM)
- **OCR Engine**: PyTesseract & pdf2image
- **Data Validation**: Pydantic

### Frontend
- **Framework**: React 19 with Vite
- **Routing**: React Router DOM
- **HTTP Client**: Axios
- **Icons**: Lucide React

## Project Structure

```
SAP/
├── backend/                  # FastAPI backend application
│   ├── main.py               # Application entry point
│   ├── database.py           # Database configuration
│   ├── models.py             # SQLAlchemy database models
│   ├── schemas.py            # Pydantic schemas for request/response
│   ├── crud.py               # Database CRUD operations
│   ├── routers/              # API endpoints (invoices, customers, etc.)
│   ├── services/             # Business logic and external services (e.g., OCR)
│   ├── seed.py               # Script to seed initial database data
│   ├── clear_db.py           # Script to clear database records
│   └── requirements.txt      # Python dependencies
└── frontend/                 # React frontend application
    ├── src/                  # React source code (components, pages, api)
    ├── package.json          # Node.js dependencies
    └── vite.config.js        # Vite bundler configuration
```

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 18+
- Tesseract OCR (must be installed on your system for OCR features to work)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the database seed script to populate initial data (optional but recommended):
   ```bash
   python seed.py
   ```

5. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000`. You can view the interactive API documentation at `http://127.0.0.1:8000/docs`.

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install the dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```
   The frontend application will be available at `http://localhost:5173`.
