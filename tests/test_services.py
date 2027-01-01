"""services.py の単体テスト。"""

from datetime import date

import pytest

from attendance_app import create_app
from attendance_app.services import (
    add_student,
    exists_student,
    list_all_attendance,
    list_all_students,
    record_attendance,
    search_by_date,
    search_by_student_id,
)


@pytest.fixture
def app():
    """テスト用のFlaskアプリ(インメモリDB)を作成する。"""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    yield app


def test_アプリケーションが起動する(app):
    assert app is not None


# --- 受講生登録 ---

def test_受講生を登録できる(app):
    with app.app_context():
        student = add_student("1001", "田中太郎")
        assert student.student_id == "1001"
        assert exists_student("1001") is True


def test_登録済みの学籍番号は重複登録できない(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        with pytest.raises(ValueError):
            add_student("1001", "鈴木花子")


def test_学籍番号が空の場合はエラーになる(app):
    with app.app_context():
        with pytest.raises(ValueError):
            add_student("", "田中太郎")


# --- 出席記録 ---

def test_出席を記録できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        record = record_attendance("1001", date(2026, 8, 5), "出席", None)
        assert record.status == "出席"


def test_未登録の学籍番号では記録できない(app):
    with app.app_context():
        with pytest.raises(ValueError):
            record_attendance("9999", date(2026, 8, 5), "出席", None)


# --- 一覧表示 ---

def test_出欠一覧を取得できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        record_attendance("1001", date(2026, 8, 5), "出席", None)
        assert len(list_all_attendance()) == 1


def test_受講生一覧を取得できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        add_student("1002", "鈴木花子")
        assert len(list_all_students()) == 2


# --- 検索 ---

def test_学籍番号で出欠記録を検索できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        add_student("1002", "鈴木花子")
        record_attendance("1001", date(2026, 8, 5), "出席", None)
        record_attendance("1002", date(2026, 8, 5), "出席", None)
        results = search_by_student_id("1001")
        assert len(results) == 1
        assert results[0].student_id == "1001"


def test_日付で出欠記録を検索できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        record_attendance("1001", date(2026, 8, 5), "出席", None)
        record_attendance("1001", date(2026, 8, 6), "出席", None)
        results = search_by_date(date(2026, 8, 5))
        assert len(results) == 1


# --- 入力バリデーション ---

def test_不正な出欠区分はエラーになる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        with pytest.raises(ValueError):
            record_attendance("1001", date(2026, 8, 5), "遅延", None)


# --- 欠席理由記録 ---

def test_欠席理由を記録できる(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        record = record_attendance("1001", date(2026, 8, 9), "欠席", "体調不良のため")
        assert record.reason == "体調不良のため"


def test_欠席以外では理由が保存されない(app):
    with app.app_context():
        add_student("1001", "田中太郎")
        record = record_attendance("1001", date(2026, 8, 9), "出席", "体調不良のため")
        assert record.reason is None
