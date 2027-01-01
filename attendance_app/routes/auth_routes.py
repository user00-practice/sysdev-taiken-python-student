from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from ..auth import login as auth_login

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if auth_login(username, password):
            session.clear()
            session["username"] = username
            return redirect(url_for("main.index"))
        flash("ユーザー名またはパスワードが正しくありません")
    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
