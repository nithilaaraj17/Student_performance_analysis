import numpy as np


def calculate_subject_averages(clean_data):
    subjects = ["Math", "Science", "English", "Computer"]
    rows = []
    all_avgs = []

    best_subject = ""
    best_avg = 0
    weak_subject = ""
    weak_avg = 100

    for subject in subjects:
        marks = clean_data[subject]
        avg = round(np.mean(marks), 2)
        high = round(np.max(marks), 1)
        low = round(np.min(marks), 1)

        all_avgs.append(avg)
        rows.append([subject, avg, high, low])

        if avg > best_avg:
            best_avg = avg
            best_subject = subject
        if avg < weak_avg:
            weak_avg = avg
            weak_subject = subject

    overall_avg = round(np.mean(all_avgs), 2)

    summary = [
        ("Overall Average", overall_avg),
        ("Highest Subject", best_subject + " (" + str(best_avg) + ")"),
        ("Lowest Subject", weak_subject + " (" + str(weak_avg) + ")"),
    ]
    headers = ["Subject", "Average Marks", "Highest Marks", "Lowest Marks"]
    return summary, headers, rows
