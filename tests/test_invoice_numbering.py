"""
Tests for GoBD-compliant sequential invoice numbering
Critical requirement: §14 UStG - Sequential, gap-free numbering
"""
import pytest
from datetime import datetime
from app import crud, schemas


def test_first_invoice_number(test_db):
    """Test that the first invoice gets number 1"""
    invoice_number = crud.generate_invoice_number(test_db)
    year = datetime.now().year
    
    assert invoice_number == f"INV-{year}-0001"


def test_sequential_numbering(test_db, sample_user, sample_client):
    """Test that invoice numbers are sequential"""
    # Create first invoice
    invoice1_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service 1",
                quantity=1,
                unit_price=100.0,
                position=1
            )
        ]
    )
    invoice1 = crud.create_invoice(test_db, invoice1_data, sample_user.id)
    
    # Create second invoice
    invoice2_data = schemas.InvoiceCreate(
        client_id=sample_client.id,
        invoice_date=datetime.now(),
        service_date=datetime.now(),
        tax_rate=19.0,
        items=[
            schemas.InvoiceItemCreate(
                description="Service 2",
                quantity=1,
                unit_price=200.0,
                position=1
            )
        ]
    )
    invoice2 = crud.create_invoice(test_db, invoice2_data, sample_user.id)
    
    # Extract numbers
    num1 = int(invoice1.invoice_number.split('-')[-1])
    num2 = int(invoice2.invoice_number.split('-')[-1])
    
    # Verify sequential
    assert num2 == num1 + 1


def test_no_gaps_in_numbering(test_db, sample_user, sample_client):
    """Test that there are no gaps in invoice numbering"""
    invoice_numbers = []
    
    # Create 5 invoices
    for i in range(5):
        invoice_data = schemas.InvoiceCreate(
            client_id=sample_client.id,
            invoice_date=datetime.now(),
            service_date=datetime.now(),
            tax_rate=19.0,
            items=[
                schemas.InvoiceItemCreate(
                    description=f"Service {i+1}",
                    quantity=1,
                    unit_price=100.0 * (i+1),
                    position=1
                )
            ]
        )
        invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
        invoice_numbers.append(int(invoice.invoice_number.split('-')[-1]))
    
    # Check for gaps
    for i in range(len(invoice_numbers) - 1):
        assert invoice_numbers[i+1] - invoice_numbers[i] == 1


def test_unique_invoice_numbers(test_db, sample_user, sample_client):
    """Test that all invoice numbers are unique"""
    invoice_numbers = set()
    
    # Create 10 invoices
    for i in range(10):
        invoice_data = schemas.InvoiceCreate(
            client_id=sample_client.id,
            invoice_date=datetime.now(),
            service_date=datetime.now(),
            tax_rate=19.0,
            items=[
                schemas.InvoiceItemCreate(
                    description=f"Service {i+1}",
                    quantity=1,
                    unit_price=100.0,
                    position=1
                )
            ]
        )
        invoice = crud.create_invoice(test_db, invoice_data, sample_user.id)
        
        # Check uniqueness
        assert invoice.invoice_number not in invoice_numbers
        invoice_numbers.add(invoice.invoice_number)
    
    # Verify we have 10 unique numbers
    assert len(invoice_numbers) == 10


def test_invoice_number_format(test_db):
    """Test that invoice numbers follow the correct format"""
    invoice_number = crud.generate_invoice_number(test_db)
    
    # Format: INV-YYYY-NNNN
    parts = invoice_number.split('-')
    
    assert len(parts) == 3
    assert parts[0] == "INV"
    assert len(parts[1]) == 4  # Year
    assert len(parts[2]) == 4  # Sequential number with leading zeros
    assert parts[1].isdigit()
    assert parts[2].isdigit()
