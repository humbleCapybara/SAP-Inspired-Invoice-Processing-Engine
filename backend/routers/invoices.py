from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
import shutil
import os
from datetime import datetime

import crud, schemas
from database import get_db
from services.ocr_service import extract_invoice_data
from services.pdf_service import generate_invoice_pdf

router = APIRouter(prefix="/invoices", tags=["invoices"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_invoice(file: UploadFile = File(...)):
    # Save the file temporarily
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process with OCR
    try:
        data = extract_invoice_data(file_path)
        # We don't save to DB immediately here, we return extracted data to the frontend for confirmation
        return {"message": "Invoice parsed successfully", "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error parsing invoice: {str(e)}")

@router.post("/", response_model=schemas.Invoice)
def create_invoice(invoice: schemas.InvoiceCreate, db: Session = Depends(get_db)):
    try:
        # Create Invoice in DB (simulates SAP Billing & AR update)
        db_invoice = crud.create_invoice(db=db, invoice=invoice)
        
        # Generate PDF
        pdf_filename = f"{db_invoice.invoice_number}.pdf"
        pdf_path = os.path.join(UPLOAD_DIR, pdf_filename)
        
        invoice_data = {
            "invoice_number": db_invoice.invoice_number,
            "customer_name": db_invoice.customer.name,
            "amount": db_invoice.amount,
            "tax": db_invoice.tax,
            "date": db_invoice.date.strftime("%Y-%m-%d")
        }
        generate_invoice_pdf(invoice_data, pdf_path)
        
        return db_invoice
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[schemas.Invoice])
def read_invoices(db: Session = Depends(get_db)):
    invoices = crud.get_invoices(db)
    return invoices

@router.get("/{invoice_id}", response_model=schemas.Invoice)
def read_invoice(invoice_id: int, db: Session = Depends(get_db)):
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if db_invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return db_invoice
