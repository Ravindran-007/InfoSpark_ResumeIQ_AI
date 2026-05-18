def analyze_resume(resume_text, skills):

    score = 0
    suggestions = []

    resume_text_lower = resume_text.lower()

    # Email
    if "@" in resume_text:
        score += 10
    else:
        suggestions.append("Add professional email address")

    # Skills
    if len(skills) >= 5:
        score += 20
    else:
        suggestions.append("Add more technical skills")

    # Projects
    if "project" in resume_text_lower:
        score += 15
    else:
        suggestions.append("Include project section")

    # Experience
    if "experience" in resume_text_lower:
        score += 20
    else:
        suggestions.append("Add experience section")

    # Certifications
    if "certification" in resume_text_lower:
        score += 10
    else:
        suggestions.append("Add certifications")

    # GitHub
    if "github" in resume_text_lower:
        score += 10
    else:
        suggestions.append("Add GitHub profile")

    # LinkedIn
    if "linkedin" in resume_text_lower:
        score += 10
    else:
        suggestions.append("Add LinkedIn profile")

    # Resume Length
    word_count = len(resume_text.split())

    if word_count > 300:
        score += 5
    else:
        suggestions.append("Resume content is too short")

    return score, suggestions