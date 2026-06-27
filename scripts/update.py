import sqlite3

conn = sqlite3.connect("codegauntlet.db")
cursor = conn.cursor()

columns = [
    "function_name",
    "sample_input",
    "sample_output",
    "hidden_testcases"
]

for column in columns:
    try:
        cursor.execute(
            f"ALTER TABLE problems ADD COLUMN {column} TEXT"
        )
        print(f"{column} added")
    except:
        print(f"{column} already exists")

conn.commit()
conn.close()

print("Problems table upgraded!")