# AI Health Prediction System



## Project Overview



The AI Health Prediction System is a full-stack healthcare web application developed using Python, Flask, MongoDB, and AI API integration.
The system allows users to register, login securely, enter blood test values, and receive AI-generated health risk predictions.



The application also includes an Admin Dashboard for monitoring users, viewing analytics, managing reports, and exporting patient records.



# Features


## User Module

* User Registration
  
* User Login Authentication
  
* Secure Password Hashing
  
* Session Management
  
* Blood Test Data Entry
  
* AI-Based Health Prediction
  
* Risk Level Detection
  
* PDF Report Download
  
* Previous Reports History
  
* Logout Functionality



## Admin Module

* Admin Login
  
* Dashboard Analytics
  
* Total Registered Users
  
* High Risk Patient Count
  
* Moderate Risk Count
  
* Normal Patient Count
  
* Search Patients
  
* Delete Users
  
* Export Reports to Excel
  
* Risk Analytics Charts
  
* Session-Based Authentication



# Technologies Used


## Backend

* Python
* Flask Framework


## Frontend

* HTML5
* CSS3
* Bootstrap 5
* JavaScript


## Database

* MongoDB


## AI Integration

* OpenRouter API
* GPT-3.5 Turbo Model


## PDF Generation

* ReportLab

## Data Export

* Pandas
* OpenPyXL


## Visualization

* Chart.js




# Libraries Used

```bash
Flask
PyMongo
Werkzeug
requests
python-dotenv
reportlab
pandas
openpyxl



# Project Structure

```bash
health-prediction-app/
│
├── backend/
│   ├── app.py
│   ├── templates/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   ├── admin_login.html
│   │   ├── admin_dashboard.html
│   │   └── edit_patient.html
│   │
│   ├── static/
│   │   ├── style.css
│   │   └── script.js
│   │
│   └── .env
│
├── venv/
│
├── README.md
│
└── requirements.txt



# AI Prediction Logic

The system accepts the following medical values:

* Glucose
* Haemoglobin
* Cholesterol

The AI API analyzes these values and generates:

* Possible disease risk
* Health remarks
* Risk categorization




# Risk Levels

| Glucose Level   | Risk          |
| --------------- | ------------- |
| 70 - 140 mg/dL  | Normal        |
| 141 - 180 mg/dL | Moderate Risk |
| Above 180 mg/dL | High Risk     |



# Admin Credentials

```bash
Username: admin
Password: 12345
```

---

# API Keys Used

## OpenRouter API

Used for AI-based health prediction.

Stored securely using:

```env
OPENROUTER_API_KEY=your_api_key
```

---

# Installation Guide

## Step 1 - Clone Repository

```bash
git clone https://github.com/Hamshii-04/ai_health_prediction_system.git
```

---

## Step 2 - Open Project

```bash
cd ai_health_prediction_system
```

---

## Step 3 - Create Virtual Environment

```bash
python -m venv venv
```

---

## Step 4 - Activate Virtual Environment

### Windows

```bash
.\venv\Scripts\Activate
```

---

## Step 5 - Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Step 6 - Setup Environment Variables

Create `.env` file:

```env
OPENROUTER_API_KEY=your_api_key
```

---

## Step 7 - Run Application

```bash
python app.py
```

---

# Challenges Faced During Development

* MongoDB BSON package conflicts
* API quota and rate limit issues
* PDF text formatting problems
* Session management handling
* Flask route debugging
* Authentication integration
* Responsive UI design challenges

---

# Advantages of the Project

* AI-powered health prediction
* Secure user authentication
* Professional admin dashboard
* Real-time analytics
* PDF report generation
* User-friendly interface
* Centralized patient management

---

# Future Scope

* Real hospital integration
* Cloud deployment
* Doctor consultation system
* Mobile application
* Email notifications
* Advanced ML models
* Live health monitoring

---

# Accuracy

The application provides AI-assisted predictive analysis based on blood values.

Estimated prediction effectiveness:

* 80% - 90% for basic screening and risk assessment.



# Developed By

## Hamshitha A

© 2026 AI Health Prediction System
