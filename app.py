# Python
from flask import Flask, render_template, request, redirect, url_for, flash, session
import os

# Load environment variables
from dotenv import load_dotenv
load_dotenv()  # reads from .env file

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "supersecretkey")  # required for flash and session

# Read username and password from config.txt
config = {}
with open("config.txt", "r") as f:
    for line in f:
        key, value = line.strip().split("=")
        config[key] = value

# Flask routes
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == config.get("username") and password == config.get("password"):
            session['user'] = username
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password.", "error")
            return redirect(url_for("login"))
    return render_template("login.html")

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return f"Welcome, {session['user']}!"
    else:
        flash("Please login first.", "error")
        return redirect(url_for("login"))

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("Logged out successfully.", "info")
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)