
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/elearning_dataset.csv")

print("\n========== NUMERICAL ANALYSIS ==========")
print(df.describe())

print("\n========== COURSE NAMES ==========")
print(df["CourseName"].value_counts())

print("\n========== COURSE COMPLETION VALUES ==========")
print(df["CourseCompletion"].value_counts().sort_index())

print("\n========== USER SATISFACTION VALUES ==========")
print(df["UserSatisfaction"].value_counts().sort_index())

print("\n========== QUIZ SCORE RANGE ==========")
print("Minimum:", df["QuizScores"].min())
print("Maximum:", df["QuizScores"].max())
print("Average:", df["QuizScores"].mean())

print("\n========== SESSION DURATION RANGE ==========")
print("Minimum:", df["SessionDuration"].min())
print("Maximum:", df["SessionDuration"].max())

print("\n========== SESSIONS PER WEEK ==========")
print(df["SessionsPerWeek"].value_counts().sort_index())

print("\n========== DATE ANALYSIS ==========")

df["SignUpDate"] = pd.to_datetime(
    df["SignUpDate"], errors="coerce"
)

df["LastActiveDate"] = pd.to_datetime(
    df["LastActiveDate"], errors="coerce"
)

print("Signup date range:")
print(df["SignUpDate"].min(), "to", df["SignUpDate"].max())

print("\nLast active date range:")
print(df["LastActiveDate"].min(), "to", df["LastActiveDate"].max())

print("\nInvalid signup dates:", df["SignUpDate"].isna().sum())
print("Invalid activity dates:", df["LastActiveDate"].isna().sum())

print("\n========== ANALYSIS COMPLETED ==========")
