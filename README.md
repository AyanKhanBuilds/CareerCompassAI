<div align="center">

# 🧭 CareerCompassAI

**An AI-Powered Career Readiness, ATS Resume Optimization & Skill-Gap Intelligence Platform**

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-AI%20Engine-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-UI-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)](https://tailwindcss.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

[Live Demo (Coming Soon)](#) • [Report Bug](https://github.com/AyanKhanBuilds/CareerCompassAI/issues) • [Request Feature](https://github.com/AyanKhanBuilds/CareerCompassAI/issues)

</div>

---

## 📌 Overview

**CareerCompassAI** bridges the gap between academic preparation and industry hiring standards. Instead of offering generic career advice, the platform parses real user resumes, benchmarks existing skills against target job roles, and uses **Google Gemini AI** to deliver actionable ATS scores, tailored learning roadmaps, and role-specific interview preparation.

### 🎯 Problems Solved
* **Opaque ATS Rejections:** Evaluates resumes against industry keywords and provides a structured ATS compatibility score with concrete fixes.
* **One-Size-Fits-All Roadmaps:** Dynamically adapts career paths (AI Engineer, Cloud Engineer, Data Analyst, Frontend Developer) based on a user's existing skill baseline.
* **Unstructured Interview Prep:** Replaces static Q&A lists with a randomized, role-filtered technical and behavioral mock interview engine.

---

## ✨ Core Modules

| Module | Functionality |
| :--- | :--- |
| **📄 AI Resume Analyzer** | Extracts text from uploaded PDFs and runs LLM analysis to detect target roles, technical/soft skills, missing keywords, ATS score (`0–100`), and recommended certifications. |
| **🗺️ Personalized Roadmap** | Generates step-by-step career milestones tailored to the selected domain, automatically tracking skills the user already possesses. |
| **📊 Skill Gap Engine** | Performs comparative analysis between a user's profile skills and industry role requirements to recommend targeted projects and topics. |
| **🎙️ Mock Interview Simulator** | Serves randomized, domain-specific interview questions across multiple technical tracks to simulate real screening rounds. |
| **💼 Smart Job Board** | Searchable and filterable job listings by role and location with direct external application links. |
| **👤 Persistent User Profile** | Full authentication and dashboard management to store education, projects, certifications, and uploaded resumes. |

---

## 🏗️ Project Architecture

Built using a clean, modular Flask architecture separating routing, business logic, AI services, and database models:

```text
CareerCompassAI/
├── app.py                  # Application entry point & Flask configuration
├── requirements.txt        # Production dependencies (Flask, Gunicorn, Gemini SDK)
├── routes/                 # Modular HTTP route handlers (Auth, Profile, Analyzer, Jobs)
├── services/               # Core business logic, PDF parsing & Gemini AI integration
├── models/                 # SQLite database schemas (Users, Profiles, Roadmaps)
├── data/                   # Structured question banks & role-skill mappings
├── templates/              # Jinja2 HTML views
├── static/                 # Stylesheets, client-side JS modules & UI assets
└── instance/               # Local SQLite database instance
```

---

## 🚀 Getting Started

### Prerequisites
* Python `3.10` or higher
* A free **Google Gemini API Key** from [Google AI Studio](https://aistudio.google.com/)

### Local Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/AyanKhanBuilds/CareerCompassAI.git
   cd CareerCompassAI
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv

   # Windows
   .venv\Scripts\activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**  
   Create a `.env` file in the root directory and add your keys:
   ```env
   SECRET_KEY=your_flask_secret_key
   GEMINI_API_KEY=your_google_gemini_api_key
   ```

5. **Run the server**
   ```bash
   python app.py
   ```
   Navigate to `[http://127.0.0.1:5000](http://127.0.0.1:5000)` in your browser.

---

## 🛣️ Roadmap

- [x] Modular Flask backend & SQLite database integration
- [x] AI-powered PDF resume parsing and ATS scoring via Gemini API
- [x] Role-adaptive learning roadmaps & skill gap detection
- [x] Randomized mock interview question bank
- [ ] Live external Job API integration (JSearch / Adzuna)
- [ ] Cloud deployment on Render with persistent storage

---

## 👨‍💻 Author

**Ayan Khan**  

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ayan-khan-41b849375/))


---

<div align="center">
  <sub>If you found this project helpful, consider giving it a ⭐ on GitHub!</sub>
</div>
