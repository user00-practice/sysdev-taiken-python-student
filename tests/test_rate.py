"""出席率の単体テスト。設計で作った表を、1行ずつテストにする。"""

from datetime import date, timedelta

import pytest

from attendance_app import create_app
from attendance_app.services import (
    add_student,
    calculate_attendance_rate,
    list_all_students,
    record_attendance,
)

MARKS = {"出": "出席", "遅": "遅刻", "欠": "欠席"}


@pytest.fixture
def rate_of():
    """「出出欠」のように1文字を1日分として渡すと、その受講生の出席率を返す部品。"""
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"})

    def calculate(marks):
        student_id = f"test{len(list_all_students()) + 1}"
        add_student(student_id, "テスト用の受講生")
        for i, mark in enumerate(marks):
            record_attendance(student_id, date(2026, 9, 1) + timedelta(days=i), MARKS[mark])
        return calculate_attendance_rate(student_id)

    with app.app_context():
        yield calculate


# ▼ ここから下に、テストを足す
