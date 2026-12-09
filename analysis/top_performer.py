import numpy as np


def find_top_performer(clean_data):
    sorted_data = clean_data.sort_values(by="Total_Marks", ascending=False)
    top = sorted_data.iloc[0]
    class_avg = round(np.mean(sorted_data["Total_Marks"]), 2)

    rows = []
    rank = 1
    for index, row in sorted_data.iterrows():
        rows.append([
            rank,
            row["Student_ID"],
            row["Name"],
            round(row["Total_Marks"], 1),
            round(row["Average_Marks"], 2),
            round(row["Attendance_Percentage"], 1),
        ])
        rank = rank + 1

    summary = [
        ("Top Performer", top["Name"] + " (" + top["Student_ID"] + ")"),
        ("Highest Total Marks", str(round(top["Total_Marks"], 1)) + " / 400"),
        ("Top Average Marks", str(round(top["Average_Marks"], 2)) + "%"),
        ("Class Average Total", str(class_avg) + " / 400"),
    ]
    headers = ["Rank", "Student ID", "Name", "Total Marks", "Average Marks", "Attendance (%)"]
    return summary, headers, rows
