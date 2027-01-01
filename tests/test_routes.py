"""ルート(画面)レベルの結合テスト。ログイン〜各機能の一連の流れを確認する。"""

import pytest

from attendance_app import create_app


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })
    return app.test_client()


def login(client, username="instructor", password="password"):
    return client.post("/login", data={"username": username, "password": password}, follow_redirects=True)


def test_未ログインでホームにアクセスするとログイン画面にリダイレクトされる(client):
    response = client.get("/", follow_redirects=True)
    assert "ログイン".encode() in response.data


def test_正しい情報でログインするとホーム画面が表示される(client):
    response = login(client)
    assert response.status_code == 200
    assert "出席管理システム".encode() in response.data


def test_誤ったパスワードではログインできない(client):
    response = login(client, password="wrong")
    assert "正しくありません".encode() in response.data


def test_受講生登録から出席記録までの一連の流れ(client):
    login(client)

    # 受講生登録
    response = client.post(
        "/students/new",
        data={"student_id": "1001", "name": "田中太郎"},
        follow_redirects=True,
    )
    assert "田中太郎".encode() in response.data

    # 出席記録
    response = client.post(
        "/attendance/new",
        data={"student_id": "1001", "date": "2026-08-05", "status": "出席", "reason": ""},
        follow_redirects=True,
    )
    assert "2026-08-05".encode() in response.data

    # 検索
    response = client.get("/attendance/search?student_id=1001")
    assert "2026-08-05".encode() in response.data

    # CSVエクスポート
    response = client.get("/attendance/export")
    assert response.mimetype == "text/csv"
    assert "1001".encode() in response.data


def test_ログアウトすると再度ログインが必要になる(client):
    login(client)
    client.get("/logout")
    response = client.get("/", follow_redirects=True)
    assert "ログイン".encode() in response.data
