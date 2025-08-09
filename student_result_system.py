import mysql.connector
from tabulate import tabulate

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",          # Change to your MySQL username
    password="Vasshy@2005",  # Change to your MySQL password
    database="student_db"
)
cursor = db.cursor()

# Function to add student
def add_student():
    roll_no = int(input("Enter Roll No: "))
    name = input("Enter Name: ")
    s_class = input("Enter Class: ")
    maths = int(input("Enter Maths Marks: "))
    science = int(input("Enter Science Marks: "))
    english = int(input("Enter English Marks: "))
    cursor.execute("INSERT INTO students VALUES (%s, %s, %s, %s, %s, %s)",
                   (roll_no, name, s_class, maths, science, english))
    db.commit()
    print("✅ Student added successfully!")

# Function to view all students
def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if rows:
        print(tabulate(rows, headers=["Roll No", "Name", "Class", "Maths", "Science", "English"], tablefmt="grid"))
    else:
        print("No records found.")

# Function to search student
def search_student():
    roll_no = int(input("Enter Roll No to search: "))
    cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll_no,))
    row = cursor.fetchone()
    if row:
        print(tabulate([row], headers=["Roll No", "Name", "Class", "Maths", "Science", "English"], tablefmt="grid"))
    else:
        print("❌ Student not found.")

# Function to update marks
def update_marks():
    roll_no = int(input("Enter Roll No to update: "))
    maths = int(input("Enter new Maths Marks: "))
    science = int(input("Enter new Science Marks: "))
    english = int(input("Enter new English Marks: "))
    cursor.execute("UPDATE students SET maths=%s, science=%s, english=%s WHERE roll_no=%s",
                   (maths, science, english, roll_no))
    db.commit()
    print("✅ Marks updated successfully!")

# Function to delete student
def delete_student():
    roll_no = int(input("Enter Roll No to delete: "))
    cursor.execute("DELETE FROM students WHERE roll_no=%s", (roll_no,))
    db.commit()
    print("✅ Student deleted successfully!")

# Function to generate report
def generate_report():
    roll_no = int(input("Enter Roll No for report: "))
    cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll_no,))
    row = cursor.fetchone()
    if row:
        total = row[3] + row[4] + row[5]
        percentage = total / 3
        grade = "A" if percentage >= 90 else "B" if percentage >= 75 else "C" if percentage >= 50 else "F"
        print("\n📄 Report Card")
        print(tabulate([[row[0], row[1], row[2], row[3], row[4], row[5], total, percentage, grade]],
                       headers=["Roll No", "Name", "Class", "Maths", "Science", "English", "Total", "Percentage", "Grade"],
                       tablefmt="grid"))
    else:
        print("❌ Student not found.")

# Main menu
while True:
    print("\n===== Student Result Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Generate Report")
    print("7. Exit")
    
    choice = input("Enter choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        generate_report()
    elif choice == "7":
        print("Exiting... ✅")
        break
    else:
        print("❌ Invalid choice. Please try again.")
