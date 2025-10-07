
student_marks = {}

for i in range(5):
    name = input(f"Enter name of student {i + 1}: ")
    marks = int(input(f"Enter marks for {name} (out of 100): "))
    student_marks[name] = marks


total_marks = sum(student_marks.values())
average_marks = total_marks / len(student_marks)
print("\nAverage marks of the class:", average_marks)


highest_scorer = max(student_marks, key=student_marks.get)
lowest_scorer = min(student_marks, key=student_marks.get)

print("Highest scorer:", highest_scorer, "with", student_marks[highest_scorer], "marks")
print("Lowest scorer:", lowest_scorer, "with", student_marks[lowest_scorer], "marks")


print("\nStudents scoring more than 50 marks:")
for name, marks in student_marks.items():
    if marks > 50:
        print(f"{name}: {marks}")
