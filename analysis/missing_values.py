import pandas as pd


def check_missing_values(data):
    missing_counts = data.isnull().sum()
    total_missing = int(missing_counts.sum())

    col_rows = []
    cols_with_missing = 0

    for col in data.columns:
        count = int(missing_counts[col])
        if count > 0:
            status = "Has Missing Data"
            cols_with_missing = cols_with_missing + 1
        else:
            status = "Complete"
        col_rows.append([col, count, status])

    student_rows = []
    for index, row in data.iterrows():
        missing_cols = []
        for col in data.columns:
            if pd.isna(row[col]):
                missing_cols.append(col)

        if len(missing_cols) > 0:
            student_rows.append([row["Student_ID"], row["Name"], ", ".join(missing_cols)])

    summary = [
        ("Total Missing Cells", total_missing),
        ("Columns With Missing Data", cols_with_missing),
        ("Students With Missing Data", len(student_rows)),
    ]
    headers = ["Column Name", "Missing Count", "Status"]
    return summary, headers, col_rows, student_rows
