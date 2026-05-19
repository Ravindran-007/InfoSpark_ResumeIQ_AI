from role_mapper import extract_job_skills


def calculate_ats_score(resume_skills, job_description):

    if not job_description:
        return None, [], []

    job_skills = extract_job_skills(job_description)

    matched_skills = list(
        set(resume_skills).intersection(set(job_skills))
    )

    missing_skills = list(
        set(job_skills).difference(set(resume_skills))
    )

    if len(job_skills) == 0:
        ats_score = 0
    else:
        ats_score = int(
            (len(matched_skills) / len(job_skills)) * 100
        )

    return ats_score, matched_skills, missing_skills