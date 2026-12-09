
import re


def clean_name(name):
    name = name.strip()
    name = re.sub(r"\s+", " ", name)
    return name


def validate_name(name):
    if not isinstance(name, str):
        return False

    return bool(clean_name(name))


def validate_email(email):
    if not isinstance(email, str):
        return False

    pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(pattern, email))


def validate_grade(grade):
    if isinstance(grade, bool):
        return False

    if not isinstance(grade, (str, int)):
        return False

    return (
        bool(re.fullmatch(r"\d+", str(grade)))
        and 0 <= int(grade) <= 100
    )
