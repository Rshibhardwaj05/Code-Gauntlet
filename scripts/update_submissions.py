import sqlite3

conn = sqlite3.connect("codegauntlet.db")
cursor = conn.cursor()

cursor.execute(
    "ALTER TABLE submissions ADD COLUMN status TEXT"
)

conn.commit()
conn.close()

print("Status column added!")