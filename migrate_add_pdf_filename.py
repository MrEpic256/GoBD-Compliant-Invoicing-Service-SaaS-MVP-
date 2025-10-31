"""
Migration script to add pdf_filename column to invoices table
"""
import sqlite3
import os

# Path to database
DB_PATH = "database.db"

def migrate():
    """Add pdf_filename column to invoices table"""
    
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        return
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        # Check if column already exists
        cursor.execute("PRAGMA table_info(invoices)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'pdf_filename' in columns:
            print("Column 'pdf_filename' already exists. Skipping migration.")
            return
        
        # Add pdf_filename column
        print("Adding 'pdf_filename' column to invoices table...")
        cursor.execute("""
            ALTER TABLE invoices 
            ADD COLUMN pdf_filename TEXT
        """)
        
        conn.commit()
        print("✅ Migration completed successfully!")
        print("   Added 'pdf_filename' column to invoices table")
        
    except sqlite3.Error as e:
        print(f"❌ Error during migration: {e}")
        conn.rollback()
    
    finally:
        conn.close()

if __name__ == "__main__":
    print("🔄 Running database migration...")
    migrate()
