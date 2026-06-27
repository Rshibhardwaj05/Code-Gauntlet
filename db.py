import sqlite3

DB_PATH = "codegauntlet.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def problem_to_dict(row):
    if row is None:
        return None
    return dict(row)
