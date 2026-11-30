import csv

import os

from datetime import date, datetime

 

STUDENTS_FILE = "students.csv"

ATTENDANCE_FILE = "attendance.csv"

 

def ensure_files():

    if not os.path.exists(STUDENTS_FILE):

        with open(STUDENTS_FILE, "w", newline="") as f:

            csv.writer(f).writerow(["student_id", "name", "class_name"])

    if not os.path.exists(ATTENDANCE_FILE):

        with open(ATTENDANCE_FILE, "w", newline="") as f:

            csv.writer(f).writerow(["student_id", "date", "status"])

 

def add_student():

    student_id = input("Enter student ID: ").strip()

    name = input("Enter student name: ").strip()

    class_name = input("Enter class/section: ").strip()

    if not student_id or not name:

        print("Student ID and name are required.")

        return

    with open(STUDENTS_FILE, "r", newline="") as f:

        rows = list(csv.DictReader(f))

    if any(row["student_id"] == student_id for row in rows):

        print("This student ID already exists.")

        return

    with open(STUDENTS_FILE, "a", newline="") as f:

        csv.writer(f).writerow([student_id, name, class_name])

    print("Student added successfully.")

 

def list_students():

    with open(STUDENTS_FILE, "r", newline="") as f:

        students = list(csv.DictReader(f))

    if not students:

        print("No students found.")

        return []

    print("\nID       Name                     Class")

    print("-" * 48)

    for s in students:

        print(f'{s["student_id"]:<8} {s["name"]:<24} {s["class_name"]}')

    return students

 

def mark_attendance():

    students = list_students()

    if not students:

        return

    student_id = input("\nEnter student ID: ").strip()

    if not any(s["student_id"] == student_id for s in students):

        print("Student ID not found.")

        return

    status = input("Enter status (P/A): ").strip().upper()

    if status not in ("P", "A"):

        print("Invalid status. Enter P for Present or A for Absent.")

        return

    attendance_date = input("Date (YYYY-MM-DD, blank for today): ").strip()

    if not attendance_date:

        attendance_date = date.today().isoformat()

    try:

        datetime.strptime(attendance_date, "%Y-%m-%d")

    except ValueError:

        print("Invalid date format.")

        return

    with open(ATTENDANCE_FILE, "a", newline="") as f:

        csv.writer(f).writerow([student_id, attendance_date, status])

    print("Attendance saved successfully.")

 

def view_attendance():

    target_date = input("Enter date (YYYY-MM-DD): ").strip()

    with open(ATTENDANCE_FILE, "r", newline="") as f:

        records = list(csv.DictReader(f))

    matches = [r for r in records if r["date"] == target_date]

    print(f"\nAttendance for {target_date}")

    print("-" * 36)

    if not matches:

        print("No attendance records found.")

        return

    for r in matches:

        print(f'Student ID: {r["student_id"]} | Status: {r["status"]}')

 

def attendance_report():

    student_id = input("Enter student ID for report: ").strip()

    with open(STUDENTS_FILE, "r", newline="") as f:

        students = list(csv.DictReader(f))

    student = next((s for s in students if s["student_id"] == student_id), None)

    if not student:

        print("Student ID not found.")

        return

    with open(ATTENDANCE_FILE, "r", newline="") as f:

        records = [r for r in csv.DictReader(f) if r["student_id"] == student_id]

    total = len(records)

    present = sum(1 for r in records if r["status"] == "P")

    absent = total - present

    percentage = (present / total * 100) if total else 0

    print(f'\nReport: {student["name"]} ({student_id})')

    print(f"Total marked days : {total}")

    print(f"Present           : {present}")

    print(f"Absent            : {absent}")

    print(f"Attendance        : {percentage:.2f}%")

 

def main():

    ensure_files()

    while True:

        print("\n===== STUDENT ATTENDANCE MANAGEMENT SYSTEM =====")

        print("1. Add Student")

        print("2. View Students")

        print("3. Mark Attendance")

        print("4. View Attendance by Date")

        print("5. Student Attendance Report")

        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":

            add_student()

        elif choice == "2":

            list_students()

        elif choice == "3":

            mark_attendance()

        elif choice == "4":

            view_attendance()

        elif choice == "5":

            attendance_report()

        elif choice == "0":

            print("Thank you for using the system.")

            break

        else:

            print("Invalid choice. Please try again.")

 

if __name__ == "__main__":

    main()
