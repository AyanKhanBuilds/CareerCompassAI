# CareerCompassAI

An AI-powered career readiness and guidance web application designed to help students and job seekers optimize their resumes, identify skill gaps, and prepare for technical interviews.

> **Live Demo:** [Coming Soon / Add your Render URL here]

## Key Features
- **AI Resume Analyzer:** Extracts text from PDF resumes and uses the Google Gemini API to generate an ATS score, detected role, strengths, missing keywords, and improvement tips.
- **Personalized Career Roadmaps:** Dynamically adapts learning paths based on the user's target role (AI Engineer, Frontend, Cloud, Data Analyst, etc.).
- **Skill Gap Analyzer:** Compares current user skills against industry requirements to highlight missing skills, suggested projects, and certifications.
- **Mock Interview Engine:** Provides randomized, role-specific technical and behavioral interview questions.
- **Job Listings:** Allows users to search and filter relevant job openings with direct application links.
- **User Profile & Dashboard:** Persistent user authentication and profile management to save education, projects, certifications, and resumes.

## Tech Stack
- **Frontend:** HTML5, CSS3, Tailwind CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** SQLite
- **AI Integration:** Google Gemini API
- **Deployment:** Render (Gunicorn)

## Local Setup

1. **Clone the repository**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/CareerCompassAI.git](https://github.com/YOUR_USERNAME/CareerCompassAI.git)
   cd CareerCompassAI