"""
Recreate database with updated schema
"""
import os
from app.database import Base, engine
from app import models

DB_PATH = "invoices.db"

# Remove old database
if os.path.exists(DB_PATH):
    print(f"🗑️  Removing old database: {DB_PATH}")
    os.remove(DB_PATH)
    print("✅ Old database removed")

# Create new database with updated schema
print("🔨 Creating new database with updated schema...")
Base.metadata.create_all(bind=engine)
print("✅ Database created successfully!")
print("   All tables created with correct schema")
print("   You can now create profiles!")
