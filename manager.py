
from decorators import outer
from validators import clean_name, validate_name, validate_email, validate_grade


@outer
def add_student(students, name, email, grade):
    cleaned_name = clean_name(name)
    cleaned_email = email.strip().lower()
    grade = str(grade).strip()

    if not validate_name(cleaned_name):
        raise ValueError("Invalid name")

    if not validate_email(cleaned_email):
        raise ValueError("Invalid email")

    if not validate_grade(grade):
        raise ValueError("Invalid grade")

    cleaned_grade = int(grade)

    for s in students:
        if s["email"] == cleaned_email:
            raise ValueError("This email already exists")

    student = {
        "name": cleaned_name,
        "email": cleaned_email,
        "grade": cleaned_grade
    }

    students.append(student)
    return student


def sort_by_grade(students):
    return sorted(students, key=lambda s: s["grade"], reverse=True)


def search_students(students, name=None, email=None):
    results = students

    if name:
        search_name = name.strip().lower()
        results = [s for s in results if search_name in s["name"].lower()]

    if email:
        search_email = email.strip().lower()
        results = [s for s in results if search_email in s["email"].lower()]

    return results


def get_passed(students, pass_mark=50):
    return [s for s in students if s["grade"] >= pass_mark]


def average_grade(*grades):
    if len(grades) == 0:
        raise ValueError("No grades given")

    return sum(grades) / len(grades)
