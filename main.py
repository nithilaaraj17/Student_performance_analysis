from analysis.data_loader import load_student_data
from analysis.missing_values import check_missing_values
from analysis.data_cleaning import clean_student_data
from analysis.top_performer import find_top_performer
from analysis.subject_average import calculate_subject_averages
from analysis.attendance_analysis import analyze_attendance, analyze_study_hours


raw_data = load_student_data("dataset/students.csv")
clean_data = clean_student_data(raw_data)


missing_summary, missing_headers, col_rows, student_rows = check_missing_values(raw_data)
top_summary, top_headers, top_rows = find_top_performer(clean_data)
sub_summary, sub_headers, sub_rows = calculate_subject_averages(clean_data)
att_summary, att_headers, att_rows = analyze_attendance(clean_data)
study_summary, study_headers, study_rows = analyze_study_hours(clean_data)


report = open("reports/student_performance_report.txt", "w")

sections = [
    ("MISSING VALUES", missing_summary),
    ("TOP PERFORMER", top_summary),
    ("SUBJECT AVERAGES", sub_summary),
    ("ATTENDANCE ANALYSIS", att_summary),
    ("STUDY HOURS ANALYSIS", study_summary),
]

for title, items in sections:
    print("=== " + title + " ===")
    report.write("=== " + title + " ===\n")

    for label, value in items:
        print(label + ":", value)
        report.write(label + ": " + str(value) + "\n")

    print("")
    report.write("\n")

report.close()
print("Report saved to reports/student_performance_report.txt")
