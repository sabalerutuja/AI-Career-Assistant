import sqlite3

conn = sqlite3.connect("career.db")
cursor = conn.cursor()

# Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    password TEXT
)
""")

# Resume History Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS resume_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    score INTEGER,
    ats_score INTEGER,
    grade TEXT,
    career TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Interview History Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS interview_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    domain TEXT,
    difficulty TEXT,
    score INTEGER,
    grade TEXT,
    feedback TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("Database Created Successfully!")