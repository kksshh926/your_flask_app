from flask import Blueprint, render_template, session

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    if "loggedin" in session:
        return render_template("main_logged_in.html")
    return render_template("default.html")

@bp.route("/healthz")
def healthz():
    return {"status": "ok"}, 200

@bp.route("/readyz")
def readyz():
    return {"status": "ready"}, 200