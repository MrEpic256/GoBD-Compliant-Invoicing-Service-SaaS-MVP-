"""
Fix database by adding pdf_filename column
"""
import sqlite3
import time

DB_PATH = "invoices.db"

# Wait a bit for file to be released
time.sleep(2)

try:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Check if column exists
    cursor.execute("PRAGMA table_info(invoices)")
    columns = [col[1] for col in cursor.fetchall()]
    
    if 'pdf_filename' not in columns:
        print("Adding pdf_filename column...")
        cursor.execute("ALTER TABLE invoices ADD COLUMN pdf_filename TEXT")
        conn.commit()
        print("✅ Column added successfully!")
    else:
        print("Column pdf_filename already exists")
    
    conn.close()
    print("✅ Database ready!")
    
except Exception as e:
    print(f"❌ Error: {e}")
