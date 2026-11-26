
import json
import os

FILE_NAME = "students.json"


# Load Students From File
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Save Students To File
def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


# Calculate Grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 35:
        return "D"
    else:
        return "Fail"


# Add Student
def add_student():
    print("\n--- ADD STUDENT ---")

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    roll_no = input("Enter Roll Number: ").strip()

    if not roll_no.isdigit():
        print("Roll Number must be a number!")
        return

    roll_no = int(roll_no)

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number already exists!")
            return

    try:
        marks = float(input("Enter Marks (out of 500): "))

        if marks < 0 or marks > 500:
            print("Marks must be between 0 and 500!")
            return

    except ValueError:
        print("Please enter valid marks!")
        return

    percentage = (marks / 500) * 100
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "percentage": round(percentage, 2),
        "grade": grade
    }

    students.append(student)
    save_students()

    print("\nStudent Added Successfully!")
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)


# View All Students
def view_students():
    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No Student Records Found!")
        return

    for student in students:
        print("-------------------------")
        print("Name:", student["name"])
        print("Roll No:", student["roll_no"])
        print("Marks:", student["marks"], "/ 500")
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])


# Search Student
def search_student():
    print("\n--- SEARCH STUDENT ---")

    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Invalid Roll Number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll No:", student["roll_no"])
            print("Marks:", student["marks"])
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])
            return

    print("Student Not Found!")


# Update Student
def update_student():
    print("\n--- UPDATE STUDENT ---")

    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Invalid Roll Number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:

            print("Current Name:", student["name"])
            new_name = input("Enter New Name (Enter to skip): ").strip()

            if new_name:
                student["name"] = new_name

            new_marks = input("Enter New Marks (Enter to skip): ").strip()

            if new_marks:
                try:
                    marks = float(new_marks)

                    if marks < 0 or marks > 500:
                        print("Marks must be between 0 and 500!")
                        return

                    student["marks"] = marks
                    student["percentage"] = round(
                        (marks / 500) * 100, 2
                    )
                    student["grade"] = calculate_grade(
                        student["percentage"]
                    )

                except ValueError:
                    print("Invalid Marks!")
                    return

            save_students()
            print("Student Updated Successfully!")
            return

    print("Student Not Found!")


# Delete Student
def delete_student():
    print("\n--- DELETE STUDENT ---")

    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Invalid Roll Number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:

            confirm = input(
                "Are you sure you want to delete? (yes/no): "
            ).lower()

            if confirm == "yes":
                students.remove(student)
                save_students()
                print("Student Deleted Successfully!")
            else:
                print("Delete Cancelled!")

            return

    print("Student Not Found!")


# Student Result
def student_result():
    print("\n--- STUDENT RESULT ---")

    try:
        roll_no = int(input("Enter Roll Number: "))
    except ValueError:
        print("Invalid Roll Number!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nName:", student["name"])
            print("Total Marks:", student["marks"], "/ 500")
            print("Percentage:", student["percentage"], "%")
            print("Grade:", student["grade"])

            if student["percentage"] >= 35:
                print("Result: PASS")
            else:
                print("Result: FAIL")

            return

    print("Student Not Found!")


# Find Topper
def find_topper():
    print("\n--- CLASS TOPPER ---")

    if not students:
        print("No Student Records Found!")
        return

    topper = max(students, key=lambda s: s["percentage"])

    print("Topper Name:", topper["name"])
    print("Roll Number:", topper["roll_no"])
    print("Percentage:", topper["percentage"], "%")
    print("Grade:", topper["grade"])


# Class Statistics
def class_statistics():
    print("\n--- CLASS STATISTICS ---")

    if not students:
        print("No Student Records Found!")
        return

    total_students = len(students)
    total_marks = sum(s["marks"] for s in students)
    average = total_marks / total_students
    passed = sum(1 for s in students if s["percentage"] >= 35)
    failed = total_students - passed

    print("Total Students:", total_students)
    print("Average Marks:", round(average, 2))
    print("Passed Students:", passed)
    print("Failed Students:", failed)


# Main Menu
def main():

    while True:

        print("\n================================")
        print("    STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Student Result")
        print("7. Find Topper")
        print("8. Class Statistics")
        print("9. Exit")

        choice = input("\nEnter Your Choice (1-9): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            student_result()

        elif choice == "7":
            find_topper()

        elif choice == "8":
            class_statistics()

        elif choice == "9":
            print("Thank You For Using Student Management System!")
            break

        else:
            print("Invalid Choice! Please Select 1 to 9.")


# Start Project
if __name__ == "__main__":
    main()
