import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    course TEXT,
    marks REAL
)
""")

conn.commit()
conn.close()

print("Database created successfully")
# Create users table for login
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password TEXT
)
""")

# Insert default user (only once)
cursor.execute("""
INSERT OR IGNORE INTO users (username, password)
VALUES ('admin', 'admin123')
""")

conn.commit()
conn.close()

print("Users table created")
