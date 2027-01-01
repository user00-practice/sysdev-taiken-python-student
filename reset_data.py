"""出欠記録を、最初の見本（受講生4人）に戻す。

画面で追加した受講生と記録は、すべて消える。
"""

from attendance_app import create_app
from attendance_app.sample_data import reset_sample_data

app = create_app()

if __name__ == "__main__":
    with app.app_context():
        reset_sample_data()
    print("見本の記録に戻しました。")
