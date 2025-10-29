student_grades = {"Alice": [88, 92, 78], "Bob": [75, 80, 85], "Charlie": [95, 89, 90]}

for student, grades in student_grades.items():
    average = sum(grades) / len(grades)
    print(f"{student}'s average grade: {average:.2f}")

averages = {student: sum(grades)/len(grades) for student, grades in student_grades.items()}

highest_student = max(averages, key=averages.get)
lowest_student = min(averages, key=averages.get)

print(f"Highest average: {highest_student} with {averages[highest_student]:.2f}")
print(f"Lowest average: {lowest_student} with {averages[lowest_student]:.2f}")
