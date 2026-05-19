ROLE_SKILLS = {

    "ai engineer": [
        "python",
        "machine learning",
        "deep learning",
        "tensorflow",
        "pytorch",
        "nlp",
        "flask",
        "sql",
        "git",
        "opencv"
    ],

    "data scientist": [
        "python",
        "machine learning",
        "data analysis",
        "pandas",
        "numpy",
        "sql",
        "statistics",
        "visualization"
    ],

    "frontend developer": [
        "html",
        "css",
        "javascript",
        "react",
        "tailwind",
        "ui/ux"
    ],

    "backend developer": [
        "python",
        "flask",
        "django",
        "api",
        "sql",
        "mongodb",
        "git"
    ],

    "cybersecurity analyst": [
        "network security",
        "wireshark",
        "burp suite",
        "penetration testing",
        "linux",
        "python"
    ]
}


def extract_job_skills(job_description):

    job_description = job_description.lower()

    detected_skills = []

    for role, skills in ROLE_SKILLS.items():

        if role in job_description:
            detected_skills.extend(skills)

    words = job_description.split()

    detected_skills.extend(words)

    return list(set(detected_skills))