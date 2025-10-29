# Student Grades Analyzer

# Step 1: Get number of students
num_students = int(input("Enter number of students: "))

students = {}  # Dictionary to store student names and marks

# Step 2: Take input for each student
for i in range(num_students):
    name = input(f"Enter name of student {i+1}: ")
    marks = float(input(f"Enter marks of {name}: "))
    students[name] = marks

# Step 3: Calculate average marks
total_marks = sum(students.values())
average_marks = total_marks / num_students

# Step 4: Find top performers
highest_marks = max(students.values())
top_students = [name for name, marks in students.items() if marks == highest_marks]

# Step 5: Display results
print("\n📊 --- Student Grades Report ---")
for name, marks in students.items():
    print(f"{name}: {marks}")

print(f"\n🏁 Class Average: {average_marks:.2f}")
print(f"🌟 Top Performer(s): {', '.join(top_students)} with {highest_marks} marks")
