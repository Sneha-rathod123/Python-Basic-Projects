# ==============================
# STUDENT MANAGEMENT SYSTEM
# ==============================

import csv
student_record = {}

# ------------------------------
# Load data from CSV file
# ------------------------------
def load_data():
    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)  # Skip heading

            for row in reader:
                roll = int(row[0])
                name = row[1]
                marks = list(map(float, row[2].split(",")))
                percentage = float(row[3])
                grade = row[4]

                student_record[roll] = {
                    "name": name,
                    "marks": marks,
                    "percentage": percentage,
                    "grade": grade
                }
    except FileNotFoundError:
        pass


# ------------------------------
# Save data to CSV file
# ------------------------------
def save_data():
    with open("students.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(
            ["Roll", "Name", "Marks", "Percentage", "Grade"]
        )

        for roll, data in student_record.items():
            writer.writerow([
                roll,
                data["name"],
                ",".join(map(str, data["marks"])),
                data["percentage"],
                data["grade"]
            ])


# ------------------------------
# Grade Calculation
# ------------------------------
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B+"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "Fail"


# ------------------------------
# Add Rank
# ------------------------------
def add_rank():
    sorted_students = sorted(
        student_record.items(),
        key=lambda x: x[1]["percentage"],
        reverse=True
    )

    rank = 1
    for roll, data in sorted_students:
        student_record[roll]["rank"] = rank
        rank += 1


# ------------------------------
# Sort Students
# ------------------------------
def sort_students():
    if len(student_record) == 0:
        print("No records found.")
        return

    sorted_students = sorted(
        student_record.items(),
        key=lambda x: x[1]["percentage"],
        reverse=True
    )

    print("\n===== STUDENTS SORTED BY PERCENTAGE =====")

    for roll, data in sorted_students:
        print("--------------------------------")
        print("Roll No    :", roll)
        print("Name       :", data["name"])
        print("Percentage :", round(data["percentage"], 2))
        print("Rank       :", data.get("rank"))


# ------------------------------
# Class Report
# ------------------------------
def class_report():
    if len(student_record) == 0:
        print("No records found.")
        return

    topper = max(
        student_record.items(),
        key=lambda x: x[1]["percentage"]
    )

    total = 0
    pass_count = 0
    fail_count = 0

    for data in student_record.values():
        total += data["percentage"]

        if data["grade"] == "Fail":
            fail_count += 1
        else:
            pass_count += 1

    average = total / len(student_record)

    print("\n===== CLASS REPORT =====")
    print("Topper :", topper[1]["name"])
    print("Top Percentage :", round(topper[1]["percentage"], 2))
    print("Average Percentage :", round(average, 2))
    print("Pass Students :", pass_count)
    print("Fail Students :", fail_count)


# ------------------------------
# Load old records
# ------------------------------
load_data()
add_rank()

# ==============================
# MAIN PROGRAM
# ==============================
while True:
    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. View All")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort Students")
    print("7. Class Report")
    print("8. Exit")

    choice = input("Enter your choice: ")

    # Add Student
    if choice == "1":
        roll_no = int(input("Enter Roll Number: "))

        if roll_no in student_record:
            print("Roll Number already exists!")
        else:
            name = input("Enter Student Name: ")

            marks = []

            for i in range(5):
                m = float(
                    input(f"Enter Marks of Subject {i+1}: ")
                )
                marks.append(m)

            percentage = sum(marks) / 5
            grade = calculate_grade(percentage)

            student_record[roll_no] = {
                "name": name,
                "marks": marks,
                "percentage": percentage,
                "grade": grade
            }

            add_rank()
            save_data()

            print("\n=== Record Added Successfully ===")
            print(
                f"Name: {name} | Roll: {roll_no} | %: {percentage:.2f} | Grade: {grade}"
            )

    # View All
    elif choice == "2":
        if len(student_record) == 0:
            print("No records found.")
        else:
            print("\n===== ALL STUDENTS =====")

            for roll, data in student_record.items():
                print("--------------------------------")
                print("Roll No    :", roll)
                print("Name       :", data["name"])
                print("Marks      :", data["marks"])
                print("Percentage :", round(data["percentage"], 2))
                print("Grade      :", data["grade"])
                print("Rank       :", data.get("rank"))

    # Search Student
    elif choice == "3":
        roll_no = int(
            input("Enter Roll Number to Search: ")
        )

        if roll_no in student_record:
            data = student_record[roll_no]

            print("\nStudent Found")
            print("Name       :", data["name"])
            print("Roll No    :", roll_no)
            print("Marks      :", data["marks"])
            print("Percentage :", round(data["percentage"], 2))
            print("Grade      :", data["grade"])
            print("Rank       :", data.get("rank"))
        else:
            print("Student not found.")

    # Update Student
    elif choice == "4":
        roll_no = int(
            input("Enter Roll Number to Update: ")
        )

        if roll_no in student_record:
            name = input("Enter New Name: ")

            marks = []

            for i in range(5):
                m = float(
                    input(f"Enter New Marks of Subject {i+1}: ")
                )
                marks.append(m)

            percentage = sum(marks) / 5
            grade = calculate_grade(percentage)

            student_record[roll_no] = {
                "name": name,
                "marks": marks,
                "percentage": percentage,
                "grade": grade
            }

            add_rank()
            save_data()

            print("Record Updated Successfully!")
        else:
            print("Student not found.")

    # Delete Student
    elif choice == "5":
        roll_no = int(
            input("Enter Roll Number to Delete: ")
        )

        if roll_no in student_record:
            del student_record[roll_no]

            add_rank()
            save_data()

            print("Record Deleted Successfully!")
        else:
            print("Student not found.1")

    # Sort Students
    elif choice == "6":
        sort_students()

    # Class Report
    elif choice == "7":
        class_report()

    # Exit
    elif choice == "8":
        print("Program ended...")
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")