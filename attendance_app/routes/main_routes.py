from flask import Blueprint, render_template, session

from ..auth import login_required

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
@login_required
def index():
    return render_template("home.html", username=session.get("username"))
