import os
import csv
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "kahuta-knights-secret-key"  # change this in production

# ---------- Configuration ----------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
DATA_FILE = os.path.join(BASE_DIR, "registrations.csv")
ALLOWED_EXTENSIONS = {"pdf", "doc", "docx", "xls", "csv", "jpg", "jpeg", "png", "gif"}
MAX_CONTENT_LENGTH = 10 * 1024 * 1024  # 10 MB max upload

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def save_registration(row):
    """Append a registration row to the CSV file, creating headers if needed."""
    file_exists = os.path.isfile(DATA_FILE)
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(
                ["Timestamp", "Full Name", "Phone", "Team Name", "Email",
                 "Age", "Weight", "Screenshot File"]
            )
        writer.writerow(row)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    full_name = request.form.get("full_name", "").strip()
    phone = request.form.get("phone", "").strip()
    team_name = request.form.get("team_name", "").strip()
    email = request.form.get("email", "").strip()
    age = request.form.get("age", "").strip()
    weight = request.form.get("weight", "").strip()
    screenshot = request.files.get("screenshot")

    # ---------- Basic server-side validation ----------
    errors = []
    if not phone:
        errors.append("Phone number is required.")
    if not email:
        errors.append("Email is required.")
    if not screenshot or screenshot.filename == "":
        errors.append("Registration fee screenshot is required.")
    elif not allowed_file(screenshot.filename):
        errors.append("Screenshot file type not allowed.")

    if errors:
        for e in errors:
            flash(e, "error")
        return redirect(url_for("index"))

    # ---------- Save the uploaded file ----------
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = secure_filename(screenshot.filename)
    stored_filename = f"{timestamp}_{safe_name}"
    screenshot.save(os.path.join(app.config["UPLOAD_FOLDER"], stored_filename))

    # ---------- Save registration record ----------
    save_registration([
        datetime.now().isoformat(timespec="seconds"),
        full_name, phone, team_name, email, age, weight, stored_filename
    ])

    flash("Registration submitted successfully!", "success")
    return redirect(url_for("index"))
import pandas as pd # PythonAnywhere has pandas pre-installed, or you can use the built-in csv module

@app.route("/admin/registrations")
def admin_view():
    data = []
    if os.path.isfile(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                data.append(row)
    
    # Render a simple HTML page passing the rows
    return render_template("admin.html", registrations=data)

if __name__ == "__main__":
    app.run(debug=True)
