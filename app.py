import ast

from flask import Flask, flash, redirect, render_template, request, session

from db import get_db, problem_to_dict
from judge import judge
from problems_data import DIFFICULTIES, TOPICS
from utils import format_test_result, outputs_equal, run_function

app = Flask(__name__)
app.secret_key = "cg_2026_secret_key"


def get_solved_problem_ids(username):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT DISTINCT problem_id
        FROM submissions
        WHERE username=? AND status='Accepted'
        """,
        (username,),
    )
    solved = {row[0] for row in cursor.fetchall()}
    conn.close()
    return solved


def get_attempted_problem_ids(username):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT DISTINCT problem_id
        FROM submissions
        WHERE username=?
        """,
        (username,),
    )
    attempted = {row[0] for row in cursor.fetchall()}
    conn.close()
    return attempted


@app.route("/")
def home():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM problems")
    problem_count = cursor.fetchone()[0]
    conn.close()
    return render_template("index.html", problem_count=problem_count)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT username FROM users WHERE email=? AND password=?",
            (email, password),
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            session["username"] = user[0]
            return redirect("/dashboard")

        flash("Invalid email or password.")
        return redirect("/login")

    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form.get("confirm_password", "")

        if password != confirm_password:
            flash("Passwords do not match.")
            return redirect("/register")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE email=?", (email,))
        if cursor.fetchone():
            conn.close()
            flash("An account with this email already exists.")
            return redirect("/register")

        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password),
        )
        conn.commit()
        conn.close()

        flash("Account created. Please log in.")
        return redirect("/login")

    return render_template("register.html")


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM submissions WHERE username=?",
        (session["username"],),
    )
    total_submissions = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(DISTINCT problem_id)
        FROM submissions
        WHERE username=? AND status='Accepted'
        """,
        (session["username"],),
    )
    problems_solved = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM submissions
        WHERE username=? AND status='Accepted'
        """,
        (session["username"],),
    )
    accepted_submissions = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM problems")
    total_problems = cursor.fetchone()[0]

    accuracy = (
        round((accepted_submissions / total_submissions) * 100, 2)
        if total_submissions > 0
        else 0
    )

    cursor.execute(
        """
        SELECT
            submissions.id,
            problems.title,
            submissions.status,
            submissions.submitted_at
        FROM submissions
        JOIN problems ON submissions.problem_id = problems.id
        WHERE submissions.username=?
        ORDER BY submissions.submitted_at DESC
        LIMIT 5
        """,
        (session["username"],),
    )
    recent_activity = cursor.fetchall()
    conn.close()

    return render_template(
        "dashboard.html",
        username=session["username"],
        total_submissions=total_submissions,
        problems_solved=problems_solved,
        accepted_submissions=accepted_submissions,
        accuracy=accuracy,
        total_problems=total_problems,
        recent_activity=recent_activity,
    )


@app.route("/challenges")
def challenges():
    if "username" not in session:
        return redirect("/login")

    difficulty = request.args.get("difficulty", "All")
    topic = request.args.get("topic", "All")

    conn = get_db()
    cursor = conn.cursor()

    query = "SELECT * FROM problems WHERE 1=1"
    params = []

    if difficulty != "All":
        query += " AND difficulty=?"
        params.append(difficulty)

    if topic != "All":
        query += " AND topic=?"
        params.append(topic)

    query += " ORDER BY id ASC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()

    solved = get_solved_problem_ids(session["username"])
    attempted = get_attempted_problem_ids(session["username"])

    problems = []
    for row in rows:
        problem = problem_to_dict(row)
        problem["solved"] = problem["id"] in solved
        problem["attempted"] = problem["id"] in attempted
        problems.append(problem)

    solved_in_view = sum(1 for problem in problems if problem["solved"])

    return render_template(
        "challenges.html",
        problems=problems,
        difficulties=DIFFICULTIES,
        topics=TOPICS,
        active_difficulty=difficulty,
        active_topic=topic,
        solved_in_view=solved_in_view,
    )


@app.route("/problem/<int:problem_id>", methods=["GET", "POST"])
def problem(problem_id):
    if "username" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM problems WHERE id=?", (problem_id,))
    row = cursor.fetchone()

    if row is None:
        conn.close()
        return "Problem not found", 404

    problem_data = problem_to_dict(row)
    result = None
    code = problem_data.get("starter_code") or ""

    cursor.execute("SELECT id FROM problems ORDER BY id ASC")
    all_ids = [item[0] for item in cursor.fetchall()]
    current_index = all_ids.index(problem_id)
    prev_id = all_ids[current_index - 1] if current_index > 0 else None
    next_id = (
        all_ids[current_index + 1] if current_index < len(all_ids) - 1 else None
    )

    solved = problem_id in get_solved_problem_ids(session["username"])

    if request.method == "POST":
        action = request.form["action"]
        code = request.form["code"]

        if action == "run":
            try:
                inputs = ast.literal_eval(f"[{problem_data['sample_input']}]")
                output = run_function(
                    code,
                    problem_data["function_name"],
                    inputs,
                )
                passed = outputs_equal(output, problem_data["sample_output"])
                result = format_test_result(
                    problem_data["sample_input"],
                    problem_data["sample_output"],
                    output,
                    passed,
                )
            except Exception as e:
                result = f"Runtime Error:\n{e}"

        elif action == "submit":
            if not code.strip():
                flash("Please write some code before submitting.")
                conn.close()
                return redirect(f"/problem/{problem_id}")

            status = judge(problem_id, code)

            cursor.execute(
                """
                INSERT INTO submissions (username, problem_id, code, status)
                VALUES (?, ?, ?, ?)
                """,
                (session["username"], problem_id, code, status),
            )
            conn.commit()
            conn.close()

            flash(f"Submission Status: {status}")
            return redirect(f"/problem/{problem_id}")

    conn.close()

    return render_template(
        "problem.html",
        problem=problem_data,
        result=result,
        code=code,
        prev_id=prev_id,
        next_id=next_id,
        solved=solved,
    )


@app.route("/submissions")
def submissions():
    if "username" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            submissions.id,
            problems.title,
            submissions.status,
            submissions.submitted_at
        FROM submissions
        JOIN problems ON submissions.problem_id = problems.id
        WHERE submissions.username=?
        ORDER BY submissions.submitted_at DESC
        """,
        (session["username"],),
    )
    user_submissions = cursor.fetchall()
    conn.close()

    return render_template("submissions.html", submissions=user_submissions)


@app.route("/submission/<int:submission_id>")
def submission_detail(submission_id):
    if "username" not in session:
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            submissions.id,
            problems.title,
            submissions.code,
            submissions.status,
            submissions.submitted_at
        FROM submissions
        JOIN problems ON submissions.problem_id = problems.id
        WHERE submissions.id=? AND submissions.username=?
        """,
        (submission_id, session["username"]),
    )
    submission = cursor.fetchone()
    conn.close()

    if submission is None:
        return "Submission not found", 404

    return render_template("submission.html", submission=submission)


@app.route("/leaderboard")
def leaderboard():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            username,
            COUNT(DISTINCT problem_id) AS solved
        FROM submissions
        WHERE status='Accepted'
        GROUP BY username
        ORDER BY solved DESC, username ASC
        """
    )
    board = cursor.fetchall()
    conn.close()

    return render_template("leaderboard.html", leaderboard=board)


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)
