import random 
import json
import os
import google.generativeai as genai
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from flask import render_template, request, flash, redirect, url_for
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from services.pathway_model import analyze_skill_gap
from services.resume_parser import analyze_resume
from services.interview_engine import generate_ai_feedback



# --- API KEY CONFIGURATION ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

app = Flask(__name__)
app.secret_key = "super-secret-key-change-this-in-production"

# --- DATABASE CONFIGURATION ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///careercompass.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- DATABASE MODELS ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False) 
    
    # Dynamic Profile Data
    target_job = db.Column(db.String(100), default="Software Engineer")
    experience_level = db.Column(db.String(50), default="Entry Level / Student")
    virtual_classroom = db.Column(db.String(10), default="on")

class Bookmark(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(120), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    url = db.Column(db.String(500), nullable=False)
    type = db.Column(db.String(50), default="Resource")

# Automatically create any new database tables (like Bookmarks)
with app.app_context():
    db.create_all()


def analyze_skill_gap(cgpa, role):
    # Convert CGPA to a base baseline score (out of 100)
    try:
        base_score = float(cgpa) * 8  
    except ValueError:
        base_score = 60

    # A mock database of roles and their specific skill matrices
    role_matrices = {
        "Frontend Developer": {
            "current_skills": ["HTML5", "CSS3", "JavaScript"],
            "missing_skills": ["React/Vue", "Advanced UI/UX Principles", "State Management"],
            "role_modifier": 15
        },
        "Data Scientist": {
            "current_skills": ["Python", "Pandas", "Statistical Analysis"],
            "missing_skills": ["Decision Tree Modeling", "Advanced Neural Networks", "MLOps"],
            "role_modifier": 22
        },
        "Cybersecurity Analyst": {
            "current_skills": ["Network Fundamentals", "Basic Cryptography"],
            "missing_skills": ["SQL Injection Mitigation", "Penetration Testing", "Cloud Security"],
            "role_modifier": 18
        },
        "UI/UX Designer": {
            "current_skills": ["Figma", "Wireframing", "User Research"],
            "missing_skills": ["A/B Testing", "Interaction Design", "Accessibility Standards"],
            "role_modifier": 12
        }
    }

    data = role_matrices.get(role, {
        "current_skills": ["Problem Solving", "Communication"],
        "missing_skills": ["Domain-Specific Tools", "Advanced Methodologies"],
        "role_modifier": 10
    })

    final_score = min(int(base_score + data["role_modifier"]), 98)

    return {
        "role": role,
        "cgpa": cgpa,
        "match_score": final_score,
        "current_skills": data["current_skills"],
        "missing_skills": data["missing_skills"]
    }
    

# Custom Decorator: Protect routes that require login
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            flash("Please log in first to access the dashboard.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

# ==========================================
# 🌐 PUBLIC / AUTH PAGES
# ==========================================

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["user"] = user.email  
            session["full_name"] = user.full_name 
            flash("Welcome back!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid email or password.", "danger")

    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email already registered. Please log in.", "warning")
            return redirect(url_for("login"))

        hashed_password = generate_password_hash(password)
        new_user = User(full_name=name, email=email, password=hashed_password)
        
        db.session.add(new_user)
        db.session.commit()

        flash("Account created successfully! Please log in.", "success")
        return redirect(url_for("login"))

    return render_template("signup.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("You have been logged out.", "info")
    return redirect(url_for("login"))

# ==========================================
# 👤 STUDENT CORE PAGES (PROTECTED)
# ==========================================

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=session.get("user"))

@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    current_user = User.query.filter_by(email=session.get("user")).first()

    if request.method == "POST":
        current_user.full_name = request.form.get('full_name')
        current_user.target_job = request.form.get('target_job')
        current_user.experience_level = request.form.get('exp_level')
        
        current_user.virtual_classroom = 'on' if request.form.get('virtual_classroom') else 'off'

        db.session.commit()
        session['full_name'] = current_user.full_name 

        flash("Profile updated successfully!", "success")
        return redirect(url_for("profile"))
    
    return render_template("profile.html", 
                           full_name=current_user.full_name,
                           target_job=current_user.target_job,
                           exp_level=current_user.experience_level,
                           virtual_classroom=current_user.virtual_classroom)

@app.route("/resume", methods=["GET", "POST"])
@login_required
def resume():
    if request.method == "POST":
        if "resume_file" not in request.files:
            flash("No file part found.", "danger")
            return redirect(request.url)
            
        file = request.files["resume_file"]
        
        if file.filename == "":
            flash("No selected file.", "warning")
            return redirect(request.url)
            
        if file and file.filename.endswith(".pdf"):
            result = analyze_resume(file)
            
            if result["status"] == "Success":
                return render_template(
                    "analysis.html",
                    ats_score=result['score'],
                    strengths=result['found_skills'], 
                    weaknesses=result['missing_skills'],
                    missing_keywords=result['missing_skills'] 
                )
            else:
                flash(result["message"], "danger")
                return redirect(url_for("resume"))
                
        else:
            flash("Please upload a valid PDF file.", "danger")
            return redirect(url_for("resume"))
            
    return render_template("resume.html")

@app.route("/analysis")
@login_required
def analysis():
    return render_template("analysis.html")

@app.route('/skills', methods=['GET', 'POST'])
def skills():
    if request.method == 'POST':
        cgpa = request.form.get('cgpa')
        role = request.form.get('role')
        
        analysis_results = analyze_skill_gap(cgpa, role)
        print("BACKEND RESULTS:", analysis_results) 
        
        return render_template('skills.html', results=analysis_results)
    
    return render_template('skills.html', results=None)

@app.route("/jobs")
@login_required
def jobs():
    current_user = User.query.filter_by(email=session.get("user")).first()
    target = current_user.target_job

    jobs_file_path = os.path.join(app.root_path, 'data', 'jobs.json')
    with open(jobs_file_path, 'r') as file:
        all_jobs = json.load(file)

    recommended_jobs = [job for job in all_jobs if job['role'] == target]

    return render_template("jobs.html", jobs=recommended_jobs, target=target)

@app.route("/roadmap")
@login_required
def roadmap():
    current_user = User.query.filter_by(email=session.get("user")).first()
    target = current_user.target_job

    roadmap_file_path = os.path.join(app.root_path, 'data', 'roadmap.json')
    with open(roadmap_file_path, 'r') as file:
        all_roadmaps = json.load(file)

    user_roadmap = next((item for item in all_roadmaps if item['role'] == target), None)

    return render_template("roadmap.html", roadmap=user_roadmap, target=target)

@app.route("/interview", methods=["GET", "POST"])
@login_required
def interview():
    question_bank = {
        "Web Development & UI": {
            "Easy": [
                "Explain the difference between a class and an ID in CSS.",
                "How do you ensure a blog website is responsive across all devices?"
            ],
            "Intermediate": [
                "What are the main advantages of using a utility-first CSS framework like Tailwind?",
                "Describe the lifecycle of a web request from browser to server and back."
            ],
            "Difficult": [
                "How would you design a virtual classroom interface for a web application?",
                "Explain how the Virtual DOM works."
            ]
        },
        "Data Science & Analytics": {
            "Easy": [
                "What is a dataset?",
                "Explain the difference between mean, median, and mode."
            ],
            "Intermediate": [
                "How would you explain the logic of a decision tree model to a non-technical stakeholder?",
                "What is the difference between supervised and unsupervised learning?"
            ],
            "Difficult": [
                "Explain how to build a decision tree model for predicting delinquency based on income, credit utilization, and missed payments.",
                "Describe the mathematical concept behind gradient descent."
            ]
        },
        "Python & Automation": {
            "Easy": [
                "What is a list in Python?",
                "How do you write a basic loop?"
            ],
            "Intermediate": [
                "Explain how you would write a Python script to download audio from a web URL like YouTube.",
                "What are decorators in Python?"
            ],
            "Difficult": [
                "Explain the Global Interpreter Lock (GIL) in Python.",
                "How do you manage memory profiling in large Python applications?"
            ]
        },
        "Cybersecurity": {
            "Easy": [
                "What makes a password strong?",
                "What is two-factor authentication?"
            ],
            "Intermediate": [
                "Describe the principle behind a SQL Injection attack without providing specific code examples for exploitation.",
                "What is Cross-Site Scripting (XSS)?"
            ],
            "Difficult": [
                "Explain how public-key cryptography works.",
                "Describe the process of a buffer overflow attack."
            ]
        },
        "Computer Science Theory": {
            "Easy": [
                "What is an algorithm?",
                "Explain what a basic data structure is."
            ],
            "Intermediate": [
                "Explain the core concepts of the Theory of Computation (TOC) in simple language.",
                "What is a Turing Machine?"
            ],
            "Difficult": [
                "Explain the difference between P and NP problems.",
                "Describe how a deterministic finite automaton (DFA) evaluates a string."
            ]
        }
    }
    
    ai_response = None
    
    selected_category = request.args.get("category", "Web Development & UI")
    selected_difficulty = request.args.get("difficulty", "Easy")
    
    current_bucket = question_bank[selected_category][selected_difficulty]
    question = random.choice(current_bucket)
    
    if request.method == "POST":
        user_answer = request.form.get("answer")
        asked_question = request.form.get("asked_question") 
        
        result = generate_ai_feedback(asked_question, user_answer, api_key)
        
        if result["status"] == "Success":
            ai_response = result["feedback"]
            question = asked_question 
        else:
            flash(result["message"], "danger")
            
    categories = list(question_bank.keys())
    difficulties = ["Easy", "Intermediate", "Difficult"]
            
    return render_template(
        "interview.html", 
        question=question, 
        feedback=ai_response,
        categories=categories,
        difficulties=difficulties,
        selected_category=selected_category,
        selected_difficulty=selected_difficulty
    )

@app.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    if request.method == "POST":
        flash("Settings updated successfully!", "success")
        return redirect(url_for("settings"))
    return render_template("settings.html")


# ==========================================
# 📌 NEW BOOKMARKS & ADMIN FEATURES
# ==========================================

@app.route('/bookmarks', methods=['GET', 'POST'])
def bookmarks():
    user = session.get('user')
    if not user:
        return redirect('/login')
        
    # If the user submits the form to save a link
    if request.method == 'POST':
        title = request.form.get('title')
        url = request.form.get('url')
        
        if title and url:
            new_link = Bookmark(user_email=user, title=title, url=url)
            db.session.add(new_link)
            db.session.commit()
            flash("Resource saved successfully!", "success")
            
        return redirect('/bookmarks')
        
    # Fetch ONLY this specific user's saved links from the database
    saved_links = Bookmark.query.filter_by(user_email=user).order_by(Bookmark.id.desc()).all()
    
    return render_template('bookmarks.html', links=saved_links)

@app.route('/delete_bookmark/<int:bookmark_id>', methods=['POST'])
def delete_bookmark(bookmark_id):
    user = session.get('user')
    bookmark = Bookmark.query.get(bookmark_id)
    
    # Security check: ensure the bookmark belongs to the logged-in user
    if bookmark and bookmark.user_email == user:
        db.session.delete(bookmark)
        db.session.commit()
        flash("Bookmark removed.", "info")
        
    return redirect('/bookmarks')

@app.route('/admin')
def admin_panel():
    user = session.get('user')
    
    if not user:
        flash("Access Denied: Admin privileges required.", "danger")
        return redirect('/')
        
    if isinstance(user, str) and user != 'admin@careercompass.com':
        flash("Access Denied: Admin privileges required.", "danger")
        return redirect('/')
    elif isinstance(user, dict) and user.get('email') != 'admin@careercompass.com':
        flash("Access Denied: Admin privileges required.", "danger")
        return redirect('/')
    
    platform_stats = {
        "total_users": 24,
        "active_jobs": 156,
        "resumes_parsed": 89
    }
    
    recent_users = [
        {"name": "Admin User", "email": "admin@careercompass.com", "status": "Active"},
        {"name": "Sarah Smith", "email": "sarah@university.edu", "status": "Active"},
        {"name": "Demo Student", "email": "student@gmail.com", "status": "Active"}
    ]

    return render_template('admin.html', stats=platform_stats, users=recent_users)

if __name__ == "__main__":
    app.run(debug=True)