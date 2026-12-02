
import os
import sqlite3
import json
from datetime import datetime


DATABASE_FOLDER = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "database")
)

DATABASE_PATH = os.path.join(
    DATABASE_FOLDER, "career_match.db"
)


def get_connection():
    os.makedirs(DATABASE_FOLDER, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_description TEXT NOT NULL,
            match_score REAL,
            skill_match_score REAL,
            text_similarity_score REAL,
            matching_skills TEXT,
            missing_skills TEXT,
            resume_skills TEXT,
            recommendations TEXT,
            ranked_jobs TEXT,
            career_roadmap TEXT,
            created_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(job_description, result):
    connection = get_connection()

    connection.execute("""
        INSERT INTO analysis_history (
            job_description,
            match_score,
            skill_match_score,
            text_similarity_score,
            matching_skills,
            missing_skills,
            resume_skills,
            recommendations,
            ranked_jobs,
            career_roadmap,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        job_description,
        result.get("match_score", 0),
        result.get("skill_match_score", 0),
        result.get("text_similarity_score", 0),
        json.dumps(result.get("matching_skills", [])),
        json.dumps(result.get("missing_skills", [])),
        json.dumps(result.get("resume_skills", [])),
        json.dumps(result.get("recommendations", [])),
        json.dumps(result.get("ranked_jobs", [])),
        json.dumps(result.get("career_roadmap", [])),
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    connection.commit()
    connection.close()


def get_all_analyses():
    connection = get_connection()

    records = connection.execute("""
        SELECT
            id,
            job_description,
            match_score,
            skill_match_score,
            text_similarity_score,
            created_at
        FROM analysis_history
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(record) for record in records]


def get_analysis_by_id(analysis_id):
    connection = get_connection()

    record = connection.execute("""
        SELECT *
        FROM analysis_history
        WHERE id = ?
    """, (analysis_id,)).fetchone()

    connection.close()

    if record is None:
        return None

    analysis = dict(record)

    json_fields = [
        "matching_skills",
        "missing_skills",
        "resume_skills",
        "recommendations",
        "ranked_jobs",
        "career_roadmap"
    ]

    for field in json_fields:
        analysis[field] = json.loads(
            analysis[field] or "[]"
        )

    return analysis
