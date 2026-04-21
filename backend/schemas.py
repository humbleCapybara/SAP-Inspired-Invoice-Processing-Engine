from pydantic import BaseModel
from datetime import date
from typing import List, Optional
from models import InvoiceStatus

class CustomerBase(BaseModel):
    name: str
    credit_limit: float = 10000.0

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    balance: float

    class Config:
        from_attributes = True

class InvoiceBase(BaseModel):
    invoice_number: str
    amount: float
    tax: float
    date: date

class InvoiceCreate(InvoiceBase):
    customer_name: str  # We pass name from OCR, then find/create customer

class Invoice(InvoiceBase):
    id: int
    customer_id: int
    total_amount: float
    status: InvoiceStatus

    class Config:
        from_attributes = True

class PaymentBase(BaseModel):
    invoice_id: int
    amount_paid: float

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    payment_date: date

    class Config:
        from_attributes = True

class DashboardStats(BaseModel):
    total_revenue: float
    pending_amount: float
    total_invoices: int
    pending_invoices: int
