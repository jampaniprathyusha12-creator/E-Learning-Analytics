
import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_dataset.csv")

# Connect to SQLite database
connection = sqlite3.connect("database/elearning.db")

# Store dataset in database
df.to_sql(
    "students",
    connection,
    if_exists="replace",
    index=False
)

print("Dataset successfully stored in SQLite!")

cursor = connection.cursor()

# SQL Query 1: Total number of students
print("\n1. TOTAL STUDENTS")
cursor.execute("""
SELECT COUNT(DISTINCT UserID)
FROM students
""")
print(cursor.fetchall())

# SQL Query 2: Course-wise enrollment
print("\n2. COURSE-WISE ENROLLMENT")
cursor.execute("""
SELECT CourseName, COUNT(*) AS TotalEnrollments
FROM students
GROUP BY CourseName
ORDER BY TotalEnrollments DESC
""")
for row in cursor.fetchall():
    print(row)

# SQL Query 3: Average quiz score
print("\n3. AVERAGE QUIZ SCORE")
cursor.execute("""
SELECT ROUND(AVG(QuizScores), 2)
FROM students
""")
print(cursor.fetchall())

# SQL Query 4: Course completion statistics
print("\n4. COURSE COMPLETION STATISTICS")
cursor.execute("""
SELECT CourseCompletion, COUNT(*)
FROM students
GROUP BY CourseCompletion
""")
for row in cursor.fetchall():
    print(row)

# SQL Query 5: Average quiz score by course
print("\n5. COURSE-WISE AVERAGE QUIZ SCORE")
cursor.execute("""
SELECT CourseName, ROUND(AVG(QuizScores), 2)
FROM students
GROUP BY CourseName
ORDER BY AVG(QuizScores) DESC
""")
for row in cursor.fetchall():
    print(row)

# SQL Query 6: Average student satisfaction
print("\n6. AVERAGE USER SATISFACTION")
cursor.execute("""
SELECT ROUND(AVG(UserSatisfaction), 2)
FROM students
""")
print(cursor.fetchall())

# SQL Query 7: Average session duration by course
print("\n7. COURSE-WISE SESSION DURATION")
cursor.execute("""
SELECT CourseName, ROUND(AVG(SessionDuration), 2)
FROM students
GROUP BY CourseName
ORDER BY AVG(SessionDuration) DESC
""")
for row in cursor.fetchall():
    print(row)

connection.commit()
connection.close()

print("\nDATABASE AND SQL ANALYSIS COMPLETED!")
