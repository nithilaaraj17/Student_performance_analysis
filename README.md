1.Student Performance Data Analysis

A beginner-friendly Python project that analyses student performance data using **Pandas** and **NumPy**, with a simple **Flask** webpage to view results as text, numbers, and tables.

2. Features

- Identify Top Performer — Finds the student with the highest total marks and ranks all students.
- Calculate Subject Averages — Computes average, highest, and lowest marks for each subject.
- Analyse Attendance — Summarizes attendance percentages and groups students (`Good`, `Average`, `Low`).
- Analyse Study Hours — Analyses weekly study hours and compares marks between study groups.
- Check Missing Values — Detects missing cells by column and lists affected students.
- View All Student Records — Displays the full student dataset from CSV.

3. Project Structure


student performance analysis/
├── main.py
├── requirements.txt
├── analysis/
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── missing_values.py
│   ├── top_performer.py
│   ├── subject_average.py
│   └── attendance_analysis.py
├── webpage/
│   ├── app.py
│   ├── templates/
│   │   ├── index.html
│   │   └── result.html
│   └── static/
│       └── style.css
├── dataset/
│   └── students.csv
└── reports/




 How to Run

1. Run Terminal Analysis
```powershell
.\venv\Scripts\python.exe main.py
```
Prints the analysis summary in the terminal and saves a text report to `reports/student_performance_report.txt`.

#2. Run the Flask Webpage
```powershell
.\venv\Scripts\python.exe webpage/app.py
```
Open `http://127.0.0.1:5000` in your browser and click any option on the homepage to view the results.
