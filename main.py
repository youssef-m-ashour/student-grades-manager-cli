from tabulate import tabulate

from manager import add_student, sort_by_grade, search_students, get_passed, average_grade
from storage import load_students, save_students


def show(students):
    
    if len(students) == 0:
        print("No students found.")
        return

    rows = []
    for s in students:
        rows.append([s["name"], s["email"], s["grade"]])

    print(tabulate(rows, headers=["Name", "Email", "Grade"], tablefmt="grid"))


def main():
    students = load_students()  

    while True:
        print("\n1. Add student")
        print("2. Show all")
        print("3. Search")
        print("4. Sort by grade")
        print("5. Passed students")
        print("6. Class average")
        print("0. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "1":
                name = input("Name: ")
                email = input("Email: ")
                grade = input("Grade: ")
                add_student(students, name, email, grade)
                save_students(students)
                print("Student added.")

            elif choice == "2":
                show(students)

            elif choice == "3":
                name = input("Name (Enter to skip): ")
                email = input("Email (Enter to skip): ")
                show(search_students(students, name, email))

            elif choice == "4":
                show(sort_by_grade(students))

            elif choice == "5":
                show(get_passed(students))

            elif choice == "6":
                grades = []
                for s in students:
                    grades.append(s["grade"])
                print("Average:", average_grade(*grades))

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except ValueError as e:  
            print("Error:", e)


if __name__ == "__main__":
    main()
