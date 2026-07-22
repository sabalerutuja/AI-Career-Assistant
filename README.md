# 🤖 AI Career Assistant

An intelligent career guidance platform developed using **Python, Flask, SQLite, and Machine Learning**. The application helps students analyze their resumes, predict placement chances, prepare for interviews, and receive career recommendations through an interactive web interface.

---

## 📌 Features

### 👤 User Authentication
- User Registration
- Secure Login
- Logout
- User Profile

### 📄 Resume Analyzer
- Upload PDF Resume
- Resume Score Calculation
- ATS Score Prediction
- Resume Grade (A+, A, B, C, D)
- Technical Skill Detection
- Missing Skills Analysis
- Resume Strength Analysis
- Resume Improvement Suggestions
- Career Recommendation

### 📊 Placement Prediction
- Machine Learning-based Placement Prediction
- Placement Probability (%)
- Personalized Improvement Suggestions

### 💼 Career Recommendation
- AI-based Career Recommendation
- Suitable Career Roles
- Expected Placement Probability
- Average Salary Range

### 🎯 Interview Preparation
- HR Interview Questions
- Python Interview Questions
- Java Interview Questions
- Full Stack Interview Questions
- Data Analyst Interview Questions
- AI/ML Interview Questions
- Cloud Computing Questions
- DBMS Questions
- Operating System Questions
- Computer Networks Questions
- Cyber Security Questions
- Aptitude Questions

### 📝 Interview Evaluation
- Automatic Interview Score
- Performance Grade
- Feedback Report

### 📈 Analytics Dashboard
- Total Resume Analyses
- Average Resume Score
- Highest ATS Score
- Latest Career Recommendation

### 📚 History
- Resume Analysis History
- Interview History

### 📄 PDF Report
- Download Resume Analysis Report in PDF

---

## 🛠️ Technologies Used

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### Machine Learning
- Scikit-learn
- Joblib

### PDF Processing
- PyMuPDF (fitz)
- ReportLab

---

## 📂 Project Structure

```
AI-Career-Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── database/
│   └── database.py
│
├── models/
│   ├── placement_model.pkl
│   └── train_model.py
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── resume.html
│   ├── result.html
│   ├── placement.html
│   ├── interview.html
│   ├── interview_questions.html
│   ├── interview_result.html
│   ├── history.html
│   ├── analytics.html
│   ├── career.html
│   └── profile.html
│
└── uploads/
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/sabalerutuja/AI-Career-Assistant.git
```

### Move to Project Folder

```bash
cd AI-Career-Assistant
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Database

```bash
python database/database.py
```

### Run Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 📸 Screenshots

Add screenshots of:

- Home Page
- Login Page
- Dashboard
- Resume Upload
- Resume Analysis Result
- Placement Prediction
- Interview Module
- Analytics Dashboard
- Career Recommendation
- Profile Page

---

## 📊 Machine Learning Model

The Placement Prediction module uses a Machine Learning model trained using **Scikit-learn**.

### Input Features

- CGPA
- Projects
- Internships
- Communication Skills
- Aptitude Score

### Output

- Placement Prediction
- Placement Probability
- Improvement Suggestions

---

## 📄 Resume Analysis

The Resume Analyzer extracts text from PDF resumes using **PyMuPDF** and performs:

- Skill Detection
- ATS Score Calculation
- Resume Score
- Resume Grade
- Career Recommendation
- Resume Suggestions

---

## 🎯 Future Enhancements

- AI Chatbot Career Assistant
- Resume Keyword Optimization
- Live Job Recommendations
- Email Notifications
- Company-wise Interview Questions
- Resume Comparison
- Online Mock Interview with Voice
- AI-based Resume Builder
- Password Encryption
- Cloud Deployment

---

## 👩‍💻 Developer

**Rutuja Sabale**

Computer Engineering Student

Jaihind College of Engineering, Kuran

---

## 📜 License

This project is developed for educational and learning purposes.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.