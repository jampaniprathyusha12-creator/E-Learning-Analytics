
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_dataset.csv")

# Create folder for charts
os.makedirs("visualizations/charts", exist_ok=True)

# Set chart style
sns.set_theme(style="whitegrid")

# 1. Course Enrollment Analysis
plt.figure(figsize=(12, 6))

course_counts = df["CourseName"].value_counts()

sns.barplot(
    x=course_counts.values,
    y=course_counts.index
)

plt.title("Course Enrollment Analysis")
plt.xlabel("Number of Students")
plt.ylabel("Course Name")
plt.tight_layout()

plt.savefig("visualizations/charts/course_enrollment.png")
plt.close()


# 2. Course Completion Analysis
plt.figure(figsize=(7, 7))

completion_counts = df["CourseCompletion"].value_counts().sort_index()

plt.pie(
    completion_counts.values,
    labels=["Incomplete", "Completed"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Course Completion Status")
plt.tight_layout()

plt.savefig("visualizations/charts/course_completion.png")
plt.close()


# 3. Student Quiz Performance
plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="QuizScores",
    bins=20,
    kde=True
)

plt.title("Student Quiz Score Distribution")
plt.xlabel("Quiz Score")
plt.ylabel("Number of Students")
plt.tight_layout()

plt.savefig("visualizations/charts/quiz_performance.png")
plt.close()


# 4. Monthly Enrollment Trends
df["SignUpDate"] = pd.to_datetime(df["SignUpDate"])

df["Month"] = df["SignUpDate"].dt.to_period("M").astype(str)

monthly_enrollment = (
    df.groupby("Month")
    .size()
    .reset_index(name="Enrollments")
)

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=monthly_enrollment,
    x="Month",
    y="Enrollments",
    marker="o"
)

plt.title("Monthly Student Enrollment Trends")
plt.xlabel("Month")
plt.ylabel("Number of Enrollments")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("visualizations/charts/monthly_enrollment.png")
plt.close()


print("================================")
print("4 VISUALIZATIONS CREATED SUCCESSFULLY")
print("================================")
print("1. Course Enrollment Analysis")
print("2. Course Completion Analysis")
print("3. Student Quiz Performance")
print("4. Monthly Enrollment Trends")
print("\nCharts saved in visualizations/charts/")
