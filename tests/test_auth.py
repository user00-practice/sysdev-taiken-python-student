"""auth.py の単体テスト。"""

import pytest
from werkzeug.security import generate_password_hash

from attendance_app import create_app
from attendance_app.auth import login
from attendance_app.models import User, db


@pytest.fixture
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    yield app


def test_初期アカウントでログインできる(app):
    with app.app_context():
        assert login("instructor", "password") is True


def test_誤ったパスワードではログインできない(app):
    with app.app_context():
        assert login("instructor", "wrong-password") is False


def test_存在しないユーザー名ではログインできない(app):
    with app.app_context():
        assert login("nobody", "password") is False


def test_登録した別ユーザーでもログインできる(app):
    with app.app_context():
        db.session.add(User(username="taro", password_hash=generate_password_hash("mypassword")))
        db.session.commit()
        assert login("taro", "mypassword") is True
