from flask import Flask, render_template, request, redirect, url_for, session, flash
import os
import logging

app = Flask(__name__)
# Dev secret — đổi khi cần. Không dùng giá trị mặc định trên mạng công khai.
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret-key-CHANGE_ME")

# Force session cookie NOT secure so browser won't require https
app.config['SESSION_COOKIE_SECURE'] = False
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['PREFERRED_URL_SCHEME'] = 'http'

# simple test credentials (lab only)
VALID_USERNAME = "admin"
VALID_PASSWORD = "P@ssw0rd"

# setup simple logging to stdout
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

@app.route("/", methods=["GET"])
def root():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # capture posted form for lab debugging (will appear in server console)
        logging.info("Incoming POST to /login from %s", request.remote_addr)
        logging.info("Form keys: %s", list(request.form.keys()))
        # print full body (dangerous on production) - OK for isolated lab
        try:
            body = request.get_data(as_text=True)
            logging.info("Raw request body: %s", body)
        except Exception as e:
            logging.exception("Could not read raw body: %s", e)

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
    # chạy HTTP (port 8080) — không dùng HTTPS. debug=True giúp in log.
    app.run(host="0.0.0.0", port=8080, debug=True)
