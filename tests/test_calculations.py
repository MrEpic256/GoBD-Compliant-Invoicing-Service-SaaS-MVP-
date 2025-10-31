"""
Tests for invoice calculation accuracy
Critical requirement: Correct tax calculation (MwSt)
"""
import pytest
from app import crud, schemas
from datetime import datetime


def test_simple_calculation_19_percent(test_db, sample_user, sample_client):
    """Test calculation with 19% tax rate"""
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
    
    assert invoice.net_amount == 100.0
    assert invoice.tax_amount == 19.0
    assert invoice.gross_amount == 119.0


def test_simple_calculation_7_percent(test_db, sample_user, sample_client):
    """Test calculation with 7% tax rate (reduced rate)"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=7.0,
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
    
    assert invoice.net_amount == 100.0
    assert invoice.tax_amount == 7.0
    assert invoice.gross_amount == 107.0


def test_zero_tax_rate(test_db, sample_user, sample_client):
    """Test calculation with 0% tax (export/exempt)"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=0.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Export Service",
                quantity=1,
                unit_price=500.0,
                position=1
            )
        ]
    )
    
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    assert invoice.net_amount == 500.0
    assert invoice.tax_amount == 0.0
    assert invoice.gross_amount == 500.0


def test_multiple_items_calculation(test_db, sample_user, sample_client):
    """Test calculation with multiple line items"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service 1",
                quantity=2,
                unit_price=50.0,
                position=1
            ),
            schemas.InvoiceItemCreate(
                description="Service 2",
                quantity=1,
                unit_price=100.0,
                position=2
            ),
            schemas.InvoiceItemCreate(
                description="Service 3",
                quantity=3,
                unit_price=30.0,
                position=3
            )
        ]
    )
    
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    # Net: (2*50) + (1*100) + (3*30) = 100 + 100 + 90 = 290
    # Tax: 290 * 0.19 = 55.10
    # Gross: 290 + 55.10 = 345.10
    
    assert invoice.net_amount == 290.0
    assert invoice.tax_amount == 55.10
    assert invoice.gross_amount == 345.10


def test_decimal_quantities(test_db, sample_user, sample_client):
    """Test calculation with decimal quantities"""
    invoice_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service",
                quantity=2.5,
                unit_price=40.0,
                position=1
            )
        ]
    )
    
    invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
    
    # Net: 2.5 * 40 = 100
    # Tax: 100 * 0.19 = 19
    # Gross: 119
    
    assert invoice.net_amount == 100.0
    assert invoice.tax_amount == 19.0
    assert invoice.gross_amount == 119.0


def test_item_total_calculation():
    """Test individual item total calculation"""
    items = [
        schemas.InvoiceItemCreate(
            description="Item 1",
            quantity=3,
            unit_price=25.50,
            position=1
        ),
        schemas.InvoiceItemCreate(
            description="Item 2",
            quantity=1.5,
            unit_price=60.0,
            position=2
        )
    ]
    
    net, tax, gross = crud.calculate_invoice_totals(items, 19.0)
    
    # Net: (3 * 25.50) + (1.5 * 60) = 76.50 + 90 = 166.50
    # Tax: 166.50 * 0.19 = 31.635
    # Gross: 166.50 + 31.635 = 198.135
    
    assert abs(net - 166.50) < 0.01
    assert abs(tax - 31.635) < 0.01
    assert abs(gross - 198.135) < 0.01
