import numpy as np


def analyze_attendance(clean_data):
    attendance = clean_data["Attendance_Percentage"]
    avg_att = round(np.mean(attendance), 2)
    high_att = round(np.max(attendance), 1)
    low_att = round(np.min(attendance), 1)

    good = 0
    average = 0
    low = 0
    rows = []

    sorted_data = clean_data.sort_values(by="Attendance_Percentage", ascending=False)
    for index, row in sorted_data.iterrows():
        percent = round(row["Attendance_Percentage"], 1)
        if percent >= 85:
            status = "Good"
            good = good + 1
        elif percent >= 75:
            status = "Average"
            average = average + 1
        else:
            status = "Low"
            low = low + 1

        rows.append([row["Student_ID"], row["Name"], str(percent) + "%", round(row["Average_Marks"], 2), status])

    summary = [
        ("Average Attendance", str(avg_att) + "%"),
        ("Highest Attendance", str(high_att) + "%"),
        ("Lowest Attendance", str(low_att) + "%"),
        ("Good (85%+)", str(good) + " students"),
        ("Average (75%-84%)", str(average) + " students"),
        ("Low (<75%)", str(low) + " students"),
    ]
    headers = ["Student ID", "Name", "Attendance", "Average Marks", "Status"]
    return summary, headers, rows


def analyze_study_hours(clean_data):
    hours = clean_data["Study_Hours_Per_Week"]
    avg_hours = round(np.mean(hours), 2)
    high_hours = round(np.max(hours), 1)
    low_hours = round(np.min(hours), 1)

    high_marks = []
    low_marks = []
    rows = []

    sorted_data = clean_data.sort_values(by="Study_Hours_Per_Week", ascending=False)
    for index, row in sorted_data.iterrows():
        h = round(row["Study_Hours_Per_Week"], 1)
        marks = round(row["Average_Marks"], 2)

        if h >= 15:
            high_marks.append(marks)
        else:
            low_marks.append(marks)

        if h >= 18:
            level = "High"
        elif h >= 10:
            level = "Moderate"
        else:
            level = "Low"

        rows.append([row["Student_ID"], row["Name"], h, marks, level])

    high_avg = round(np.mean(high_marks), 2) if len(high_marks) > 0 else 0
    low_avg = round(np.mean(low_marks), 2) if len(low_marks) > 0 else 0

    summary = [
        ("Average Study Hours / Week", avg_hours),
        ("Maximum Hours / Week", high_hours),
        ("Minimum Hours / Week", low_hours),
        ("Avg Marks (15+ hrs/week)", high_avg),
        ("Avg Marks (< 15 hrs/week)", low_avg),
    ]
    headers = ["Student ID", "Name", "Study Hours / Week", "Average Marks", "Study Level"]
    return summary, headers, rows
