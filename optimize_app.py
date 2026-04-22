"""
Performance optimization script for Flask app
Run this to apply all optimizations at once
"""

import sqlite3
import os

def create_indexes():
    """Create database indexes for faster queries"""
    conn = sqlite3.connect('emergency_reports.db')
    cursor = conn.cursor()
    
    # Create indexes
    indexes = [
        "CREATE INDEX IF NOT EXISTS idx_reports_status ON emergency_reports(status)",
        "CREATE INDEX IF NOT EXISTS idx_reports_timestamp ON emergency_reports(timestamp DESC)",
        "CREATE INDEX IF NOT EXISTS idx_reports_user ON emergency_reports(phone)",
        "CREATE INDEX IF NOT EXISTS idx_stations_code ON stations(station_code)",
        "CREATE INDEX IF NOT EXISTS idx_trains_number ON train_database(train_number)",
        "CREATE INDEX IF NOT EXISTS idx_users_username ON users(username)",
        "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)",
    ]
    
    for index_sql in indexes:
        try:
            cursor.execute(index_sql)
            print(f"✓ Created index: {index_sql.split('idx_')[1].split(' ')[0]}")
        except Exception as e:
            print(f"✗ Error creating index: {e}")
    
    conn.commit()
    conn.close()
    print("\n✓ Database indexes created successfully!")

def optimize_database():
    """Optimize database with VACUUM and ANALYZE"""
    conn = sqlite3.connect('emergency_reports.db')
    cursor = conn.cursor()
    
    print("Running VACUUM...")
    cursor.execute("VACUUM")
    
    print("Running ANALYZE...")
    cursor.execute("ANALYZE")
    
    conn.close()
    print("✓ Database optimized!")

if __name__ == "__main__":
    print("=== Starting Performance Optimization ===\n")
    create_indexes()
    optimize_database()
    print("\n=== Optimization Complete ===")
    print("\nNext steps:")
    print("1. Restart your Flask app")
    print("2. Static files will be cached for 1 year")
    print("3. Database queries will be faster with indexes")
    print("4. Connection pooling is active")
