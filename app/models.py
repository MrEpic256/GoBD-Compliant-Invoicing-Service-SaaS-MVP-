from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class User(Base):
    """Seller/Freelancer profile"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    profile_name = Column(String, nullable=False, unique=True)  # Profile name for selection
    name = Column(String, nullable=False)
    address = Column(Text, nullable=False)
    steuernummer = Column(String)  # Tax number
    ust_id_nr = Column(String)     # VAT ID number
    bank_account = Column(String)  # Can be empty, user might use IBAN instead
    bank_name = Column(String)
    iban = Column(String)
    bic = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Client(Base):
    """Customer/Buyer data"""
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    address = Column(Text, nullable=False)
    contact_person = Column(String)
    email = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    invoices = relationship("Invoice", back_populates="client", passive_deletes=True)


class Invoice(Base):
    """Invoice with GoBD compliance"""
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    invoice_number = Column(String, unique=True, nullable=False, index=True)
    client_id = Column(Integer, ForeignKey("clients.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Dates
    invoice_date = Column(DateTime, nullable=False)
    service_date = Column(DateTime, nullable=False)
    service_date_end = Column(DateTime)  # For service period
    
    # Financial data
    net_amount = Column(Float, nullable=False)
    tax_rate = Column(Float, nullable=False)  # 0, 7, 19 (%)
    tax_amount = Column(Float, nullable=False)
    gross_amount = Column(Float, nullable=False)
    
    # GoBD compliance
    is_finalized = Column(Boolean, default=False)  # Immutable after finalization
    finalized_at = Column(DateTime)
    pdf_path = Column(String)
    pdf_filename = Column(String)  # Custom PDF filename
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    client = relationship("Client", back_populates="invoices")
    user = relationship("User")
    items = relationship("InvoiceItem", back_populates="invoice", cascade="all, delete-orphan")


class InvoiceItem(Base):
    """Individual line items in an invoice"""
    __tablename__ = "invoice_items"

    id = Column(Integer, primary_key=True, index=True)
    invoice_id = Column(Integer, ForeignKey("invoices.id"), nullable=False)
    
    description = Column(Text, nullable=False)
    quantity = Column(Float, nullable=False, default=1)
    unit_price = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    
    position = Column(Integer, nullable=False)  # Order of items
    
    invoice = relationship("Invoice", back_populates="items")
