# Dictionary to store student names and their marks
Student_grade = {}

# Function to add a new student
def add_student(name, grade):
    Student_grade[name] = grade
    print(name, "added with", grade, "marks")

# Function to update student's marks
def update(name, grade):
    if name in Student_grade:
        Student_grade[name] = grade
        print(name, "is updated with", grade, "marks")
    else:
        print(name, "is not found")

# Function to delete a student
def delete(name):
    if name in Student_grade:
        del Student_grade[name]
        print(name, "is deleted")
    else:
        print(name, "is not found")

# Function to view all students
def view():
    if Student_grade:
        print("\nStudent Records:")
        for name, grade in Student_grade.items():
            print(f"{name}: {grade}")
    else:
        print("No students found.")

# Function to search a student
def search(name):
    if name in Student_grade:
        print(f"{name}: {Student_grade[name]}")
    else:
        print("Student not found.")

# Main function
def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. Update Marks")
        print("3. Delete Student")
        print("4. View Students")
        print("5. Search Student")
        print("6. Exit")

        # Handle invalid input
        try:
            choice = int(input("Enter your choice (1-6): "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if choice == 1:
            name = input("Enter student name: ")
            grade = int(input("Enter student marks: "))
            add_student(name, grade)

        elif choice == 2:
            name = input("Enter student name: ")
            grade = int(input("Enter updated marks: "))
            update(name, grade)

        elif choice == 3:
            name = input("Enter student name to delete: ")
            delete(name)

        elif choice == 4:
            view()

        elif choice == 5:
            name = input("Enter student name to search: ")
            search(name)

        elif choice == 6:
            print("Program ended successfully!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

# Run the program
main()