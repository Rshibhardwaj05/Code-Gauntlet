import sqlite3

from problems_data import PROBLEMS

DB_PATH = "codegauntlet.db"


def ensure_columns(cursor):
    columns = ["topic", "starter_code"]
    for column in columns:
        try:
            cursor.execute(f"ALTER TABLE problems ADD COLUMN {column} TEXT")
            print(f"Added column: {column}")
        except sqlite3.OperationalError:
            pass


def ensure_problems_table(cursor):
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS problems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            description TEXT NOT NULL,
            example_input TEXT,
            example_output TEXT,
            explanation TEXT,
            constraints TEXT,
            function_name TEXT,
            sample_input TEXT,
            sample_output TEXT,
            hidden_testcases TEXT,
            topic TEXT,
            starter_code TEXT
        )
        """
    )


def seed():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    ensure_problems_table(cursor)
    ensure_columns(cursor)

    cursor.execute("DELETE FROM problems")
    cursor.execute("DELETE FROM sqlite_sequence WHERE name='problems'")

    for problem in PROBLEMS:
        cursor.execute(
            """
            INSERT INTO problems (
                title,
                difficulty,
                topic,
                description,
                example_input,
                example_output,
                explanation,
                constraints,
                function_name,
                sample_input,
                sample_output,
                hidden_testcases,
                starter_code
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                problem["title"],
                problem["difficulty"],
                problem["topic"],
                problem["description"],
                problem["example_input"],
                problem["example_output"],
                problem["explanation"],
                problem["constraints"],
                problem["function_name"],
                problem["sample_input"],
                problem["sample_output"],
                repr(problem["hidden_testcases"]),
                problem["starter_code"],
            ),
        )

    conn.commit()
    conn.close()
    print(f"Seeded {len(PROBLEMS)} problems successfully!")


if __name__ == "__main__":
    seed()
