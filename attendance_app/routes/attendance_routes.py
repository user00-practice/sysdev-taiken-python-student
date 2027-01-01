import csv
import io
from datetime import datetime

from flask import Blueprint, Response, flash, redirect, render_template, request, url_for

from ..auth import login_required
from ..services import (
    calculate_attendance_rate,
    list_all_attendance,
    list_all_students,
    record_attendance,
    search_by_date,
    search_by_student_id,
)

attendance_bp = Blueprint("attendance", __name__)


def _parse_date(date_str: str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


@attendance_bp.route("/attendance")
@login_required
def index():
    records = list_all_attendance()
    return render_template("attendance_list.html", records=records)


@attendance_bp.route("/attendance/new", methods=["GET", "POST"])
@login_required
def new():
    if request.method == "POST":
        try:
            date = _parse_date(request.form.get("date", ""))
            if date is None:
                raise ValueError("日付の形式が正しくありません")
            record_attendance(
                request.form.get("student_id", "").strip(),
                date,
                request.form.get("status", ""),
                request.form.get("reason") or None,
            )
            flash("出欠を記録しました")
            return redirect(url_for("attendance.index"))
        except ValueError as e:
            flash(str(e))
    return render_template("attendance_new.html")


@attendance_bp.route("/attendance/search")
@login_required
def search():
    student_id = request.args.get("student_id", "").strip()
    date_str = request.args.get("date", "").strip()
    results = None
    if student_id:
        results = search_by_student_id(student_id)
    elif date_str:
        date = _parse_date(date_str)
        if date is None:
            flash("日付の形式が正しくありません")
        else:
            results = search_by_date(date)
    return render_template("attendance_search.html", results=results)


@attendance_bp.route("/attendance/rate")
@login_required
def rate():
    rates = []
    # ▼ 受講生を1人ずつ取り出して、（受講生, 出席率）の組を rates に足す
    return render_template("attendance_rate.html", rates=rates)


@attendance_bp.route("/attendance/export")
@login_required
def export_csv():
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["日付", "学籍番号", "ステータス", "欠席理由"])
    for r in list_all_attendance():
        writer.writerow([r.date, r.student_id, r.status, r.reason or ""])
    return Response(
        buffer.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=attendance.csv"},
    )
