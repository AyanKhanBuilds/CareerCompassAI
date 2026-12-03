# services/resume_parser.py
import re
from PyPDF2 import PdfReader

def analyze_resume(file_object):
    """
    Extracts text from a PDF and calculates an ATS score using Regex word boundaries.
    """
    try:
        reader = PdfReader(file_object)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
            
        text = text.lower()
        
        # Dictionary mapping the skill name to its smart Regex pattern
        # \b ensures we only match whole words, not parts of other words
        skill_patterns = {
            "python": r"\bpython\b",
            "flask": r"\bflask\b",
            "html": r"\bhtml\b",
            "css": r"\bcss\b",
            "sql": r"\bsql\b",
            "javascript": r"\b(javascript|js|ecmascript)\b",
            "bootstrap": r"\bbootstrap\b"
        }
        
        found_skills = []
        missing_skills = []
        
        # re.search() scans the text using our Regex rules
        for skill_name, pattern in skill_patterns.items():
            if re.search(pattern, text):
                found_skills.append(skill_name)
            else:
                missing_skills.append(skill_name)
        
        match_percentage = int((len(found_skills) / len(skill_patterns)) * 100)
        
        return {
            "status": "Success",
            "score": match_percentage,
            "found_skills": found_skills,
            "missing_skills": missing_skills
        }

    except Exception as e:
        return {
            "status": "Error",
            "message": "Could not read the PDF. Please ensure it is a valid text-based PDF."
        }