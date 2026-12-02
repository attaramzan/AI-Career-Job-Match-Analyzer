
import re
from functools import lru_cache

from dataset_loader import get_esco_skill_aliases


# Existing project skills
SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "C++",
    "SQL",
    "HTML",
    "CSS",
    "React",
    "Flask",
    "Django",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Natural Language Processing",
    "Data Analysis",
    "Data Science",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Excel",
    "Power BI",
    "Tableau",
    "Statistics",
    "Data Visualization",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Communication",
    "Problem Solving",
    "Teamwork",
    "Project Management"
]


# Exclude unrelated general terms detected in evaluation
EXCLUDED_SKILLS = {
    "read books",
    "football"
}


@lru_cache(maxsize=1)
def load_skill_dictionary():
    """
    Combine project skills with ESCO skills and aliases.
    Exclude unrelated terms.
    """

    skill_dictionary = {}

    # Add existing project skills
    for skill in SKILLS:
        skill_dictionary[skill.lower()] = skill

    # Load ESCO skills and alternative labels
    esco_aliases = get_esco_skill_aliases()

    for alias, preferred_label in esco_aliases.items():

        alias = alias.strip().lower()
        preferred_label = preferred_label.strip()

        # Skip excluded skills and their alternative labels
        if preferred_label.lower() in EXCLUDED_SKILLS:
            continue

        if alias in EXCLUDED_SKILLS:
            continue

        if alias and alias not in skill_dictionary:
            skill_dictionary[alias] = preferred_label

    return skill_dictionary


@lru_cache(maxsize=1)
def get_skill_pattern():
    """
    Create one optimized regex pattern for known skills.
    """

    skill_dictionary = load_skill_dictionary()

    aliases = sorted(
        skill_dictionary.keys(),
        key=len,
        reverse=True
    )

    escaped_aliases = [
        re.escape(alias)
        for alias in aliases
    ]

    combined_pattern = (
        r"(?<!\w)(?:"
        + "|".join(escaped_aliases)
        + r")(?!\w)"
    )

    return re.compile(
        combined_pattern,
        re.IGNORECASE
    )


def extract_skills(text):
    """
    Extract project and ESCO skills from text.
    """

    if not text:
        return []

    skill_dictionary = load_skill_dictionary()
    pattern = get_skill_pattern()

    found_skills = set()

    for match in pattern.finditer(text):

        matched_alias = match.group(0).lower()

        preferred_label = skill_dictionary.get(
            matched_alias
        )

        if preferred_label:
            found_skills.add(preferred_label)

    return sorted(
        found_skills,
        key=str.lower
    )


def compare_skills(resume_text, job_text):
    """
    Compare resume skills with job description skills.
    """

    resume_skills = set(
        extract_skills(resume_text)
    )

    job_skills = set(
        extract_skills(job_text)
    )

    matching_skills = sorted(
        resume_skills & job_skills,
        key=str.lower
    )

    missing_skills = sorted(
        job_skills - resume_skills,
        key=str.lower
    )

    return {
        "resume_skills": sorted(
            resume_skills,
            key=str.lower
        ),
        "job_skills": sorted(
            job_skills,
            key=str.lower
        ),
        "matching_skills": matching_skills,
        "missing_skills": missing_skills
    }
