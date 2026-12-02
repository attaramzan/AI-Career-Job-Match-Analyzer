
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_skill_score(resume_skills, job_skills):

    if not job_skills:
        return 0

    resume_set = set(resume_skills)
    job_set = set(job_skills)

    matching_skills = resume_set.intersection(job_set)

    score = (len(matching_skills) / len(job_set)) * 100

    return round(score, 2)


def calculate_text_similarity(resume_text, job_text):

    if not resume_text.strip() or not job_text.strip():
        return 0

    try:
        documents = [resume_text, job_text]

        vectorizer = TfidfVectorizer(stop_words="english")

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        return round(similarity * 100, 2)

    except ValueError:
        return 0


def generate_match_result(
    skill_data,
    resume_text="",
    job_text=""
):

    skill_score = calculate_skill_score(
        skill_data["resume_skills"],
        skill_data["job_skills"]
    )

    text_score = calculate_text_similarity(
        resume_text,
        job_text
    )

    if resume_text.strip() and job_text.strip():
        final_score = (skill_score * 0.7) + (text_score * 0.3)
    else:
        final_score = skill_score

    return {
        "match_score": round(final_score, 2),
        "skill_match_score": skill_score,
        "text_similarity_score": text_score,
        "matching_skills": skill_data["matching_skills"],
        "missing_skills": skill_data["missing_skills"],
        "resume_skills": skill_data["resume_skills"],
        "job_skills": skill_data["job_skills"]
    }
