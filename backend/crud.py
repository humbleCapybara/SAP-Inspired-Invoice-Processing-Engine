from sqlalchemy.orm import Session
from fastapi import HTTPException
import models, schemas
from datetime import date

def get_customer_by_name(db: Session, name: str):
    return db.query(models.Customer).filter(models.Customer.name == name).first()

def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(name=customer.name, credit_limit=customer.credit_limit)
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

def get_customers(db: Session):
    return db.query(models.Customer).all()

def create_invoice(db: Session, invoice: schemas.InvoiceCreate):
    # 1. Prevent duplicate invoices
    existing = db.query(models.Invoice).filter(models.Invoice.invoice_number == invoice.invoice_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Invoice number already exists")

    # 2. Find or Create Customer
    customer = get_customer_by_name(db, invoice.customer_name)
    if not customer:
        # Auto-create customer with default credit limit
        customer = models.Customer(name=invoice.customer_name)
        db.add(customer)
        db.commit()
        db.refresh(customer)

    total_amount = invoice.amount + invoice.tax

    # 3. Credit Limit Check (SAP O2C Simulation)
    if customer.balance + total_amount > customer.credit_limit:
        # We could reject it, or create it with REJECTED status. Let's create with REJECTED.
        db_invoice = models.Invoice(
            invoice_number=invoice.invoice_number,
            customer_id=customer.id,
            amount=invoice.amount,
            tax=invoice.tax,
            total_amount=total_amount,
            status=models.InvoiceStatus.REJECTED,
            date=invoice.date
        )
        db.add(db_invoice)
        db.commit()
        raise HTTPException(status_code=400, detail="Credit limit exceeded. Invoice rejected.")

    # 4. Simulate Accounting Entry (Debit AR, Credit Revenue)
    db_invoice = models.Invoice(
        invoice_number=invoice.invoice_number,
        customer_id=customer.id,
        amount=invoice.amount,
        tax=invoice.tax,
        total_amount=total_amount,
        status=models.InvoiceStatus.PENDING,
        date=invoice.date
    )
    db.add(db_invoice)
    
    # Increase customer balance (Debit AR)
    customer.balance += total_amount

    db.commit()
    db.refresh(db_invoice)
    return db_invoice

def get_invoices(db: Session):
    return db.query(models.Invoice).all()

def get_invoice(db: Session, invoice_id: int):
    return db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()

def create_payment(db: Session, payment: schemas.PaymentCreate):
    invoice = db.query(models.Invoice).filter(models.Invoice.id == payment.invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    if invoice.status == models.InvoiceStatus.PAID:
        raise HTTPException(status_code=400, detail="Invoice already paid")

    db_payment = models.Payment(
        invoice_id=payment.invoice_id,
        amount_paid=payment.amount_paid
    )
    db.add(db_payment)

    # Financial Accounting Simulation: Credit AR, Debit Bank
    customer = invoice.customer
    customer.balance -= payment.amount_paid

    # Update invoice status
    # Note: Simplified. A real system handles partial payments.
    # Here, if they pay the total amount or if the balance of the invoice is 0
    # Let's calculate total paid so far
    total_paid_query = db.query(models.Payment).filter(models.Payment.invoice_id == invoice.id).all()
    total_paid = sum([p.amount_paid for p in total_paid_query]) + payment.amount_paid
    
    if total_paid >= invoice.total_amount:
        invoice.status = models.InvoiceStatus.PAID

    db.commit()
    db.refresh(db_payment)
    return db_payment

def get_payments(db: Session):
    return db.query(models.Payment).all()

def get_dashboard_stats(db: Session):
    invoices = db.query(models.Invoice).filter(models.Invoice.status != models.InvoiceStatus.REJECTED).all()
    total_revenue = sum([i.total_amount for i in invoices])
    
    pending_invoices = [i for i in invoices if i.status == models.InvoiceStatus.PENDING or i.status == models.InvoiceStatus.OVERDUE]
    pending_amount = sum([i.total_amount for i in pending_invoices])

    return {
        "total_revenue": total_revenue,
        "pending_amount": pending_amount,
        "total_invoices": len(invoices),
        "pending_invoices": len(pending_invoices)
    }
