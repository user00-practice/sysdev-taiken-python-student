from flask import Blueprint, flash, redirect, render_template, request, url_for

from ..auth import login_required
from ..services import add_student, list_all_students

student_bp = Blueprint("student", __name__)


@student_bp.route("/students")
@login_required
def index():
    students = list_all_students()
    return render_template("students_list.html", students=students)


@student_bp.route("/students/new", methods=["GET", "POST"])
@login_required
def new():
    if request.method == "POST":
        try:
            add_student(
                request.form.get("student_id", "").strip(),
                request.form.get("name", "").strip(),
            )
            flash("受講生を登録しました")
            return redirect(url_for("student.index"))
        except ValueError as e:
            flash(str(e))
    return render_template("student_new.html")
