
# E-Learning Platform Data Analysis

## Project Overview

E-Learning Platform Data Analysis is a data analytics project that studies learner activities, course enrollment, course completion, quiz performance, and student satisfaction.

The project processes an e-learning dataset, cleans the data, stores it in an SQLite database, performs SQL analysis, and presents the results through an interactive web dashboard.

## Objectives

- Analyze learner participation and course enrollment.
- Study course completion patterns.
- Evaluate quiz performance.
- Understand student satisfaction.
- Present useful insights through visualizations.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite
- SQL
- Flask
- HTML, CSS and JavaScript
- Chart.js

## Project Structure

```text
E-Learning-Analytics/
│
├── dataset/
│   ├── elearning_dataset.csv
│   └── cleaned_dataset.csv
│
├── preprocessing/
│   ├── inspect_data.py
│   ├── data_analysis.py
│   └── clean_data.py
│
├── database/
│   ├── database_setup.py
│   └── elearning.db
│
├── visualizations/
│   ├── charts.py
│   └── charts/
│
├── backend/
│   └── app.py
│
├── frontend/
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── style.css
│       └── script.js
│
├── requirements.txt
└── README.md
```

## Data Processing

The dataset is inspected and cleaned using Python.

The preprocessing operations include:
- Checking missing values.
- Identifying duplicate records.
- Handling numerical outliers.
- Cleaning inconsistent course names.
- Processing date columns.
- Encoding course names.

## Data Analysis and Visualizations

The project includes four visualizations:

1. Course Enrollment Analysis
2. Course Completion Analysis
3. Quiz Performance Analysis
4. Monthly Enrollment Analysis

## Database and SQL Analysis

The cleaned dataset is stored in an SQLite database.

SQL queries are used to analyze:
- Total learners.
- Course-wise enrollment.
- Average quiz scores.
- Course completion.
- Course-wise performance.
- Student satisfaction.
- Average learning session duration.

## Web Dashboard

The Flask web application presents learner statistics, course information, quiz performance, and team information through an interactive dashboard.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd E-Learning-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment on Windows

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run preprocessing

```bash
python preprocessing/inspect_data.py
python preprocessing/data_analysis.py
python preprocessing/clean_data.py
```

### 7. Create the database

```bash
python database/database_setup.py
```

### 8. Generate visualizations

```bash
python visualizations/charts.py
```

### 9. Start the Flask application

```bash
python backend/app.py
```

Open this address in your browser:

http://127.0.0.1:5000/

## Team Members

1. Surya Teja
2. Shanmukha Priya
3. Prathyusha
4. Manvitha
5. Srimahi

## Conclusion

This project uses data analytics, SQL, visualizations, and web technologies to understand e-learning activities and provide meaningful insights into learner performance and course engagement.
