from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional, List


class UserBase(BaseModel):
    profile_name: str
    name: str
    address: str
    steuernummer: Optional[str] = None
    ust_id_nr: Optional[str] = None
    bank_account: Optional[str] = None
    bank_name: Optional[str] = None
    iban: Optional[str] = None
    bic: Optional[str] = None


class UserCreate(UserBase):
    pass


class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class ClientBase(BaseModel):
    company_name: str
    address: str
    contact_person: Optional[str] = None
    email: Optional[str] = None


class ClientCreate(ClientBase):
    pass


class Client(ClientBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class InvoiceItemBase(BaseModel):
    description: str
    quantity: float = Field(gt=0)
    unit_price: float = Field(ge=0)
    position: int = Field(ge=0)


class InvoiceItemCreate(InvoiceItemBase):
    pass


class InvoiceItem(InvoiceItemBase):
    id: int
    total_price: float

    class Config:
        from_attributes = True


class InvoiceBase(BaseModel):
    client_id: int
    invoice_date: datetime
    service_date: datetime
    service_date_end: Optional[datetime] = None
    tax_rate: float = Field(ge=0, le=100)
    pdf_filename: Optional[str] = None


class InvoiceCreate(InvoiceBase):
    user_id: int  # Required: which profile/business is issuing this invoice
    items: List[InvoiceItemCreate]

    @validator('items')
    def items_not_empty(cls, v):
        if not v:
            raise ValueError('Invoice must have at least one item')
        return v


class Invoice(InvoiceBase):
    id: int
    invoice_number: str
    user_id: int
    net_amount: float
    tax_amount: float
    gross_amount: float
    is_finalized: bool
    finalized_at: Optional[datetime]
    pdf_path: Optional[str]
    pdf_filename: Optional[str]
    created_at: datetime
    updated_at: datetime
    items: List[InvoiceItem] = []
    client: Optional[Client] = None

    class Config:
        from_attributes = True


class InvoiceWithDetails(Invoice):
    user: Optional[User] = None
