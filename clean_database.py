"""
Clean all data from database to start fresh
"""
import sqlite3
import os

DB_PATH = "invoices.db"

if not os.path.exists(DB_PATH):
    print("Database not found!")
    exit()

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

try:
    print("🗑️  Cleaning database...")
    
    # Delete all data (but keep tables structure)
    cursor.execute("DELETE FROM invoice_items")
    cursor.execute("DELETE FROM invoices")
    cursor.execute("DELETE FROM clients")
    cursor.execute("DELETE FROM users")
    
    # Reset auto-increment counters (if table exists)
    try:
        cursor.execute("DELETE FROM sqlite_sequence")
    except:
        pass  # Table doesn't exist yet
    
    conn.commit()
    
    print("✅ Database cleaned successfully!")
    print("   All users, clients, invoices deleted")
    print("   You can now create fresh profiles!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    conn.rollback()

finally:
    conn.close()
