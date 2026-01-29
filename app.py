from flask import Flask, render_template, request
import PyPDF2
import re

app = Flask(__name__)

REQUIRED_SECTIONS = ["education", "skills", "projects", "experience", "certification"]
SKILLS = ["python", "java", "html", "css", "javascript", "mysql", "flask", "c++"]

def extract_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text.lower()

def analyze_resume(text):
    sections_found = []
    for section in REQUIRED_SECTIONS:
        if section in text:
            sections_found.append(section)

    skills_found = []
    for skill in SKILLS:
        if skill in text:
            skills_found.append(skill)

    section_score = (len(sections_found) / len(REQUIRED_SECTIONS)) * 40
    skill_score = (len(skills_found) / len(SKILLS)) * 40
    format_score = 20 if len(text) > 500 else 10

    total_score = int(section_score + skill_score + format_score)

    suggestions = []
    if "projects" not in sections_found:
        suggestions.append("Add a Projects section to showcase your work.")
    if len(skills_found) < 4:
        suggestions.append("Add more technical skills relevant to your field.")
    if "experience" not in sections_found:
        suggestions.append("Include internships or training details.")

    return total_score, sections_found, skills_found, suggestions

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        pdf = request.files["resume"]
        text = extract_text(pdf)
        score, sections, skills, suggestions = analyze_resume(text)

        return render_template(
            "result.html",
            score=score,
            sections=sections,
            skills=skills,
            suggestions=suggestions
        )
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)