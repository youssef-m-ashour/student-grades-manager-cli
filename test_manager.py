import pytest

import storage
from manager import add_student, sort_by_grade, search_students, get_passed, average_grade
from validators import clean_name, validate_name, validate_email, validate_grade
from storage import load_students, save_students


@pytest.fixture
def students():

    return [
        {"name": "Ali Hassan", "email": "ali@example.com", "grade": 90},
        {"name": "Sara Ahmed", "email": "sara@example.com", "grade": 45},
        {"name": "Omar Ali", "email": "omar@example.com", "grade": 70},
    ]



def test_add_student():
    data = []
    student = add_student(data, "  Ali ", " ALI@Example.com ", "80")
    assert student == {"name": "Ali", "email": "ali@example.com", "grade": 80}
    assert len(data) == 1


def test_add_duplicate_email():
    data = []
    add_student(data, "Ali", "ali@example.com", "80")
    with pytest.raises(ValueError):
        add_student(data, "Ali2", "ali@example.com", "60")


def test_add_invalid_grade():
    with pytest.raises(ValueError):
        add_student([], "Ali", "ali@example.com", "abc")


def test_add_grade_out_of_range():
    with pytest.raises(ValueError):
        add_student([], "Ali", "ali@example.com", "150")


def test_add_invalid_email():
    with pytest.raises(ValueError):
        add_student([], "Ali", "not-an-email", "80")


def test_add_empty_name():
    with pytest.raises(ValueError):
        add_student([], "   ", "ali@example.com", "80")


def test_sort_by_grade(students):
    grades = []
    for s in sort_by_grade(students):
        grades.append(s["grade"])
    assert grades == [90, 70, 45]


def test_search_by_name(students):
    assert len(search_students(students, name="ali")) == 2


def test_search_by_email(students):
    assert search_students(students, email="sara")[0]["name"] == "Sara Ahmed"


def test_search_no_match(students):
    assert search_students(students, name="zzz") == []


def test_get_passed(students):
    assert len(get_passed(students)) == 2
    assert len(get_passed(students, 80)) == 1


def test_average():
    assert average_grade(90, 70, 50) == 70


def test_average_empty():
    with pytest.raises(ValueError):
        average_grade()



def test_clean_name():
    assert clean_name("  Ahmed    Ali ") == "Ahmed Ali"


def test_validate_name():
    assert validate_name("Ahmed") is True
    assert validate_name("   ") is False


def test_validate_email():
    assert validate_email("ahmed@example.com") is True
    assert validate_email("ahmedgmail.com") is False


def test_validate_grade():
    assert validate_grade("85") is True
    assert validate_grade("150") is False
    assert validate_grade("abc") is False



def test_load_missing_file(tmp_path, monkeypatch):

    monkeypatch.setattr(storage, "FILE_NAME", str(tmp_path / "test.csv"))
    assert load_students() == []


def test_save_and_load(tmp_path, monkeypatch, students):
    monkeypatch.setattr(storage, "FILE_NAME", str(tmp_path / "test.csv"))
    save_students(students)
    assert load_students() == students
