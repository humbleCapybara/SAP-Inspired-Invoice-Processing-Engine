from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date, Enum
from sqlalchemy.orm import relationship
import enum
from database import Base
import datetime

class InvoiceStatus(str, enum.Enum):
    PENDING = "Pending"
    PAID = "Paid"
    OVERDUE = "Overdue"
    REJECTED = "Rejected"

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    credit_limit = Column(Float, default=10000.0)
    balance = Column(Float, default=0.0)

    invoices = relationship("Invoice", back_populates="customer")

class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String, unique=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    amount = Column(Float)
    tax = Column(Float)
    total_amount = Column(Float)
    status = Column(Enum(InvoiceStatus), default=InvoiceStatus.PENDING)
    date = Column(Date, default=datetime.date.today)

    customer = relationship("Customer", back_populates="invoices")
    payments = relationship("Payment", back_populates="invoice")

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"))
    amount_paid = Column(Float)
    payment_date = Column(Date, default=datetime.date.today)

    invoice = relationship("Invoice", back_populates="payments")
