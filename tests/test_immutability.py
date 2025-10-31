"""
Tests for invoice immutability (GoBD requirement)
Critical requirement: §147 AO - Invoices cannot be modified after finalization
"""
import pytest
from datetime import datetime
from app import crud, schemas


def test_invoice_starts_as_draft(test_db, sample_user, sample_client):
    """Test that new invoices are created as drafts"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service",
                quantity=1,
                unit_price=100.0,
                position=1
            )
        ]
    )
    
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    assert invoice.is_finalized == False
    assert invoice.finalized_at is None
    assert invoice.pdf_path is None


def test_invoice_finalization(test_db, sample_user, sample_client):
    """Test that invoices can be finalized"""
    # Create invoice
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service",
                quantity=1,
                unit_price=100.0,
                position=1
            )
        ]
    )
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    # Finalize
    pdf_path = f"invoices/invoice_{invoice.invoice_number}.pdf"
    finalized = crud.finalize_invoice(test_db, invoice.id, pdf_path)
    
    assert finalized.is_finalized == True
    assert finalized.finalized_at is not None
    assert finalized.pdf_path == pdf_path


def test_cannot_finalize_twice(test_db, sample_user, sample_client):
    """Test that finalized invoices cannot be finalized again"""
    # Create and finalize invoice
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service",
                quantity=1,
                unit_price=100.0,
                position=1
            )
        ]
    )
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    # First finalization
    pdf_path1 = f"invoices/invoice_{invoice.invoice_number}.pdf"
    finalized1 = crud.finalize_invoice(test_db, invoice.id, pdf_path1)
    first_finalized_at = finalized1.finalized_at
    
    # Attempt second finalization
    pdf_path2 = f"invoices/invoice_{invoice.invoice_number}_v2.pdf"
    finalized2 = crud.finalize_invoice(test_db, invoice.id, pdf_path2)
    
    # Should not change
    assert finalized2.finalized_at == first_finalized_at
    assert finalized2.pdf_path == pdf_path1  # Keeps original path


def test_finalization_timestamp(test_db, sample_user, sample_client):
    """Test that finalization records timestamp"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service",
                quantity=1,
                unit_price=100.0,
                position=1
            )
        ]
    )
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    before_finalization = datetime.utcnow()
    
    pdf_path = f"invoices/invoice_{invoice.invoice_number}.pdf"
    finalized = crud.finalize_invoice(test_db, invoice.id, pdf_path)
    
    after_finalization = datetime.utcnow()
    
    # Check timestamp is between before and after
    assert before_finalization <= finalized.finalized_at <= after_finalization
