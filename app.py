from flask import Flask, render_template, request
import os
import pdfplumber

from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from resume_analyzer import analyze_resume

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# -------------------------------
# Extract Resume Text From PDF
# -------------------------------

def extract_resume_text(pdf_path):

    text = ""

    with pdfplumber.open(pdf_path) as pdf:

        for page in pdf.pages:

            extracted_text = page.extract_text()

            if extracted_text:
                text += extracted_text + "\n"

    return text


# -------------------------------
# Home Route
# -------------------------------

@app.route("/")

def home():

    return render_template("index.html")


# -------------------------------
# Upload + Analyze Route
# -------------------------------

@app.route("/upload", methods=["POST"])

def upload_resume():

    if "resume" not in request.files:

        return "No resume uploaded"

    file = request.files["resume"]

    if file.filename == "":

        return "No selected file"

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(filepath)

    # Extract text from resume

    resume_text = extract_resume_text(filepath)

    # Extract skills

    all_skills = extract_skills(resume_text)

    # General Resume Analysis

    general_score, suggestions = analyze_resume(
        resume_text,
        all_skills
    )

    # Job Description Analysis

    job_description = request.form.get("job_description")

    ats_score = None
    matched_skills = []
    missing_skills = []

    if job_description and job_description.strip() != "":

        ats_score, matched_skills, missing_skills = calculate_ats_score(
            all_skills,
            job_description
        )

    return render_template(

        "index.html",

        general_score=general_score,

        suggestions=suggestions,

        ats_score=ats_score,

        matched_skills=matched_skills,

        missing_skills=missing_skills,

        all_skills=all_skills
    )


# -------------------------------
# Run Flask App
# -------------------------------

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port
    )