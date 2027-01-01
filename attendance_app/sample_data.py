"""画面を確かめやすいように、見本の受講生と、10日分の出欠記録を入れる。"""

from datetime import date, timedelta

from .models import AttendanceRecord, Student, db
from .services import add_student, list_all_students, record_attendance

# 出=出席、遅=遅刻、欠=欠席（1文字が1日分）
SAMPLES = [
    ("1001", "田中太郎", "出遅出出遅出出遅出出"),
    ("1002", "鈴木花子", "出出出欠出出出出欠出"),
    ("1003", "佐藤次郎", "出出出出出遅出出出出"),
    ("1004", "高橋美咲", ""),
]
FIRST_DAY = date(2026, 9, 1)


def add_sample_data():
    """受講生が1人もいないときだけ、見本を入れる。"""
    if list_all_students():
        return
    for student_id, name, marks in SAMPLES:
        add_student(student_id, name)
        for i, mark in enumerate(marks):
            day = FIRST_DAY + timedelta(days=i)
            if mark == "遅":
                record_attendance(student_id, day, "遅刻")
            elif mark == "欠":
                record_attendance(student_id, day, "欠席", "体調不良のため")
            else:
                record_attendance(student_id, day, "出席")


def reset_sample_data():
    """受講生と出欠記録をすべて消して、見本を入れ直す。"""
    AttendanceRecord.query.delete()
    Student.query.delete()
    db.session.commit()
    add_sample_data()
