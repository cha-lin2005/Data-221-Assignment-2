import pandas as pd

student_data_from_csv = pd.read_csv("student.csv")

def student_data(grade):
    if grade <= 9:
        return "Low"
    elif 10 <= grade <= 14:
        return "Medium"
    else:
        return "High"

student_data_from_csv["grade_band"] = student_data_from_csv["grade"].apply(student_data)

grade_table_summary = student_data_from_csv.groupby("grade_band").agg(
    number_of_students=("grade", "count"),
    average_absences=("absences", "mean"),
    percent_of_students_with_internet_access=("internet", lambda x: x.mean() * 100)
)

# make table print cleaner
grade_table_summary = grade_table_summary.round({
    "average_absences": 2,
    "percent_of_students_with_internet_access": 2
})

grade_table_summary.index.name = "grade_band"

grade_table_summary.to_csv("student_bands.csv")

print("\nStudent Grade Band Summary:\n")
print(grade_table_summary.to_string())