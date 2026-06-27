import sqlite3

conn = sqlite3.connect("codegauntlet.db")
cursor = conn.cursor()

cursor.execute(
    """
    UPDATE submissions
    SET status = 'Pending'
    WHERE status IS NULL
    """
)

conn.commit()
conn.close()

print("Statuses updated!")