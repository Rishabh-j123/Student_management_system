🎓 Student Management System (Python)

A simple command-line based Student Management System built using Python. This project demonstrates the use of functions, dictionaries, loops, conditional statements, and exception handling to perform basic CRUD (Create, Read, Update, Delete) operations.

---

📌 Project Objective

The main goal of this project is to practice Python fundamentals by creating a menu-driven application that stores and manages student records efficiently.

Each student record contains:

- Student Name
- Student Marks

The data is stored in a Python dictionary, where:

- Key = Student Name
- Value = Student Marks

Example:

Student_grade = {
    "Rahul": 85,
    "Priya": 92
}

---

✨ Features

1. Add Student

The add_student() function is used to add a new student and their marks into the dictionary.

Purpose:

- Insert a new student record.
- Store marks with the student's name.

---

2. Update Student Marks

The update() function updates the marks of an existing student.

Purpose:

- Check whether the student exists.
- Replace old marks with new marks.

---

3. Delete Student

The delete() function removes a student's record.

Purpose:

- Search for the student.
- Delete the record safely.
- Display an appropriate message if the student does not exist.

---

4. View Students

The view() function displays all student records.

Purpose:

- Traverse the dictionary using ".items()".
- Print every student's name and marks.

---

5. Search Student

The search() function finds a student's marks.

Purpose:

- Search using the student's name.
- Display marks if found.
- Show an error message if the student does not exist.

---

6. Input Validation

The project uses try-except to prevent the program from crashing when the user enters invalid input.

Example:

Instead of entering:

1

If the user enters:

abc

the program will display an error message instead of terminating.

---

🧠 Python Concepts Used

- Functions
- Dictionaries
- Loops ("while", "for")
- Conditional Statements ("if-elif-else")
- Exception Handling ("try-except")
- CRUD Operations
- User Input
- Dictionary Methods ("items()")

---

📂 Project Structure

Student Management System
│
├── main()
├── add_student()
├── update()
├── delete()
├── view()
├── search()
└── Student_grade (Dictionary)

---

🚀 Future Improvements

This project can be expanded by adding:

- Save data into a CSV file
- Read data from CSV automatically
- Store records in a MySQL database
- GUI using Tkinter
- Login Authentication
- Student ID instead of only student name
- Percentage and Grade Calculation
- Sorting students by marks
- Export reports to Excel
- Search by multiple fields
- Convert into a web application using Flask or Django

---

📖 What I Learned

Through this project, I improved my understanding of:

- Writing reusable functions
- Organizing code into modules
- Managing data using dictionaries
- Building menu-driven applications
- Handling invalid user input
- Writing clean and readable Python code

---

💻 Author

Shreyansh Jain

Currently learning:

- Python
- Pandas
- Data Analysis
- Exploratory Data Analysis (EDA)
- Machine Learning

This project is part of my learning journey, and many more projects are coming soon

