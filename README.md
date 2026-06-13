# 🏥 AI-Powered Healthcare Prediction & Resource Management System

## 📌 Project Overview

The AI-Powered Healthcare Prediction & Resource Management System is an intelligent healthcare platform designed to improve patient care, assist doctors in clinical decision-making, and optimize hospital resource utilization.

The system combines Artificial Intelligence, Machine Learning, Data Analytics, and Healthcare Management functionalities to predict diseases, estimate patient outcomes, manage hospital resources, analyze medical reports, and provide intelligent healthcare recommendations.

---

## 🚀 Key Features

### 🔐 Authentication & User Management

* User Registration & Login
* Role-Based Access Control
* Secure Password Encryption
* Admin, Doctor, and Patient Roles

### 👨‍⚕️ Patient Management

* Patient Registration
* Medical History Management
* Allergy Tracking
* Insurance Information
* Family History Records

### 🩺 Doctor Management

* Doctor Profiles
* Specialization Management
* Experience Tracking
* Availability Scheduling

### 📅 Appointment Scheduling

* Appointment Booking
* Appointment Management
* Patient-Doctor Assignment
* Appointment Tracking

### 📋 Electronic Health Records (EHR)

* Centralized Patient Records
* Diagnosis History
* Prescriptions
* Doctor Notes
* Insurance Information

### 🤖 AI Disease Prediction

Machine Learning Models:

* Diabetes Prediction
* Heart Disease Prediction

Algorithms Used:

* Random Forest
* Logistic Regression
* Decision Tree

### 📈 Patient Outcome Prediction

Predict:

* Recovery Probability
* ICU Requirement
* Readmission Risk
* Hospital Stay Duration

### 💊 Treatment Recommendation Engine

Provides:

* Recommended Specialists
* Diagnostic Tests
* Treatment Plans
* Severity-Based Recommendations

### 📄 Medical Report Analysis

* PDF Report Upload
* OCR-Based Extraction
* Abnormal Value Detection
* Risk Alert Generation

### 🤖 AI Healthcare Chatbot

Powered by:

* Google Gemini AI

Capabilities:

* Symptom Assistance
* Healthcare Guidance
* Report Explanation
* Health Recommendations

### 🏥 Bed & Resource Management

Manage:

* General Beds
* ICU Beds
* Ventilators
* Oxygen Units

Features:

* Resource Tracking
* Utilization Monitoring
* Resource Alerts

### 👨‍⚕️ Staff Scheduling Optimization

* Shift Management
* Workload Analysis
* Schedule Tracking
* Staff Allocation

### 🚨 Emergency Alert System

Detect:

* Critical Oxygen Levels
* Abnormal Heart Rates

Actions:

* Doctor Alerts
* Nurse Alerts
* Family Notifications
* Ambulance Requests

### 📊 Analytics Dashboard

Visualizations:

* Hospital KPIs
* Resource Availability
* Emergency Alerts
* Resource Utilization Analytics

### 📩 Notification System

* Appointment Reminders
* Treatment Reminders
* Emergency Notifications
* Notification History

---

## 🛠️ Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Database

* PostgreSQL

### AI / Machine Learning

* Scikit-Learn
* Joblib
* Google Gemini AI

### Data Processing

* Pandas
* NumPy

### Visualization

* Plotly

### PDF Analysis

* pdfplumber

### ORM

* SQLAlchemy

---

## 📂 Project Structure

```text
AI_Healthcare_System/
│
├── Home.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── db.py
│
├── models/
│   ├── diabetes_model.pkl
│   └── heart_model.pkl
│
├── pages/
│   ├── 1_Login.py
│   ├── 2_Dashboard.py
│   ├── 3_Patients.py
│   ├── 4_Doctors.py
│   ├── 5_Appointments.py
│   ├── 6_Disease_Prediction.py
│   ├── 7_Patient_Outcome.py
│   ├── 8_Medical_Report_Analysis.py
│   ├── 9_AI_Chatbot.py
│   ├── 10_Treatment_Recommendation.py
│   ├── 11_Bed_Resource_Management.py
│   ├── 12_Staff_Scheduling.py
│   ├── 13_Emergency_Alert_System.py
│   ├── 14_Analytics_Dashboard.py
│   ├── 15_Notification_System.py
│   └── 16_EHR_Management.py
│
├── utils/
│
└── assets/
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Healthcare-Prediction-Resource-Management-System.git
```

### Navigate to Project

```bash
cd AI_Healthcare_System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure PostgreSQL

Create Database:

```sql
CREATE DATABASE healthcare_ai;
```

### Run Application

```bash
streamlit run Home.py
```

---

## 📈 Machine Learning Capabilities

### Disease Prediction

* Diabetes Detection
* Heart Disease Detection

### Outcome Prediction

* Recovery Probability
* ICU Risk
* Readmission Risk
* Length of Stay Prediction

### Treatment Recommendation

* Specialist Recommendation
* Diagnostic Test Recommendation
* Treatment Guidance

---

## 🎯 Project Objectives

* Improve Patient Care Quality
* Assist Doctors with AI-Powered Insights
* Optimize Hospital Resource Allocation
* Reduce Operational Costs
* Enable Data-Driven Healthcare Decisions

---

## 📸 Screenshots

Add screenshots here after deployment:

* Login Page
* Dashboard
* Disease Prediction Module
* AI Chatbot
* Resource Management
* Analytics Dashboard

---

## 👨‍💻 Author

**Omkar Sai**

Machine Learning & AI Enthusiast

GitHub: https://github.com/omkarasai18

---

## ⭐ Future Enhancements

* SMS Integration
* WhatsApp Notifications
* Cloud Deployment
* Real-Time Monitoring
* Advanced Deep Learning Models
* Multi-Hospital Support
* Mobile Application
