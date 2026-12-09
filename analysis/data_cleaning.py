import numpy as np


def clean_student_data(data):
    
    clean_data = data.copy()

    
    columns = ["Math", "Science", "English", "Computer", "Attendance_Percentage", "Study_Hours_Per_Week"]
    for col in columns:
        avg = round(np.mean(clean_data[col].dropna()), 1)
        clean_data[col] = clean_data[col].fillna(avg)

    
    clean_data["Total_Marks"] = clean_data["Math"] + clean_data["Science"] + clean_data["English"] + clean_data["Computer"]
    clean_data["Average_Marks"] = round(clean_data["Total_Marks"] / 4, 2)

    return clean_data
