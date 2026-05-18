def calculate_ats_score(resume_skills, job_description):

    job_description = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in resume_skills:

        if skill.lower() in job_description:
            matched_skills.append(skill)

    # Important industry skills
    important_skills = [
        "python",
        "java",
        "sql",
        "react",
        "aws",
        "docker",
        "machine learning",
        "flask",
        "django",
        "git"
    ]

    for skill in important_skills:

        if skill.lower() in job_description and skill not in matched_skills:
            missing_skills.append(skill)

    # ATS score calculation
    if len(important_skills) > 0:
        score = int((len(matched_skills) / len(important_skills)) * 100)
    else:
        score = 0

    return score, matched_skills, missing_skills