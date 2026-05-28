import pandas as pd
from flask import Flask, render_template, request, redirect, session, send_file
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from reportlab.pdfgen import canvas
import requests
import os
from datetime import datetime

# LOAD ENV
load_dotenv()

# FLASK APP
app = Flask(__name__)

app.secret_key = "health_prediction_secret_key"

# MONGODB
client = MongoClient("mongodb://localhost:27017/")

db = client["healthDB"]

users_collection = db["users"]

reports_collection = db["reports"]


# LOGIN PAGE
@app.route("/")
def login_page():

    return render_template("login.html")


# REGISTER PAGE
@app.route("/register")
def register_page():

    return render_template("register.html")



# REGISTER USER
@app.route("/register_user", methods=["POST"])
def register_user():

    name = request.form["name"]

    email = request.form["email"]

    gender = request.form["gender"]

    dob = request.form["dob"]

    password = request.form["password"]

    existing_user = users_collection.find_one({
        "email": email
    })

    if existing_user:

        return "User already exists"

    hashed_password = generate_password_hash(password)

    user = {

        "name": name,
        "email": email,
        "gender": gender,
        "dob": dob,
        "password": hashed_password

    }

    users_collection.insert_one(user)

    return """
    <script>

    alert('User Registered Successfully');

    window.location.href = '/';

    </script>
    """



# LOGIN USER
@app.route("/login_user", methods=["POST"])
def login_user():

    email = request.form["email"]

    password = request.form["password"]

    user = users_collection.find_one({
        "email": email
    })

    if user and check_password_hash(
        user["password"],
        password
    ):

        session["email"] = user["email"]

        return redirect("/dashboard")

    else:

        return "Invalid Email or Password"


# USER DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "email" not in session:

        return redirect("/")

    user = users_collection.find_one({
        "email": session["email"]
    })

    reports = reports_collection.find({
        "email": session["email"]
    })

    return render_template(
        "dashboard.html",
        user=user,
        reports=reports
    )


# PREDICT HEALTH
@app.route("/predict", methods=["POST"])
def predict():

    if "email" not in session:

        return redirect("/")

    user = users_collection.find_one({
        "email": session["email"]
    })

    glucose = request.form["glucose"]

    haemoglobin = request.form["haemoglobin"]

    cholesterol = request.form["cholesterol"]

    # AI PROMPT
    prompt = f"""
    Patient Blood Report:

    Glucose: {glucose}
    Haemoglobin: {haemoglobin}
    Cholesterol: {cholesterol}

    Predict possible health risks briefly.
    """

    headers = {
        "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data
    )

    result = response.json()

    remarks = result["choices"][0]["message"]["content"]

    # RISK LEVEL
    glucose_value = float(glucose)

    if glucose_value > 180:

        risk = "High Risk"

    elif glucose_value > 140:

        risk = "Moderate Risk"

    else:

        risk = "Normal"

    # SAVE REPORT
    report = {

        "name": user["name"],
        "email": user["email"],
        "gender": user["gender"],
        "dob": user["dob"],
        "glucose": glucose,
        "haemoglobin": haemoglobin,
        "cholesterol": cholesterol,
        "risk": risk,
        "remarks": remarks,
        "date": datetime.now().strftime("%d-%m-%Y")

    }

    reports_collection.insert_one(report)

    return redirect("/dashboard")



# DOWNLOAD PDF
@app.route("/download_report/<email>")
def download_report(email):

    report = reports_collection.find_one({
        "email": email
    })

    file_name = "health_report.pdf"

    c = canvas.Canvas(file_name)

    # TITLE
    c.setFont("Helvetica-Bold", 20)

    c.drawString(
        140,
        800,
        "AI Health Prediction Report"
    )

    # PATIENT DETAILS
    c.setFont("Helvetica", 12)

    y = 740

    line_gap = 30

    c.drawString(50, y, f"Patient Name: {report['name']}")
    y -= line_gap

    c.drawString(50, y, f"Email: {report['email']}")
    y -= line_gap

    c.drawString(50, y, f"Gender: {report['gender']}")
    y -= line_gap

    c.drawString(50, y, f"Date of Birth: {report['dob']}")
    y -= line_gap

    c.drawString(50, y, f"Glucose: {report['glucose']} mg/dL")
    y -= line_gap

    c.drawString(50, y, f"Haemoglobin: {report['haemoglobin']} g/dL")
    y -= line_gap

    c.drawString(50, y, f"Cholesterol: {report['cholesterol']} mg/dL")
    y -= line_gap

    c.drawString(50, y, f"Risk Level: {report['risk']}")
    y -= 50

    # AI REMARKS TITLE
    c.setFont("Helvetica-Bold", 14)

    c.drawString(50, y, "AI Remarks:")
    y -= 25

    # AI REMARKS CONTENT
    c.setFont("Helvetica", 12)

    remarks = report["remarks"]

    words = remarks.split()

    lines = []

    current_line = ""

    for word in words:

        if len(current_line + word) < 80:

            current_line += word + " "

        else:

            lines.append(current_line)

            current_line = word + " "

    lines.append(current_line)

    for line in lines:

        c.drawString(50, y, line)

        y -= 20

    # FOOTER
    y -= 20

    c.drawString(
        50,
        y,
        f"Generated On: {report['date']}"
    )

    c.save()

    return send_file(
        file_name,
        as_attachment=True
    )




# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ADMIN LOGIN PAGE
@app.route("/admin")
def admin_login():

    return render_template(
        "admin_login.html"
    )


# ADMIN LOGIN
@app.route("/admin_login", methods=["POST"])
def admin_login_post():

    username = request.form["username"]

    password = request.form["password"]

    if username == "admin" and password == "12345":

        session["admin"] = "admin"

        return redirect("/admin_dashboard")

    else:

        return "Invalid Admin Credentials"


# ADMIN DASHBOARD
@app.route("/admin_dashboard")
def admin_dashboard():

    if "admin" not in session:

        return redirect("/admin")

    reports = reports_collection.find()

    total_users = users_collection.count_documents({})

    high_risk = reports_collection.count_documents({
        "risk": "High Risk"
    })

    moderate_risk = reports_collection.count_documents({
        "risk": "Moderate Risk"
    })

    normal_risk = reports_collection.count_documents({
        "risk": "Normal"
    })

    return render_template(

        "admin_dashboard.html",

        reports=reports,

        total_users=total_users,

        high_risk=high_risk,

        moderate_risk=moderate_risk,

        normal_risk=normal_risk
    )


# DELETE USER
@app.route("/delete_user/<email>")
def delete_user(email):

    users_collection.delete_one({
        "email": email
    })

    reports_collection.delete_many({
        "email": email
    })

    return redirect("/admin_dashboard")


# ADMIN LOGOUT
@app.route("/admin_logout")
def admin_logout():

    session.pop("admin", None)

    return redirect("/admin")


if __name__ == "__main__":

    app.run(debug=True)

