"""
Add profile_name column to users table
"""
import sqlite3

DB_PATH = "invoices.db"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

try:
    # Check if column exists
    cursor.execute("PRAGMA table_info(users)")
    columns = [col[1] for col in cursor.fetchall()]
    
    if 'profile_name' not in columns:
        print("Adding profile_name column...")
        cursor.execute("ALTER TABLE users ADD COLUMN profile_name TEXT")
        
        # Set default profile names for existing users
        cursor.execute("UPDATE users SET profile_name = 'Profile ' || id WHERE profile_name IS NULL")
        
        conn.commit()
        print("✅ Column added successfully!")
    else:
        print("Column profile_name already exists")
    
except Exception as e:
    print(f"❌ Error: {e}")
    conn.rollback()

finally:
    conn.close()
