
from flask import Flask, jsonify, render_template
import sqlite3
import pandas as pd

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

DATABASE = "database/elearning.db"


def get_database_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/summary")
def summary():
    connection = get_database_connection()

    total_users = connection.execute(
        "SELECT COUNT(DISTINCT UserID) FROM students"
    ).fetchone()[0]

    completed = connection.execute(
        "SELECT COUNT(*) FROM students WHERE CourseCompletion = 1"
    ).fetchone()[0]

    average_score = connection.execute(
        "SELECT AVG(QuizScores) FROM students"
    ).fetchone()[0]

    average_satisfaction = connection.execute(
        "SELECT AVG(UserSatisfaction) FROM students"
    ).fetchone()[0]

    connection.close()

    return jsonify({
        "total_users": total_users,
        "completed_courses": completed,
        "average_quiz_score": round(average_score, 2),
        "average_satisfaction": round(average_satisfaction, 2)
    })


@app.route("/api/courses")
def courses():
    connection = get_database_connection()

    results = connection.execute("""
        SELECT CourseName, COUNT(*) AS enrollment
        FROM students
        GROUP BY CourseName
        ORDER BY enrollment DESC
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in results])


@app.route("/api/completion")
def completion():
    connection = get_database_connection()

    results = connection.execute("""
        SELECT CourseCompletion, COUNT(*) AS total
        FROM students
        GROUP BY CourseCompletion
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in results])


@app.route("/api/quiz-performance")
def quiz_performance():
    connection = get_database_connection()

    results = connection.execute("""
        SELECT CourseName, ROUND(AVG(QuizScores), 2) AS average_score
        FROM students
        GROUP BY CourseName
        ORDER BY average_score DESC
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in results])


@app.route("/api/satisfaction")
def satisfaction():
    connection = get_database_connection()

    results = connection.execute("""
        SELECT UserSatisfaction, COUNT(*) AS total
        FROM students
        GROUP BY UserSatisfaction
        ORDER BY UserSatisfaction
    """).fetchall()

    connection.close()

    return jsonify([dict(row) for row in results])


if __name__ == "__main__":
    app.run(debug=True)
