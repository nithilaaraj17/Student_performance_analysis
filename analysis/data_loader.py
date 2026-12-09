import pandas as pd


def load_student_data(file_path):
    data = pd.read_csv(file_path)
    return data


def get_all_student_records(data):
    table = data.fillna("Missing")
    headers = list(table.columns)
    rows = table.values.tolist()
    summary = [
        ("Total Students", len(data)),
        ("Total Columns", len(headers)),
    ]
    return summary, headers, rows
