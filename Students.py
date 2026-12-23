student_name = input("Enter student name: ")
total_marks = int(input("Enter total marks obtained: "))
maximum_marks = int(input("Enter maximum marks: "))

passing_percentage = 40
percentage = (total_marks / maximum_marks) * 100

print(f"\nStudent Name: {student_name}")
print(f"Marks: {total_marks}/{maximum_marks}")
print(f"Percentage: {percentage:.2f}%")

if percentage >= passing_percentage:
    print("Result: PASS")
else:
    print("Result: FAIL")

    