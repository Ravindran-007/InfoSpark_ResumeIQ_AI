from flask import Flask, request, render_template
import os
import pdfplumber

from skill_extractor import extract_skills
from ats_score import calculate_ats_score
from resume_analyzer import analyze_resume

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_resume():

    if 'resume' not in request.files:
        return "No file uploaded"

    file = request.files['resume']

    if file.filename == '':
        return "No selected file"

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    extracted_text = ""

    with pdfplumber.open(filepath) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                extracted_text += text

    # Extract Skills
    skills = extract_skills(extracted_text)

    # General Resume Analysis
    general_score, suggestions = analyze_resume(
        extracted_text,
        skills
    )

    # Job Description
    job_description = request.form.get("job_description")

    # If Job Description Exists
    if job_description and job_description.strip() != "":

        ats_score, matched_skills, missing_skills = calculate_ats_score(
            skills,
            job_description
        )

    else:

        ats_score = None
        matched_skills = []
        missing_skills = []

    return render_template(

        'index.html',

        # General Analysis
        general_score=general_score,
        suggestions=suggestions,

        # JD Matching
        ats_score=ats_score,
        matched_skills=matched_skills,
        missing_skills=missing_skills,

        # Skills
        all_skills=skills
    )


if __name__ == '__main__':
    app.run(debug=True)