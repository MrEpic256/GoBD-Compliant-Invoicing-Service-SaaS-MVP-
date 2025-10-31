import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app.models import User, Client


@pytest.fixture
def test_db():
    """Create a test database"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = TestingSessionLocal()
    
    yield db
    
    db.close()


@pytest.fixture
def sample_user(test_db):
    """Create a sample user for testing"""
    user = User(
        name="Test Freelancer GmbH",
        address="Musterstraße 123\n12345 Berlin",
        steuernummer="12/345/67890",
        ust_id_nr="DE123456789",
        bank_account="DE89370400440532013000",
        bank_name="Test Bank",
        iban="DE89370400440532013000",
        bic="COBADEFFXXX"
    )
    test_db.add(user)
    test_db.commit()
    test_db.refresh(user)
    return user


@pytest.fixture
def sample_client(test_db):
    """Create a sample client for testing"""
    client = Client(
        company_name="Test Client AG",
        address="Kundenstraße 456\n54321 München",
        contact_person="Max Mustermann",
        email="max@testclient.de"
    )
    test_db.add(client)
    test_db.commit()
    test_db.refresh(client)
    return client
