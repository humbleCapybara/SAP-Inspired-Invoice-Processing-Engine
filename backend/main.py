from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import invoices, customers, payments, dashboard
import models

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="O2C Automated Invoice Processing API",
    description="Backend API simulating SAP ERP Order-to-Cash cycle",
    version="1.0.0"
)

# CORS configuration
origins = [
    "http://localhost:5173", # Vite default port
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(dashboard.router)
app.include_router(customers.router)
app.include_router(invoices.router)
app.include_router(payments.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the O2C API"}
