"""出席管理システム(Python / Flask版) のアプリケーションファクトリ。"""

from flask import Flask
from werkzeug.security import generate_password_hash

from .models import User, db

DEFAULT_USERNAME = "instructor"
DEFAULT_PASSWORD = "password"


def create_app(config=None):
    """Flaskアプリケーションを作成する。

    テスト時は create_app({"SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:", "TESTING": True})
    のように上書き設定を渡す。
    """
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="dev",  # 本番運用する場合は環境変数などに置き換えること
        SQLALCHEMY_DATABASE_URI="sqlite:///attendance.db",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )
    if config:
        app.config.from_mapping(config)

    db.init_app(app)

    from .routes.attendance_routes import attendance_bp
    from .routes.auth_routes import auth_bp
    from .routes.main_routes import main_bp
    from .routes.student_routes import student_bp
    from .sample_data import add_sample_data

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(student_bp)
    app.register_blueprint(attendance_bp)

    with app.app_context():
        db.create_all()
        _seed_default_user()
        # テストのときは見本を入れない（件数を数えるテストが失敗するため）
        if not app.testing:
            add_sample_data()

    return app


def _seed_default_user():
    """初回起動時、講師アカウントが1つも無ければ既定のアカウントを作成する。"""
    if User.query.filter_by(username=DEFAULT_USERNAME).first() is None:
        db.session.add(
            User(
                username=DEFAULT_USERNAME,
                password_hash=generate_password_hash(DEFAULT_PASSWORD),
            )
        )
        db.session.commit()
