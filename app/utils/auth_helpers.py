from flask import session


def is_admin():
    return "username" in session and session["username"] in ["seohyun", "seohyun"]