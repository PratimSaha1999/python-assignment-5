# Step 1: Define a dictionary with student names and their marks
student_marks = {
    "Alice": 85,
    "Bob": 78,
    "Charlie": 92,
    "David": 74,
    "Eva": 88
}

# Step 2: Ask user to input a student's name
student_name = input("Enter the student's name: ")

# Step 3: Retrieve and display the marks or show an error message
if student_name in student_marks:
    print(f"{student_name}'s marks: {student_marks[student_name]}")
else:
    print(f"Student '{student_name}' not found in the record.")
