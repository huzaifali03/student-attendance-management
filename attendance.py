import csv
import os

STUDENT_FILE = "students.csv"
ATTENDANCE_FILE = "attendance.csv"
# If the file does not exist then it intializes file
def initialize_files():
    if not os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Roll", "Name"])

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Roll", "Total_Days", "Present_Days"])

# used to add data of student into csv
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")

    with open(STUDENT_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([roll, name])

    with open(ATTENDANCE_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([roll, 0, 0])

    print("Student added successfully")
# takes attendance based on roll number and marks whether present or absent
def mark_attendance():
    roll = input("Enter Roll Number: ")
    status = input("Present (P) / Absent (A): ").upper()

    rows = []
    found = False

    with open(ATTENDANCE_FILE, 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)

    for row in rows[1:]:
        if row[0] == roll:
            found = True
            row[1] = str(int(row[1]) + 1)
            if status == 'P':
                row[2] = str(int(row[2]) + 1)

    if found:
        with open(ATTENDANCE_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerows(rows)
        print("Attendance marked")
    else:
        print("Student not found")
#it is used to View Attendance Report
def view_report():
    print("\nRoll | Attendance % | Status")
    print("-----------------------------")

    with open(ATTENDANCE_FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            roll, total, present = row
            total = int(total)
            present = int(present)

            if total == 0:
                percent = 0
            else:
                percent = (present / total) * 100

            status = "Defaulter" if percent < 75 else "Safe"
            print(f"{roll} | {percent:.2f}% | {status}")
# Main Menu
    initialize_files()

    while True:
        print("\n--- Smart Attendance System ---")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance Report")
        print("4. Exit")

        choice = input("Enter choice (1-4): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            mark_attendance()
        elif choice == '3':
            view_report()
        elif choice == '4':
            print("Exiting system")
            break
        else:
            print("Invalid choice")
