"""ログイン認証(パスワード照合)を担うモジュール。

パスワードは平文で保存・比較しない(werkzeug.security を使用)。
"""

from functools import wraps

from flask import redirect, session, url_for
from werkzeug.security import check_password_hash

from .models import User


def login(username: str, raw_password: str) -> bool:
    """ユーザー名とパスワードを照合し、ログイン可否を返す。"""
    user = User.query.filter_by(username=username).first()
    if user is None:
        return False
    return check_password_hash(user.password_hash, raw_password)


def login_required(view):
    """ログイン済みでなければ /login にリダイレクトするデコレータ。"""

    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "username" not in session:
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped_view
