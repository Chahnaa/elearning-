import os
import secrets

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
# Set SECRET_KEY to keep people signed in when the server restarts
app.secret_key = os.getenv("SECRET_KEY") or secrets.token_hex(32)

# Demo accounts only. Use a database with hashed passwords before real use.
users = {
    "student1": {"password": "password1", "role": "student"},
    "teacher1": {"password": "password2", "role": "teacher"},
}


@app.route("/")
def home():
    user = users.get(session.get("username"))
    if not user:
        return redirect(url_for("login"))
    return render_template("home.html", username=session["username"], role=user["role"])


@app.route("/login", methods=["GET", "POST"])
def login():
    role = request.form.get("login_type", "student")
    if request.method == "POST":
        username = request.form.get("username", "")
        user = users.get(username)
        if user and user["password"] == request.form.get("password") and user["role"] == role:
            session["username"] = username
            return redirect(url_for("home"))
        return render_template("login.html", role=role, message=f"Wrong username or password for a {'teacher' if role == 'teacher' else 'student'} account."), 401
    return render_template("login.html", role=role, message="")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")
