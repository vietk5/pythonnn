from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

app = Flask(__name__)
# Đổi giá trị này nếu muốn; giữ bí mật nếu dùng mạng không công khai
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret-key-CHANGE_ME")

# Tài khoản test (hard-coded cho lab)
VALID_USERNAME = "admin"
VALID_PASSWORD = "P@ssw0rd"

@app.route("/", methods=["GET"])
def root():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username","").strip()
        password = request.form.get("password","")
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            session["username"] = username
            return redirect(url_for("dashboard"))
        else:
            flash("Tên đăng nhập hoặc mật khẩu không đúng.", "error")
            return render_template("login.html")
    else:
        return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", user=session["username"])

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))

if __name__ == "__main__":
    # Chạy HTTP trên port 8080 để tránh cần quyền admin (port <1024).
    app.run(host="0.0.0.0", port=8080, debug=True)
