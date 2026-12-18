
import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("dataset/elearning_dataset.csv")

print("========== DATA CLEANING STARTED ==========")

# 1. Handle missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

for column in df.columns:
    if df[column].isnull().sum() > 0:
        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())
        else:
            df[column] = df[column].fillna(
                df[column].mode()[0]
            )

print("\nMissing values handled.")

# 2. Remove duplicate records
duplicates = df.duplicated().sum()
df = df.drop_duplicates()

print("\nDuplicate records removed:", duplicates)

# 3. Convert date columns
df["SignUpDate"] = pd.to_datetime(
    df["SignUpDate"], errors="coerce"
)

df["LastActiveDate"] = pd.to_datetime(
    df["LastActiveDate"], errors="coerce"
)

# Handle invalid dates
df = df.dropna(subset=["SignUpDate", "LastActiveDate"])

# 4. Check inconsistent date records
invalid_dates = df["LastActiveDate"] < df["SignUpDate"]

print("\nInconsistent date records:", invalid_dates.sum())

# Remove records with invalid date sequence
df = df[~invalid_dates].copy()

# 5. Check numerical outliers using IQR
numeric_columns = [
    "SessionDuration",
    "SessionsPerWeek",
    "QuizScores"
]

print("\nOutlier analysis:")

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = (
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    )

    print(f"{column}: {outliers.sum()} outliers")

    # Cap outliers using IQR limits
    df[column] = df[column].clip(
        lower=lower_limit,
        upper=upper_limit
    )

# 6. Check categorical values
df["CourseName"] = df["CourseName"].astype(str).str.strip()

# 7. Encode course names
course_mapping = {
    name: index
    for index, name in enumerate(sorted(df["CourseName"].unique()))
}

df["CourseName_Encoded"] = df["CourseName"].map(course_mapping)

# 8. Ensure binary completion values
df["CourseCompletion"] = df["CourseCompletion"].astype(int)

# 9. Save cleaned dataset
df.to_csv(
    "dataset/cleaned_dataset.csv",
    index=False
)

print("\n========== CLEANING COMPLETED ==========")
print("Final dataset shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
print("\nCleaned dataset saved successfully!")
