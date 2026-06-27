import ast
import sqlite3

from utils import outputs_equal, run_function

DB_PATH = "codegauntlet.db"


def judge(problem_id, code):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT function_name, hidden_testcases
            FROM problems
            WHERE id=?
            """,
            (problem_id,),
        )

        problem = cursor.fetchone()
        conn.close()

        function_name = problem[0]
        testcases = ast.literal_eval(problem[1])

        for testcase in testcases:
            inputs = testcase[:-1]
            expected = testcase[-1]
            output = run_function(code, function_name, inputs)

            if not outputs_equal(output, expected):
                return "Wrong Answer"

        return "Accepted"

    except Exception as e:
        print(e)
        return "Runtime Error"
