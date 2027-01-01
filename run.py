from attendance_app import create_app

app = create_app()

if __name__ == "__main__":
    # コードを直した後は、いったん止めてから、もう一度実行する
    app.run(port=5000)
