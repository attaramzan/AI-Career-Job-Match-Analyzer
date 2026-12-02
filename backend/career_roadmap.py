
def generate_career_roadmap(missing_skills):

    roadmap = []

    priority_skills = [
        "Python",
        "SQL",
        "Statistics",
        "Data Analysis",
        "Pandas",
        "NumPy",
        "Machine Learning",
        "Scikit-learn",
        "Deep Learning",
        "TensorFlow",
        "PyTorch",
        "Natural Language Processing",
        "Artificial Intelligence",
        "Git",
        "GitHub",
        "Docker",
        "AWS"
    ]

    skill_stages = {
        "Beginner": [
            "Python",
            "SQL",
            "Statistics",
            "Git",
            "GitHub"
        ],
        "Intermediate": [
            "Data Analysis",
            "Pandas",
            "NumPy",
            "Machine Learning",
            "Scikit-learn"
        ],
        "Advanced": [
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "Natural Language Processing",
            "Artificial Intelligence",
            "Docker",
            "AWS"
        ]
    }

    for stage, skills in skill_stages.items():

        stage_missing = [
            skill for skill in priority_skills
            if skill in missing_skills and skill in skills
        ]

        if stage_missing:

            roadmap.append({
                "stage": stage,
                "duration": (
                    "2–4 Weeks" if stage == "Beginner"
                    else "4–6 Weeks" if stage == "Intermediate"
                    else "6–8 Weeks"
                ),
                "skills": stage_missing,
                "goal": (
                    "Build strong programming foundations."
                    if stage == "Beginner"
                    else "Develop practical data analysis and machine learning skills."
                    if stage == "Intermediate"
                    else "Learn advanced AI technologies and deployment."
                )
            })

    return roadmap
