
grade_A_count = 0
grade_B_count = 0
grade_C_count = 0
fail_count = 0

for i in range(5):
    marks = int(input(f"Enter marks for subject {i + 1}: "))
    
    if marks > 100:
        print("Invalid marks entered (over 100). Stopping input.")
        break
    
    if marks >= 90:
        grade_A_count += 1
    elif marks >= 75:
        grade_B_count += 1
    elif marks >= 50:
        grade_C_count += 1
    else:
        fail_count += 1

print("\nGrade A subjects:", grade_A_count)
print("Grade B subjects:", grade_B_count)
print("Grade C subjects:", grade_C_count)
print("Failed subjects:", fail_count)
