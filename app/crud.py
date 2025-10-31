from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional
from app import models, schemas


# User CRUD
def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> List[models.User]:
    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    db_user = models.User(**user.model_dump())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user: schemas.UserCreate) -> Optional[models.User]:
    db_user = get_user(db, user_id)
    if db_user:
        for key, value in user.model_dump().items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user


# Client CRUD
def get_client(db: Session, client_id: int) -> Optional[models.Client]:
    return db.query(models.Client).filter(models.Client.id == client_id).first()


def get_clients(db: Session, skip: int = 0, limit: int = 100) -> List[models.Client]:
    return db.query(models.Client).offset(skip).limit(limit).all()


def create_client(db: Session, client: schemas.ClientCreate) -> models.Client:
    db_client = models.Client(**client.model_dump())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def update_client(db: Session, client_id: int, client: schemas.ClientCreate) -> Optional[models.Client]:
    db_client = get_client(db, client_id)
    if db_client:
        for key, value in client.model_dump().items():
            setattr(db_client, key, value)
        db.commit()
        db.refresh(db_client)
    return db_client


def delete_client(db: Session, client_id: int) -> bool:
    db_client = get_client(db, client_id)
    if db_client:
        db.delete(db_client)
        db.commit()
        return True
    return False


# Invoice CRUD
def generate_invoice_number(db: Session) -> str:
    """Generate sequential invoice number (GoBD requirement)"""
    last_invoice = db.query(models.Invoice).order_by(models.Invoice.id.desc()).first()
    if last_invoice and last_invoice.invoice_number:
        # Extract number from format: INV-YYYY-NNNN
        try:
            last_num = int(last_invoice.invoice_number.split('-')[-1])
            next_num = last_num + 1
        except (ValueError, IndexError):
            next_num = 1
    else:
        next_num = 1
    
    year = datetime.now().year
    return f"INV-{year}-{next_num:04d}"


def calculate_invoice_totals(items: List[schemas.InvoiceItemCreate], tax_rate: float) -> tuple:
    """Calculate net, tax, and gross amounts"""
    net_amount = sum(item.quantity * item.unit_price for item in items)
    tax_amount = net_amount * (tax_rate / 100)
    gross_amount = net_amount + tax_amount
    return net_amount, tax_amount, gross_amount


def create_invoice(db: Session, invoice: schemas.InvoiceCreate, user_id: int) -> models.Invoice:
    """Create invoice with GoBD-compliant sequential numbering"""
    # Calculate totals
    net_amount, tax_amount, gross_amount = calculate_invoice_totals(
        invoice.items, invoice.tax_rate
    )
    
    # Generate invoice number
    invoice_number = generate_invoice_number(db)
    
    # Create invoice
    db_invoice = models.Invoice(
        invoice_number=invoice_number,
        client_id=invoice.client_id,
        user_id=user_id,
        invoice_date=invoice.invoice_date,
        service_date=invoice.service_date,
        service_date_end=invoice.service_date_end,
        tax_rate=invoice.tax_rate,
        net_amount=net_amount,
        tax_amount=tax_amount,
        gross_amount=gross_amount,
        pdf_filename=invoice.pdf_filename,
        is_finalized=False
    )
    db.add(db_invoice)
    db.flush()  # Get invoice ID
    
    # Create invoice items
    for item in invoice.items:
        total_price = item.quantity * item.unit_price
        db_item = models.InvoiceItem(
            invoice_id=db_invoice.id,
            description=item.description,
            quantity=item.quantity,
            unit_price=item.unit_price,
            total_price=total_price,
            position=item.position
        )
        db.add(db_item)
    
    db.commit()
    db.refresh(db_invoice)
    return db_invoice


def get_invoice(db: Session, invoice_id: int) -> Optional[models.Invoice]:
    return db.query(models.Invoice).filter(models.Invoice.id == invoice_id).first()


def get_invoices(db: Session, skip: int = 0, limit: int = 100) -> List[models.Invoice]:
    return db.query(models.Invoice).order_by(models.Invoice.invoice_date.desc()).offset(skip).limit(limit).all()


def finalize_invoice(db: Session, invoice_id: int, pdf_path: str) -> Optional[models.Invoice]:
    """Finalize invoice (GoBD requirement - no modifications after this)"""
    db_invoice = get_invoice(db, invoice_id)
    if db_invoice and not db_invoice.is_finalized:
        db_invoice.is_finalized = True
        db_invoice.finalized_at = datetime.utcnow()
        db_invoice.pdf_path = pdf_path
        db.commit()
        db.refresh(db_invoice)
    return db_invoice


def get_invoice_by_number(db: Session, invoice_number: str) -> Optional[models.Invoice]:
    return db.query(models.Invoice).filter(models.Invoice.invoice_number == invoice_number).first()
