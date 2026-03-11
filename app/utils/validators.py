import re


def is_password_strong(password):
    if len(password) < 8:
        return False

    rules = [
        any(c.isupper() for c in password),
        any(c.islower() for c in password),
        any(c.isdigit() for c in password),
        any(c in "!@#$%^&*()_+=:;\"'><.,?/[]}{" for c in password),
    ]
    return sum(rules) == 4


def is_valid_phone_number(phone_number):
    pattern = re.compile(r"^(010\d{8}|01[1,6-9]\d{7,8})$")
    return pattern.match(phone_number)