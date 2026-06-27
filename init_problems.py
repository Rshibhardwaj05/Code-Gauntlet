import sqlite3

conn = sqlite3.connect("codegauntlet.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO problems
(title, difficulty, description)

VALUES
(
    'Two Sum',
    'Easy',
    'Find two numbers that add up to target.'
)
""")

cursor.execute("""
INSERT INTO problems
(title, difficulty, description)

VALUES
(
    'Reverse String',
    'Easy',
    'Reverse the given string.'
)
""")

cursor.execute("""
INSERT INTO problems
(title, difficulty, description)

VALUES
(
    'Valid Parentheses',
    'Medium',
    'Check if brackets are balanced.'
)
""")

conn.commit()
conn.close()

print("Problems inserted!")