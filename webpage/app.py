import os
import sys
sys.path.append(".")

from flask import Flask, render_template
from analysis.data_loader import load_student_data, get_all_student_records
from analysis.missing_values import check_missing_values
from analysis.data_cleaning import clean_student_data
from analysis.top_performer import find_top_performer
from analysis.subject_average import calculate_subject_averages
from analysis.attendance_analysis import analyze_attendance, analyze_study_hours

app = Flask(__name__)
CSV_FILE = "dataset/students.csv"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/top_performer")
def top_performer():
    data = load_student_data(CSV_FILE)
    clean_data = clean_student_data(data)
    summary, headers, rows = find_top_performer(clean_data)
    return render_template("result.html", title="Top Performing Student", summary_items=summary, table_headers=headers, table_rows=rows)


@app.route("/subject_averages")
def subject_averages():
    data = load_student_data(CSV_FILE)
    clean_data = clean_student_data(data)
    summary, headers, rows = calculate_subject_averages(clean_data)
    return render_template("result.html", title="Subject Average Marks", summary_items=summary, table_headers=headers, table_rows=rows)


@app.route("/attendance")
def attendance():
    data = load_student_data(CSV_FILE)
    clean_data = clean_student_data(data)
    summary, headers, rows = analyze_attendance(clean_data)
    return render_template("result.html", title="Attendance Analysis", summary_items=summary, table_headers=headers, table_rows=rows)


@app.route("/study_hours")
def study_hours():
    data = load_student_data(CSV_FILE)
    clean_data = clean_student_data(data)
    summary, headers, rows = analyze_study_hours(clean_data)
    return render_template("result.html", title="Study Hours Analysis", summary_items=summary, table_headers=headers, table_rows=rows)


@app.route("/missing_values")
def missing_values():
    data = load_student_data(CSV_FILE)
    summary, headers, col_rows, student_rows = check_missing_values(data)
    return render_template(
        "result.html",
        title="Missing Values Report",
        summary_items=summary,
        table_headers=headers,
        table_rows=col_rows,
        secondary_title="Students With Missing Values",
        secondary_headers=["Student ID", "Name", "Missing Column(s)"],
        secondary_rows=student_rows,
    )


@app.route("/all_records")
def all_records():
    data = load_student_data(CSV_FILE)
    summary, headers, rows = get_all_student_records(data)
    return render_template("result.html", title="All Student Records", summary_items=summary, table_headers=headers, table_rows=rows)


if __name__ == "__main__":
    app.run(debug=True)
