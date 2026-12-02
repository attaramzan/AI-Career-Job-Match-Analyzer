
from skill_extractor import compare_skills
from match_calculator import generate_match_result


# Sample Job Database
JOB_DATABASE = [

    {
        "title": "Python Developer",
        "company": "Tech Solutions",
        "description": """
        Python Flask Django SQL Git GitHub
        Problem Solving Communication
        """
    },

    {
        "title": "Data Analyst",
        "company": "Data Insights",
        "description": """
        Python SQL Excel Power BI Tableau
        Pandas NumPy Data Analysis Statistics
        """
    },

    {
        "title": "AI Engineer",
        "company": "AI Innovations",
        "description": """
        Python Artificial Intelligence
        Machine Learning Deep Learning
        TensorFlow PyTorch Scikit-learn
        Natural Language Processing NumPy Pandas
        """
    },

    {
        "title": "Web Developer",
        "company": "Web Creators",
        "description": """
        HTML CSS JavaScript React
        Python Flask Django Git GitHub
        """
    },

    {
        "title": "Machine Learning Engineer",
        "company": "Smart Systems",
        "description": """
        Python Machine Learning Deep Learning
        Scikit-learn TensorFlow PyTorch
        Pandas NumPy SQL Data Science
        """
    }

]


def rank_jobs(resume_text):

    ranked_jobs = []

    for job in JOB_DATABASE:

        skill_data = compare_skills(
            resume_text,
            job["description"]
        )

        result = generate_match_result(
            skill_data,
            resume_text,
            job["description"]
        )

        ranked_jobs.append({
            "title": job["title"],
            "company": job["company"],
            "match_score": result["match_score"],
            "matching_skills": result["matching_skills"],
            "missing_skills": result["missing_skills"]
        })

    ranked_jobs.sort(
        key=lambda job: job["match_score"],
        reverse=True
    )

    return ranked_jobs
