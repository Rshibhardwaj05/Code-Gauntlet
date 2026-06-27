import sqlite3

conn = sqlite3.connect("codegauntlet.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS submissions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT NOT NULL,

    problem_id INTEGER NOT NULL,

    code TEXT NOT NULL,

    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")

conn.commit()
conn.close()

print("Submissions table created successfully!")