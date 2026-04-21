from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_invoice_pdf(invoice_data: dict, output_path: str):
    """
    Generates a PDF invoice using ReportLab.
    """
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # Header
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 50, "INVOICE")

    c.setFont("Helvetica", 12)
    c.drawString(50, height - 80, f"Invoice Number: {invoice_data.get('invoice_number')}")
    c.drawString(50, height - 100, f"Date: {invoice_data.get('date')}")

    # Customer Info
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 140, "Bill To:")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 160, f"Customer Name: {invoice_data.get('customer_name')}")

    # Line Items Header
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 220, "Description")
    c.drawString(400, height - 220, "Amount")
    c.line(50, height - 225, 500, height - 225)

    # Line Items
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 245, "Services Rendered / Products")
    c.drawString(400, height - 245, f"${invoice_data.get('amount'):.2f}")

    # Totals
    c.line(50, height - 300, 500, height - 300)
    c.drawString(300, height - 320, "Subtotal:")
    c.drawString(400, height - 320, f"${invoice_data.get('amount'):.2f}")
    
    c.drawString(300, height - 340, "Tax:")
    c.drawString(400, height - 340, f"${invoice_data.get('tax'):.2f}")

    c.setFont("Helvetica-Bold", 14)
    c.drawString(300, height - 370, "Total:")
    total = invoice_data.get('amount', 0) + invoice_data.get('tax', 0)
    c.drawString(400, height - 370, f"${total:.2f}")

    # Footer
    c.setFont("Helvetica-Oblique", 10)
    c.drawString(50, 50, "Thank you for your business!")

    c.save()
    return output_path
