"""DBモデル定義。"""

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# 出欠のステータス。文字列として保存する(出席・欠席・遅刻)。
ATTENDANCE_STATUSES = ("出席", "欠席", "遅刻")


class User(db.Model):
    """講師アカウント情報。"""

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    # パスワードは必ずハッシュ化した値を保持すること(平文保存禁止)
    password_hash = db.Column(db.String(255), nullable=False)


class Student(db.Model):
    """受講生1名分の情報。"""

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(80), nullable=False)


class AttendanceRecord(db.Model):
    """1件の出欠記録。"""

    __tablename__ = "attendance_records"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False)
    date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(10), nullable=False)
    # 欠席理由。欠席以外はNULL
    reason = db.Column(db.String(255), nullable=True)
