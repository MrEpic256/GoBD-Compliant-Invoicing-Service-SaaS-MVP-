from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import os
from datetime import datetime

from app import models, schemas, crud
from app.database import engine, get_db
from app.pdf_generator import generate_invoice_pdf

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GoBD-Compliant Invoicing Service",
    description="Professional invoice generation system compliant with German tax law (GoBD)",
    version="1.0.0"
)

# Static files for frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

# Root endpoint - serve frontend
@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


# User endpoints
@app.post("/api/users/", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Create a new user (seller/freelancer profile)"""
    return crud.create_user(db=db, user=user)


@app.get("/api/users/", response_model=List[schemas.User])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get list of users"""
    users = crud.get_users(db, skip=skip, limit=limit)
    return users


@app.get("/api/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    """Get specific user by ID"""
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@app.put("/api/users/{user_id}", response_model=schemas.User)
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Update user profile"""
    db_user = crud.update_user(db, user_id=user_id, user=user)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@app.delete("/api/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, force: bool = False, db: Session = Depends(get_db)):
    """Delete user profile (with double confirmation required on frontend)
    
    Args:
        user_id: User profile ID to delete
        force: If True, delete all associated invoices first
    """
    db_user = crud.get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User profile not found")
    
    # Check if user has any invoices
    invoices = db.query(models.Invoice).filter(models.Invoice.user_id == user_id).all()
    
    if invoices and not force:
        raise HTTPException(
            status_code=400, 
            detail=f"Cannot delete profile with {len(invoices)} existing invoice(s). Use force delete to remove all."
        )
    
    # Force delete: remove all invoices and their items
    if force and invoices:
        for invoice in invoices:
            # Delete invoice items first
            db.query(models.InvoiceItem).filter(models.InvoiceItem.invoice_id == invoice.id).delete()
            # Delete invoice
            db.delete(invoice)
    
    # Delete user profile
    db.delete(db_user)
    db.commit()
    return None


# Client endpoints
@app.post("/api/clients/", response_model=schemas.Client, status_code=status.HTTP_201_CREATED)
def create_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    """Create a new client (customer)"""
    return crud.create_client(db=db, client=client)


@app.get("/api/clients/", response_model=List[schemas.Client])
def read_clients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get list of clients"""
    clients = crud.get_clients(db, skip=skip, limit=limit)
    return clients


@app.get("/api/clients/{client_id}", response_model=schemas.Client)
def read_client(client_id: int, db: Session = Depends(get_db)):
    """Get specific client by ID"""
    db_client = crud.get_client(db, client_id=client_id)
    if db_client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return db_client


@app.put("/api/clients/{client_id}", response_model=schemas.Client)
def update_client(client_id: int, client: schemas.ClientCreate, db: Session = Depends(get_db)):
    """Update client information"""
    db_client = crud.update_client(db, client_id=client_id, client=client)
    if db_client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return db_client


@app.delete("/api/clients/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(client_id: int, db: Session = Depends(get_db)):
    """Delete a client"""
    success = crud.delete_client(db, client_id=client_id)
    if not success:
        raise HTTPException(status_code=404, detail="Client not found")
    return None


# Invoice endpoints
@app.post("/api/invoices/", response_model=schemas.Invoice, status_code=status.HTTP_201_CREATED)
def create_invoice(
    invoice: schemas.InvoiceCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new invoice with automatic sequential numbering (GoBD compliant)
    """
    # Get user_id from invoice data (required)
    user_id = invoice.user_id
    
    # Verify user exists
    db_user = crud.get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User profile not found")
    
    # Verify client exists
    db_client = crud.get_client(db, client_id=invoice.client_id)
    if not db_client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    return crud.create_invoice(db=db, invoice=invoice, user_id=user_id)


@app.get("/api/invoices/", response_model=List[schemas.Invoice])
def read_invoices(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get list of invoices"""
    invoices = crud.get_invoices(db, skip=skip, limit=limit)
    return invoices


@app.get("/api/invoices/{invoice_id}", response_model=schemas.InvoiceWithDetails)
def read_invoice(invoice_id: int, db: Session = Depends(get_db)):
    """Get specific invoice with full details"""
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if db_invoice is None:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return db_invoice


@app.post("/api/invoices/{invoice_id}/finalize")
def finalize_invoice(invoice_id: int, db: Session = Depends(get_db)):
    """
    Finalize invoice and generate PDF (GoBD requirement: no modifications after this)
    """
    # Get invoice with all relationships
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if not db_invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    if db_invoice.is_finalized:
        raise HTTPException(status_code=400, detail="Invoice is already finalized")
    
    # Prepare data for PDF generation
    invoice_data = {
        'invoice': {
            'invoice_number': db_invoice.invoice_number,
            'invoice_date': db_invoice.invoice_date,
            'service_date': db_invoice.service_date,
            'service_date_end': db_invoice.service_date_end,
            'net_amount': db_invoice.net_amount,
            'tax_rate': db_invoice.tax_rate,
            'tax_amount': db_invoice.tax_amount,
            'gross_amount': db_invoice.gross_amount,
        },
        'user': {
            'name': db_invoice.user.name,
            'address': db_invoice.user.address,
            'steuernummer': db_invoice.user.steuernummer,
            'ust_id_nr': db_invoice.user.ust_id_nr,
            'bank_account': db_invoice.user.bank_account,
            'bank_name': db_invoice.user.bank_name,
            'iban': db_invoice.user.iban,
            'bic': db_invoice.user.bic,
        },
        'client': {
            'company_name': db_invoice.client.company_name,
            'address': db_invoice.client.address,
        },
        'items': [
            {
                'position': item.position,
                'description': item.description,
                'quantity': item.quantity,
                'unit_price': item.unit_price,
                'total_price': item.total_price,
            }
            for item in db_invoice.items
        ]
    }
    
    # Generate PDF with custom name and date
    from datetime import datetime
    import re
    
    date_str = datetime.now().strftime("%Y-%m-%d")
    custom_name = db_invoice.pdf_filename if db_invoice.pdf_filename else "invoice"
    # Sanitize filename (remove special characters)
    custom_name = re.sub(r'[^\w\s-]', '', custom_name).strip().replace(' ', '_')
    pdf_filename = f"{custom_name}_{date_str}_{db_invoice.invoice_number}.pdf"
    
    pdf_dir = "invoices"
    
    # Create invoices directory if it doesn't exist
    os.makedirs(pdf_dir, exist_ok=True)
    
    pdf_path = os.path.join(pdf_dir, pdf_filename)
    
    try:
        generate_invoice_pdf(invoice_data, pdf_path)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate PDF: {str(e)}"
        )
    
    # Finalize invoice in database
    db_invoice = crud.finalize_invoice(db, invoice_id=invoice_id, pdf_path=pdf_path)
    
    return {
        "message": "Invoice finalized successfully",
        "invoice_id": db_invoice.id,
        "invoice_number": db_invoice.invoice_number,
        "pdf_path": pdf_path,
        "finalized_at": db_invoice.finalized_at
    }


@app.put("/api/invoices/{invoice_id}/pdf-filename")
def update_pdf_filename(invoice_id: int, pdf_filename: str, db: Session = Depends(get_db)):
    """Update PDF filename for draft invoice"""
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if not db_invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    if db_invoice.is_finalized:
        raise HTTPException(status_code=400, detail="Cannot modify finalized invoice")
    
    # Sanitize filename
    import re
    pdf_filename = re.sub(r'[^\w\s-]', '', pdf_filename).strip().replace(' ', '_')
    
    db_invoice.pdf_filename = pdf_filename
    db.commit()
    db.refresh(db_invoice)
    
    return {"message": "PDF filename updated", "pdf_filename": pdf_filename}


@app.get("/api/invoices/{invoice_id}/download")
def download_invoice(invoice_id: int, db: Session = Depends(get_db)):
    """Download invoice PDF"""
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if not db_invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    if not db_invoice.is_finalized:
        raise HTTPException(status_code=400, detail="Invoice must be finalized before download")
    
    if not db_invoice.pdf_path or not os.path.exists(db_invoice.pdf_path):
        raise HTTPException(status_code=404, detail="PDF file not found")
    
    # Get actual filename from path
    actual_filename = os.path.basename(db_invoice.pdf_path)
    
    return FileResponse(
        db_invoice.pdf_path,
        media_type="application/pdf",
        filename=actual_filename
    )


@app.delete("/api/clients/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    """Delete a client"""
    db_client = crud.get_client(db, client_id=client_id)
    if not db_client:
        raise HTTPException(status_code=404, detail="Client not found")
    
    # Check if client has any invoices
    invoices = db.query(models.Invoice).filter(models.Invoice.client_id == client_id).first()
    if invoices:
        raise HTTPException(
            status_code=400, 
            detail="Cannot delete client with existing invoices"
        )
    
    db.delete(db_client)
    db.commit()
    return {"message": "Client deleted successfully"}


@app.delete("/api/invoices/{invoice_id}")
def delete_invoice(invoice_id: int, force: bool = False, db: Session = Depends(get_db)):
    """Delete an invoice (with optional force for finalized invoices)"""
    db_invoice = crud.get_invoice(db, invoice_id=invoice_id)
    if not db_invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    # Check if finalized and force flag not set
    if db_invoice.is_finalized and not force:
        raise HTTPException(
            status_code=400,
            detail="Cannot delete finalized invoice without force flag (GoBD compliance)"
        )
    
    # Delete PDF file if exists
    if db_invoice.pdf_path and os.path.exists(db_invoice.pdf_path):
        try:
            os.remove(db_invoice.pdf_path)
        except Exception as e:
            print(f"Warning: Could not delete PDF file: {e}")
    
    # Delete associated items first
    db.query(models.InvoiceItem).filter(
        models.InvoiceItem.invoice_id == invoice_id
    ).delete()
    
    db.delete(db_invoice)
    db.commit()
    
    return {
        "message": "Invoice deleted successfully",
        "was_finalized": db_invoice.is_finalized,
        "warning": "Finalized invoice deleted - GoBD compliance warning!" if db_invoice.is_finalized else None
    }


# Health check
@app.get("/api/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "GoBD Invoicing Service"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
