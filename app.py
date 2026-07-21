from flask import Flask, render_template, request,  redirect, session, send_file
from werkzeug.utils import secure_filename
import os
import fitz
import joblib
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
import random
import sqlite3
from flask import *

HR_QUESTIONS = [
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in 5 years?",
        "Tell me about your final year project.",
        "Describe yourself in one minute.",
        "Why do you want to join our company?",
        "How do you handle pressure?",
        "Tell me about a challenge you faced.",
        "What motivates you?",
        "What is your biggest achievement?",
        "Are you willing to relocate?",
        "How do you manage deadlines?",
        "Do you prefer teamwork or individual work?",
        "Tell us about your internship.",
        "What are your career goals?",
        "How do you handle criticism?",
        "Describe your leadership skills.",
        "Why should we choose you?",
        "Tell us about a failure and what you learned.",
        "How do you stay updated with technology?",
        "What are your hobbies?",
        "Do you have any questions for us?",
        "What makes you different from other candidates?"
]

PYTHON_QUESTIONS = [
        "What is Python?",
        "Difference between List and Tuple.",
        "Explain Dictionary.",
        "What are Sets?",
        "What is a Lambda Function?",
        "What is List Comprehension?",
        "Explain OOP in Python.",
        "What is Inheritance?",
        "What is Polymorphism?",
        "Explain Encapsulation.",
        "Difference between == and is.",
        "What are decorators?",
        "What is Flask?",
        "What is Django?",
        "What is Exception Handling?",
        "What are Modules?",
        "What are Packages?",
        "What is PIP?",
        "Explain Virtual Environment.",
        "Difference between NumPy and Pandas.",
        "What is Machine Learning?",
        "What is API?",
        "Difference between GET and POST.",
        "What is JSON?",
        "Explain your Python project."
]

JAVA_QUESTIONS = [
    "What is Java?",
    "What are JVM, JRE and JDK?",
    "Explain Object-Oriented Programming in Java.",
    "What is Inheritance?",
    "What is Polymorphism?",
    "What is Abstraction?",
    "What is Encapsulation?",
    "Difference between Interface and Abstract Class.",
    "What is Exception Handling?",
    "Difference between Checked and Unchecked Exceptions.",
    "What is Multithreading?",
    "What is a Constructor?",
    "Difference between == and equals().",
    "What are Collections?",
    "Difference between ArrayList and LinkedList.",
    "What is Method Overloading?",
    "What is Method Overriding?",
    "What is Garbage Collection?",
    "What is String Pool?",
    "Explain your Java project.",
    "What are Packages?",
    "What is JDBC?",
    "Difference between HashMap and TreeMap.",
    "What is Synchronization?",
    "What are Access Modifiers?"
]

FULLSTACK_QUESTIONS = [
    "What is HTML?",
    "Difference between HTML and HTML5.",
    "What is CSS?",
    "What is Bootstrap?",
    "What is JavaScript?",
    "Difference between var, let and const.",
    "What is DOM?",
    "What is React?",
    "What is Node.js?",
    "What is Express.js?",
    "What is Flask?",
    "Difference between Frontend and Backend.",
    "What is REST API?",
    "Difference between GET and POST.",
    "What is JSON?",
    "What is AJAX?",
    "What is Authentication?",
    "What is JWT?",
    "What is Git?",
    "What is GitHub?",
    "Explain MVC Architecture.",
    "Difference between SQL and NoSQL.",
    "Explain your Full Stack project.",
    "What is Responsive Design?",
    "What is Session Management?"
]

DATA_ANALYST_QUESTIONS = [
    "What is Data Analytics?",
    "What is Data Cleaning?",
    "Difference between CSV and Excel.",
    "What is Pandas?",
    "What is NumPy?",
    "What is Matplotlib?",
    "What is Power BI?",
    "What is Tableau?",
    "Difference between Structured and Unstructured Data.",
    "What is Data Visualization?",
    "Explain ETL Process.",
    "What is SQL?",
    "Explain GROUP BY.",
    "Difference between INNER JOIN and LEFT JOIN.",
    "What is Data Wrangling?",
    "What is Missing Data?",
    "Difference between Mean and Median.",
    "Explain Correlation.",
    "What is Machine Learning?",
    "Explain your Data Analytics project.",
    "What is Dashboard?",
    "Difference between KPI and Metrics.",
    "What is Business Intelligence?",
    "What is Data Mining?",
    "What is Excel Pivot Table?"
]

AIML_QUESTIONS = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "Difference between AI and ML.",
    "What is Deep Learning?",
    "Explain Supervised Learning.",
    "Explain Unsupervised Learning.",
    "What is Reinforcement Learning?",
    "What is Overfitting?",
    "What is Underfitting?",
    "What is Training Data?",
    "What is Testing Data?",
    "What is Feature Engineering?",
    "What is a Decision Tree?",
    "What is Random Forest?",
    "What is Linear Regression?",
    "What is Logistic Regression?",
    "What is KNN?",
    "What is CNN?",
    "What is TensorFlow?",
    "What is Scikit-learn?",
    "What is Accuracy?",
    "What is Precision and Recall?",
    "What is Confusion Matrix?",
    "Explain your AI project.",
    "Difference between Classification and Regression."
]

CLOUD_QUESTIONS = [
    "What is Cloud Computing?",
    "Explain IaaS, PaaS and SaaS.",
    "What is AWS?",
    "What is Microsoft Azure?",
    "What is Google Cloud?",
    "What is EC2?",
    "What is S3?",
    "What is Virtualization?",
    "Difference between Public and Private Cloud.",
    "What is Hybrid Cloud?",
    "What is Docker?",
    "What is Kubernetes?",
    "What is Load Balancing?",
    "What is Auto Scaling?",
    "What is Cloud Security?",
    "What is Serverless Computing?",
    "What is CDN?",
    "What is Cloud Storage?",
    "What is Backup and Recovery?",
    "Explain your Cloud project.",
    "Difference between VM and Container.",
    "What is DevOps?",
    "What is CI/CD?",
    "What is IAM?",
    "What are Cloud Services?"
]

DBMS_QUESTIONS = [
    "What is DBMS?",
    "Difference between DBMS and RDBMS.",
    "What is a Primary Key?",
    "What is a Foreign Key?",
    "What is Normalization?",
    "Explain 1NF, 2NF and 3NF.",
    "What is Denormalization?",
    "Difference between DELETE, DROP and TRUNCATE.",
    "What is SQL?",
    "What are SQL JOINs?",
    "Difference between INNER JOIN and LEFT JOIN.",
    "What is GROUP BY?",
    "What is HAVING Clause?",
    "Difference between WHERE and HAVING.",
    "What is Indexing?",
    "What is a View?",
    "What is a Stored Procedure?",
    "What is a Trigger?",
    "What are ACID Properties?",
    "What is Transaction Management?",
    "Difference between CHAR and VARCHAR.",
    "What is Composite Key?",
    "Explain ER Diagram.",
    "What is Candidate Key?",
    "Explain your database project."
]

OS_QUESTIONS = [
    "What is an Operating System?",
    "What is a Process?",
    "What is a Thread?",
    "Difference between Process and Thread.",
    "What is CPU Scheduling?",
    "What is Round Robin Scheduling?",
    "What is FCFS Scheduling?",
    "What is Deadlock?",
    "What are the conditions of Deadlock?",
    "How can Deadlock be prevented?",
    "What is Paging?",
    "What is Segmentation?",
    "Difference between Paging and Segmentation.",
    "What is Virtual Memory?",
    "What is Cache Memory?",
    "Difference between RAM and ROM.",
    "What is Context Switching?",
    "What is Multitasking?",
    "What is Semaphore?",
    "What is Critical Section?",
    "Explain Producer Consumer Problem.",
    "What is Disk Scheduling?",
    "What is Thrashing?",
    "Difference between User Mode and Kernel Mode.",
    "Explain Memory Management."
]

CN_QUESTIONS = [
    "What is Computer Network?",
    "Explain OSI Model.",
    "Explain TCP/IP Model.",
    "Difference between TCP and UDP.",
    "What is IP Address?",
    "Difference between IPv4 and IPv6.",
    "What is DNS?",
    "What is DHCP?",
    "What is HTTP?",
    "Difference between HTTP and HTTPS.",
    "What is FTP?",
    "What is SMTP?",
    "What is Router?",
    "What is Switch?",
    "Difference between Hub and Switch.",
    "What is MAC Address?",
    "What is Subnet Mask?",
    "What is Firewall?",
    "What is VPN?",
    "What is Network Topology?",
    "Difference between LAN, MAN and WAN.",
    "Explain Three-way Handshake.",
    "What is Packet Switching?",
    "What is Network Security?",
    "Explain your networking project."
]

CYBER_QUESTIONS = [
    "What is Cyber Security?",
    "What is Malware?",
    "Difference between Virus and Worm.",
    "What is Phishing?",
    "What is Ransomware?",
    "What is Firewall?",
    "What is Encryption?",
    "Difference between Symmetric and Asymmetric Encryption.",
    "What is Authentication?",
    "What is Authorization?",
    "What is SQL Injection?",
    "What is Cross Site Scripting?",
    "What is Two-Factor Authentication?",
    "What is VPN?",
    "What is Ethical Hacking?",
    "What is Penetration Testing?",
    "What is Digital Signature?",
    "What is Hashing?",
    "What is Social Engineering?",
    "What is Zero-Day Attack?",
    "What is IDS?",
    "What is IPS?",
    "Difference between White Hat and Black Hat Hacker.",
    "What is Cyber Forensics?",
    "Explain a recent cyber attack."
]

APTITUDE_QUESTIONS = [
    "What is 20% of 500?",
    "Find the average of 10, 20 and 30.",
    "A train travels 120 km in 2 hours. Find its speed.",
    "Solve a Time and Work problem.",
    "Solve a Profit and Loss problem.",
    "Solve a Percentage problem.",
    "Find the next number: 2, 4, 8, 16, ?",
    "Find the odd one out.",
    "Solve a Blood Relation question.",
    "Solve a Seating Arrangement question.",
    "A coin is tossed once. What is the probability of getting a head?",
    "Solve a Ratio and Proportion question.",
    "Solve a Calendar problem.",
    "Solve a Clock problem.",
    "Simplify: 24 × 5 ÷ 6",
    "Find the missing number in the series.",
    "Solve a Logical Reasoning puzzle.",
    "Solve a Coding Aptitude question.",
    "Solve a Basic Algebra question.",
    "What is the square root of 625?",
    "If the cost price is ₹500 and the selling price is ₹650, find the profit percentage.",
    "Complete the analogy: Book : Read :: Pen : ?",
    "Find the next alphabet series: A, C, E, G, ?",
    "A person walks 5 km north and then 3 km east. How far is he from the starting point?",
    "Solve a Quantitative Aptitude question."
]

SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "HTML",
    "CSS",
    "JavaScript",
    "SQL",
    "Flask",
    "Django",
    "React",
    "Node.js",
    "Machine Learning",
    "Artificial Intelligence",
    "Data Science",
    "Git",
    "GitHub",
    "MongoDB",
    "MySQL",
    "AWS"
]


app = Flask(__name__)
app.secret_key = "career_assistant_secret_key"

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

placement_model = joblib.load("models/placement_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("career.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, name, email FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = user[2]      # Email
            session["name"] = user[1]      # Name
            return redirect("/dashboard")
        else:
            return render_template(
                "login.html",
                error="Invalid Email or Password!"
            )

    return render_template("login.html")
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    # Latest Career Recommendation
    cursor.execute("""
        SELECT career
        FROM resume_history
        WHERE username=?
        ORDER BY id DESC
        LIMIT 1
    """, (session["user"],))

    career = cursor.fetchone()

    if career:
        latest_career = career[0]
    else:
        latest_career = "No Resume Analyzed Yet"

    # Total Resume Analyses
    cursor.execute("""
        SELECT COUNT(*)
        FROM resume_history
        WHERE username=?
    """, (session["user"],))

    total = cursor.fetchone()[0]

    conn.close()

    return render_template(
    "dashboard.html",
    name=session["name"],
    latest_career=latest_career,
    total=total,
)
@app.route("/resume", methods=["GET", "POST"])
def resume():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        file = request.files["resume"]

        if file:

            try:

                # Allow only PDF files
                if not file.filename.lower().endswith(".pdf"):
                    return render_template(
                        "resume.html",
                        error="Only PDF files are allowed!"
                    )

                filename = secure_filename(file.filename)

                filepath = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(filepath)

                # Read PDF
                doc = fitz.open(filepath)

                text = ""

                for page in doc:
                    text += page.get_text()

                doc.close()

                # Delete uploaded file after reading
                os.remove(filepath)

                # Resume Section Check
                sections = {
                    "Contact Information": any(word in text.lower() for word in ["email", "phone", "@"]),
                    "Education": "education" in text.lower(),
                    "Projects": "project" in text.lower(),
                    "Experience": "experience" in text.lower(),
                    "Certifications": any(word in text.lower() for word in ["certification", "certificate"])
                }

                # Find Skills
                found_skills = []

                for skill in SKILLS:
                    if skill.lower() in text.lower():
                        found_skills.append(skill)

                # Resume Score
                score = len(found_skills) * 5

                if score > 100:
                    score = 100

                # ATS Score
                ats_score = score + 20

                if ats_score > 100:
                    ats_score = 100

                # Grade
                if score >= 90:
                    grade = "A+"
                elif score >= 80:
                    grade = "A"
                elif score >= 70:
                    grade = "B"
                elif score >= 60:
                    grade = "C"
                else:
                    grade = "D"

                # Missing Skills
                missing_skills = []

                for skill in SKILLS:
                    if skill not in found_skills:
                        missing_skills.append(skill)

                # Suggestions
                suggestions = []

                if score < 60:
                    suggestions.append("Add more technical skills to improve your resume.")

                if "GitHub" not in found_skills:
                    suggestions.append("Include your GitHub profile link.")

                if "AWS" not in found_skills:
                    suggestions.append("Learn cloud technologies like AWS.")

                if "Machine Learning" not in found_skills:
                    suggestions.append("Add Machine Learning skills if relevant.")

                if len(found_skills) >= 10:
                    suggestions.append("Great! Your resume contains a good variety of technical skills.")

                # Resume Strength Analysis
                strengths = []

                if score >= 80:
                    strengths.append("Excellent resume quality with strong technical skills.")

                elif score >= 60:
                    strengths.append("Good resume with decent technical skill coverage.")

                else:
                    strengths.append("Resume needs improvement to increase ATS performance.")

                if "Python" in found_skills:
                    strengths.append("Strong Python programming knowledge.")

                if "Java" in found_skills:
                    strengths.append("Java programming skills detected.")

                if "SQL" in found_skills:
                    strengths.append("Database management skills detected.")

                if "GitHub" in found_skills:
                    strengths.append("Version control experience found.")

                if "Machine Learning" in found_skills:
                    strengths.append("Machine Learning knowledge detected.")

                if "Artificial Intelligence" in found_skills:
                    strengths.append("Artificial Intelligence skills detected.")

                if "AWS" in found_skills:
                    strengths.append("Cloud computing knowledge detected.")

                if len(found_skills) >= 10:
                    strengths.append("Excellent variety of technical skills.")

                # Career Recommendation
                career = "Software Developer"

                if "Machine Learning" in found_skills or "Artificial Intelligence" in found_skills:
                    career = "AI / Machine Learning Engineer"

                elif "Python" in found_skills and "Flask" in found_skills:
                    career = "Python Backend Developer"

                elif "React" in found_skills and "JavaScript" in found_skills:
                    career = "Frontend / Full Stack Developer"

                elif "SQL" in found_skills and "Python" in found_skills:
                    career = "Data Analyst"

                elif "AWS" in found_skills:
                    career = "Cloud Engineer"

                # Save Result
                conn = sqlite3.connect("career.db")
                cursor = conn.cursor()

                cursor.execute("""
                    INSERT INTO resume_history
                    (username, score, ats_score, grade, career)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    session["user"],
                    score,
                    ats_score,
                    grade,
                    career
                ))

                conn.commit()
                conn.close()

                return render_template(
                    "result.html",
                    score=score,
                    ats_score=ats_score,
                    grade=grade,
                    found_skills=found_skills,
                    missing_skills=missing_skills[:5],
                    suggestions=suggestions,
                    strengths=strengths,
                    career=career,
                    sections=sections
                )

            except Exception as e:

                return render_template(
                    "resume.html",
                    error=f"Error reading PDF: {e}"
                )

    return render_template("resume.html")
    
@app.route("/register", methods=["GET","POST"])
def register():

    if request.method=="POST":

        name=request.form["name"]
        email=request.form["email"]
        password=request.form["password"]

        conn=sqlite3.connect("career.db")
        cursor=conn.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        existing = cursor.fetchone()

        if existing:
            conn.close()
            return render_template(
                "register.html",
                error="Email already registered!"
            )
        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name,email,password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")

@app.route("/placement", methods=["GET", "POST"])
def placement():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        try:
            cgpa = float(request.form["cgpa"])
            projects = int(request.form["projects"])
            internships = int(request.form["internships"])
            communication = int(request.form["communication"])
            aptitude = int(request.form["aptitude"])

            # Validate Input
            if cgpa < 0 or cgpa > 10:
                raise ValueError("Invalid CGPA")

            if communication < 1 or communication > 10:
                raise ValueError("Invalid Communication Score")

            if aptitude < 0 or aptitude > 100:
                raise ValueError("Invalid Aptitude Score")

            # ML Prediction
            prediction = placement_model.predict([
                [cgpa, projects, internships, communication, aptitude]
            ])

            # Probability Calculation
            probability = min(
                int(
                    (cgpa * 10) +
                    (projects * 5) +
                    (internships * 10) +
                    (communication * 3) +
                    (aptitude * 0.4)
                ),
                100
            )

            if prediction[0] == 1:
                result = "High Chance of Placement"
                status = "success"
            else:
                result = "Low Chance of Placement"
                status = "danger"

            suggestions = []

            if cgpa < 8:
                suggestions.append("Improve your CGPA.")

            if projects < 3:
                suggestions.append("Build more real-world projects.")

            if internships < 1:
                suggestions.append("Complete at least one internship.")

            if communication < 7:
                suggestions.append("Improve your communication skills.")

            if aptitude < 70:
                suggestions.append("Practice aptitude and reasoning daily.")

            if probability >= 90:
                suggestions.append("Excellent profile! Keep learning advanced technologies.")

            if not suggestions:
                suggestions.append("Your profile looks good. Continue improving your technical skills.")

            return render_template(
                "placement.html",
                result=result,
                probability=probability,
                status=status,
                suggestions=suggestions
            )

        except Exception as e:
            return render_template(
                "placement.html",
                error=f"Error: {str(e)}"
            )

    return render_template("placement.html")
@app.route("/interview", methods=["GET", "POST"])
def interview():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        domain = request.form["domain"]
        difficulty = request.form["difficulty"]
        question_count = int(request.form["questions"])

        QUESTION_BANKS = {
            "HR": HR_QUESTIONS,
            "Python": PYTHON_QUESTIONS,
            "Java": JAVA_QUESTIONS,
            "FullStack": FULLSTACK_QUESTIONS,
            "DataAnalyst": DATA_ANALYST_QUESTIONS,
            "AIML": AIML_QUESTIONS,
            "Cloud": CLOUD_QUESTIONS,
            "DBMS": DBMS_QUESTIONS,
            "OS": OS_QUESTIONS,
            "CN": CN_QUESTIONS,
            "Cyber": CYBER_QUESTIONS,
            "Aptitude": APTITUDE_QUESTIONS
        }

        questions = random.sample(
            QUESTION_BANKS.get(domain, HR_QUESTIONS),
            min(question_count, len(QUESTION_BANKS.get(domain, HR_QUESTIONS)))
        )
        return render_template(
            "interview_questions.html",
            domain=domain,
            difficulty=difficulty,
            questions=questions
        )

    return render_template(
        "interview.html",
        total_questions=25
        )

@app.route("/evaluate_interview", methods=["POST"])
def evaluate_interview():

    print(request.form)

    if "user" not in session:
        return redirect("/login")

    answers = []

    # Read submitted answers
    for i in range(1, 26):
        answer = request.form.get(f"answer{i}")
        if answer:
            answers.append(answer)

    total_questions = len(answers)

    # Simple scoring logic
    score = 0

    for answer in answers:
        if len(answer.strip()) > 30:
            score += 20

    score = min(score, 100)

    # Feedback
    if score >= 80:
        feedback = "Excellent interview performance!"
        grade = "A"

    elif score >= 60:
        feedback = "Good performance. Keep practicing."
        grade = "B"

    elif score >= 40:
        feedback = "Average performance. Improve technical knowledge."
        grade = "C"

    else:
        feedback = "Needs improvement. Practice more interview questions."
        grade = "D"

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO interview_history
    (username, domain, difficulty, score, grade, feedback)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        session["user"],
        request.form["domain"],
        request.form.get("difficulty"),
        score,
        grade,
        feedback
    ))

    conn.commit()
    conn.close()

    return render_template(
        "interview_result.html",
        score=score,
        grade=grade,
        feedback=feedback,
        total_questions=total_questions
    )

               
@app.route("/history")
def history():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT score, ats_score, grade, career, created_at
    FROM resume_history
    WHERE username=?
    ORDER BY id DESC
    """, (session["user"],))
    history = cursor.fetchall()

    conn.close()

    return render_template("history.html", history=history)


@app.route("/delete_history")
def delete_history():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM resume_history
        WHERE username=?
    """, (session["user"],))

    conn.commit()
    conn.close()

    return redirect("/history")

@app.route("/profile")
def profile():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    # User details
    cursor.execute("""
        SELECT name, email
        FROM users
        WHERE email=?
    """, (session["user"],))

    user = cursor.fetchone()

    # Resume statistics
    cursor.execute("""
        SELECT COUNT(*), MAX(score), MAX(ats_score)
        FROM resume_history
        WHERE username=?
    """, (session["user"],))

    stats = cursor.fetchone()

    conn.close()

    return render_template(
        "profile.html",
        user=user,
        stats=stats
    )

@app.route("/analytics")
def analytics():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    # Resume statistics
    cursor.execute("""
    SELECT COUNT(*),
           AVG(score),
           MAX(ats_score)
    FROM resume_history
    WHERE username=?
    """, (session["user"],))

    data = cursor.fetchone()

    total = data[0]
    average = round(data[1], 2) if data[1] else 0
    highest = data[2] if data[2] else 0

    # Latest Career Recommendation
    cursor.execute("""
    SELECT career
    FROM resume_history
    WHERE username=?
    ORDER BY id DESC
    LIMIT 1
    """, (session["user"],))

    career = cursor.fetchone()

    if career:
        latest_career = career[0]
    else:
        latest_career = "Not Available"

    conn.close()

    return render_template(
        "analytics.html",
        total=total,
        average=average,
        highest=highest,
        latest_career=latest_career
    )
@app.route("/career")
def career_page():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT career
    FROM resume_history
    WHERE username=?
    ORDER BY id DESC
    LIMIT 1
    """, (session["user"],))

    result = cursor.fetchone()
    conn.close()

    if not result:
        return render_template(
            "career.html",
            careers=[],
            message="Please analyze your resume first."
        )

    main_career = result[0]

    career_list = []

    if main_career == "AI / Machine Learning Engineer":
        career_list = [
            ("AI / Machine Learning Engineer", "95%", "₹8 - 18 LPA"),
            ("Data Scientist", "90%", "₹8 - 20 LPA"),
            ("Python Developer", "85%", "₹6 - 12 LPA")
        ]

    elif main_career == "Python Backend Developer":
        career_list = [
            ("Python Backend Developer", "95%", "₹6 - 12 LPA"),
            ("Full Stack Developer", "88%", "₹6 - 15 LPA"),
            ("Software Engineer", "85%", "₹5 - 10 LPA")
        ]

    elif main_career == "Frontend / Full Stack Developer":
        career_list = [
            ("Frontend Developer", "95%", "₹5 - 12 LPA"),
            ("Full Stack Developer", "92%", "₹6 - 15 LPA"),
            ("UI Developer", "85%", "₹5 - 9 LPA")
        ]

    elif main_career == "Data Analyst":
        career_list = [
            ("Data Analyst", "95%", "₹5 - 10 LPA"),
            ("Business Analyst", "90%", "₹6 - 12 LPA"),
            ("Data Scientist", "82%", "₹8 - 20 LPA")
        ]

    elif main_career == "Cloud Engineer":
        career_list = [
            ("Cloud Engineer", "95%", "₹8 - 18 LPA"),
            ("DevOps Engineer", "90%", "₹8 - 16 LPA"),
            ("System Administrator", "85%", "₹5 - 9 LPA")
        ]

    else:
        career_list = [
            ("Software Developer", "90%", "₹5 - 12 LPA"),
            ("Software Engineer", "85%", "₹6 - 12 LPA"),
            ("Programmer", "80%", "₹4 - 8 LPA")
        ]

    return render_template(
        "career.html",
        careers=career_list
    )
@app.route("/download_report")
def download_report():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("career.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT score, ats_score, grade, career
    FROM resume_history
    WHERE username=?
    ORDER BY id DESC
    LIMIT 1
    """, (session["user"],))

    data = cursor.fetchone()

    conn.close()

    if not data:
        return "No Resume Analysis Found!"

    filename = f"{session['name']}_Resume_Report.pdf"

    pdf = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "<font color='blue'><b>AI Career Assistant</b></font>",
            styles["Title"]
        )
    )

    elements.append(
    Paragraph(
        "<b>Resume Analysis Report</b>",
        styles["Heading2"]
        )
    )
    elements.append(Paragraph("<br/>", styles["Normal"]))
    elements.append(
        Paragraph(
            "-----------------------------------------------------------",
            styles["Normal"]
        )
    )

    elements.append(Paragraph(f"<b>👤 User:</b> {session['user']}", styles["Normal"]))

    elements.append(Paragraph(
        f"<b>📅 Generated On:</b> {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        styles["Normal"]))

    elements.append(Paragraph("<br/>", styles["Normal"]))

    elements.append(Paragraph(f"<b>📄 Resume Score:</b> {data[0]}/100", styles["Normal"]))

    elements.append(Paragraph(f"<b>🤖 ATS Score:</b> {data[1]}/100", styles["Normal"]))

    elements.append(Paragraph(f"<b>🏆 Grade:</b> {data[2]}", styles["Normal"]))

    elements.append(Paragraph(f"<b>💼 Recommended Career:</b> {data[3]}", styles["Normal"]))

    elements.append(Paragraph("<br/>", styles["Normal"]))

    elements.append(
        Paragraph(
            "<b>Thank you for using AI Career Assistant.</b>",
            styles["Heading3"]
        )
    )

    elements.append(
        Paragraph(
            "Keep improving your resume to increase your placement opportunities.",
            styles["Normal"]
        )
    )
    pdf.build(elements)

    return send_file(
        filename,
        as_attachment=True
    )

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")

if __name__=="__main__":
    app.run(debug=True)