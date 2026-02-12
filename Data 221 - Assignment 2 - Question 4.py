import pandas as pd

student_data_from_csv = pd.read_csv("student.csv")

# filtering students where studying >= 3, internet =1 , and absences <=

high_engagement_students = student_data_from_csv[
    (student_data_from_csv["studytime"] >=3) &
    (student_data_from_csv["internet"] >=1) &
    (student_data_from_csv["absences"] >=5)]

# put everything into a new csv file
high_engagement_students.to_csv("high_engagement.csv", index = False)

number_of_saved_students = len(high_engagement_students)
print("Total students saved: ", number_of_saved_students)

# for the average
students_average_grades = high_engagement_students["grade"].mean()

print("Average grade: ", round(students_average_grades, 2))