import csv
import argparse

parser = argparse.ArgumentParser(
    description="Student Record Management System"
)

parser.add_argument(
    "--file",
    default="students.csv",
    help="CSV file containing student records"
)

args = parser.parse_args()

try:
    with open(args.file, "r", newline="") as file:
        reader = csv.DictReader(file)
        students = list(reader)

    print("\nStudent Records")
    print("=" * 50)

    for student in students:
        print(
            "Roll Number:", student["Roll Number"],
            "| Name:", student["Name"],
            "| Marks:", student["Marks"]
        )

    roll_number = input("\nEnter Roll Number to search: ")

    found = False

    for student in students:
        if student["Roll Number"] == roll_number:
            print("\nStudent Found!")
            print("Roll Number:", student["Roll Number"])
            print("Name:", student["Name"])
            print("Marks:", student["Marks"])
            found = True
            break

    if not found:
        print("Student not found.")

except FileNotFoundError:
    print("Error: File not found.")