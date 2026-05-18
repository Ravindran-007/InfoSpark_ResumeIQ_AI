skills_list = [
    "python",
    "java",
    "c",
    "c++",
    "flask",
    "django",
    "react",
    "sql",
    "mysql",
    "mongodb",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "opencv",
    "yolov8",
    "mediapipe",
    "streamlit",
    "aws",
    "docker",
    "git",
    "github",
    "data analytics",
    "nlp"
]


def extract_skills(resume_text):

    resume_text = resume_text.lower()

    detected_skills = []

    for skill in skills_list:
        if skill.lower() in resume_text:
            detected_skills.append(skill)

    return list(set(detected_skills))