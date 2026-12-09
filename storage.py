
import csv
import os

FILE_NAME = "students.csv"


def save_students(students):
    fieldnames = ["name", "email", "grade"]

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(students)


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    students = []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["grade"] = int(row["grade"])
            students.append(row)

    return students
