import matplotlib.pyplot as plt 
import os
import pandas as pd

from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

from flask import Flask, render_template, request, redirect, url_for, flash

from config import Config
from models import db, User, Record

app = Flask(__name__)
app.config.from_object(Config)

print(app.config["SQLALCHEMY_DATABASE_URI"])

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

db.init_app(app)

with app.app_context():
    db.drop_all()
    db.create_all()
# ==========================
# Home Page
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


# ==========================
# Login Page
# ==========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):

            flash("Login Successful!", "success")

            return redirect(url_for("dashboard"))

        flash("Invalid Username or Password!", "danger")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    records = Record.query.all()

    return render_template("dashboard.html", records=records)

# ==========================
# Register Page
# ==========================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        print("\n========== FORM SUBMITTED ==========")
        print(request.form)

        fullname = request.form.get("fullname")
        email = request.form.get("email")
        mobile = request.form.get("mobile")
        username = request.form.get("username")
        password = generate_password_hash(request.form.get("password"))

        print("Full Name :", fullname)
        print("Email     :", email)
        print("Mobile    :", mobile)
        print("Username  :", username)
        print("Password  :", password)

        # Check duplicate email
        if User.query.filter_by(email=email).first():
            flash("Email already exists!", "danger")
            return redirect(url_for("register"))

        # Check duplicate username
        if User.query.filter_by(username=username).first():
            flash("Username already exists!", "danger")
            return redirect(url_for("register"))

        # Check duplicate mobile
        if User.query.filter_by(mobile=mobile).first():
            flash("Mobile number already exists!", "danger")
            return redirect(url_for("register"))

        # Create new user
        new_user = User(
            fullname=fullname,
            email=email,
            mobile=mobile,
            username=username,
            password=password
        )

        db.session.add(new_user)
        db.session.commit()

        print("✅ Data Saved Successfully!")

        flash("Registration Successful!", "success")

        return redirect(url_for("login"))

    return render_template("register.html")
@app.route("/add-record", methods=["GET", "POST"])
def add_record():

    if request.method == "POST":

        name = request.form.get("name")
        email = request.form.get("email")
        mobile = request.form.get("mobile")
        city = request.form.get("city")

        # Default status
        status = "Unique"

        # Check existing records
        existing_email = Record.query.filter_by(email=email).first()
        existing_mobile = Record.query.filter_by(mobile=mobile).first()

        # -----------------------------
        # REDUNDANT
        # Both email and mobile exist
        # -----------------------------
        if existing_email and existing_mobile:

            flash("Redundant Record Detected!", "danger")
            return redirect(url_for("add_record"))

        # -----------------------------
        # FALSE POSITIVE
        # Only one field matches
        # -----------------------------
        elif existing_email or existing_mobile:

            status = "False Positive"

        # -----------------------------
        # Create Record
        # -----------------------------
        record = Record(
            name=name,
            email=email,
            mobile=mobile,
            city=city,
            status=status
        )

        db.session.add(record)
        db.session.commit()

        flash(f"Record Added Successfully! Status: {status}", "success")
        return redirect(url_for("dashboard"))

    return render_template("add_record.html")

# =====================================
# Edit Record
# =====================================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_record(id):

    record = Record.query.get_or_404(id)

    if request.method == "POST":

        record.name = request.form.get("name")
        record.email = request.form.get("email")
        record.mobile = request.form.get("mobile")
        record.city = request.form.get("city")

        db.session.commit()

        flash("Record Updated Successfully!", "success")

        return redirect(url_for("dashboard"))

    return render_template("edit_record.html", record=record)


# =====================================
# Delete Record
# =====================================
@app.route("/delete/<int:id>")
def delete_record(id):

    record = Record.query.get_or_404(id)

    db.session.delete(record)
    db.session.commit()

    flash("Record Deleted Successfully!", "success")

    return redirect(url_for("dashboard"))


# =====================================
# Reset Database
# =====================================
@app.route("/reset-db")
def reset_db():

    db.drop_all()
    db.create_all()

    return "Database Reset Successfully!"
@app.route("/upload", methods=["GET", "POST"])
def upload():

    if request.method == "POST":

        file = request.files["file"]

        if file.filename == "":
            flash("Please Select a File", "danger")
            return redirect(url_for("upload"))

        filename = secure_filename(file.filename)

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            filename
        )

        # Save uploaded file
        file.save(filepath)

        # Detect extension
        extension = os.path.splitext(filename)[1].lower()

        if extension == ".csv":
            df = pd.read_csv(filepath)

        elif extension == ".xlsx":
            df = pd.read_excel(filepath)

        else:
            flash("Unsupported File Format!", "danger")
            return redirect(url_for("upload"))

        # Duplicate Analysis
        total_records = len(df)
        duplicate_records = df.duplicated().sum()

        clean_df = df.drop_duplicates()

        unique_records = len(clean_df)
        # Save cleaned file
        cleaned_name = "cleaned_" + filename
        cleaned_path = os.path.join(
            app.config["UPLOAD_FOLDER"],
            cleaned_name
        )

        # Create Charts Folder
        chart_folder = os.path.join("static", "charts")
        os.makedirs(chart_folder, exist_ok=True)

        chart_path = os.path.join(chart_folder, "chart.png")

        # Save cleaned file
        if extension == ".csv":
            clean_df.to_csv(cleaned_path, index=False)
        else:
            clean_df.to_excel(cleaned_path, index=False)

        # Create Pie Chart
        labels = ["Unique", "Duplicate"]
        sizes = [unique_records, duplicate_records]

        plt.figure(figsize=(5,5))
        plt.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            colors=["#00FFA3", "#FF4D6D"]
        )

        plt.title("Duplicate Analysis")
        plt.savefig(chart_path)
        plt.close()

        # Percentage
        percentage = round(
            (duplicate_records / total_records) * 100, 2
        ) if total_records > 0 else 0

        # Preview
        preview = clean_df.head(10).to_html(
            classes="table table-striped table-bordered",
            index=False
        )

        return render_template(
            "upload.html",
            filename=filename,
            total=total_records,
            duplicates=duplicate_records,
            unique=unique_records,
            percentage=percentage,
            preview=preview,
            cleaned_file=cleaned_name,
            chart="charts/chart.png"
        )

    # GET request
    return render_template("upload.html")
# ==========================
# Download Cleaned File
# ==========================
from flask import send_from_directory
@app.route("/uploads/<filename>")
def download_file(filename):
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename,
        as_attachment=True
    )
# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=True)
