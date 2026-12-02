
import os
import sys
import uuid

# Add backend folder to Python import path
sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from flask import (
    Flask,
    render_template,
    request,
    send_from_directory
)

from werkzeug.utils import secure_filename

from pdf_processor import extract_text_from_pdf
from skill_extractor import compare_skills
from match_calculator import generate_match_result
from recommendation_engine import generate_recommendations
from job_ranker import rank_jobs
from career_roadmap import generate_career_roadmap
from pdf_report_generator import generate_pdf_report

from database import (
    init_db,
    save_analysis,
    get_all_analyses,
    get_analysis_by_id
)


app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

# Initialize SQLite Database
init_db()


# Upload and report folders
BASE_DIR = os.path.abspath(
    os.path.join(app.root_path, "..")
)

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "uploads"
)

REPORTS_FOLDER = os.path.join(
    BASE_DIR,
    "reports"
)

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORTS_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {"pdf"}


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# ANALYSIS HISTORY PAGE
@app.route("/history")
def history():

    analyses = get_all_analyses()

    return render_template(
        "history.html",
        analyses=analyses
    )


# VIEW OLD ANALYSIS DETAILS
@app.route("/history/<int:analysis_id>")
def view_analysis(analysis_id):

    analysis = get_analysis_by_id(analysis_id)

    if analysis is None:
        return "Analysis record not found.", 404

    # Generate PDF Report for Old Analysis
    analysis["report_filename"] = generate_pdf_report(analysis)

    return render_template(
        "result.html",
        result=analysis
    )


# ANALYZE RESUME
@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:
        return "Please upload your resume."

    resume = request.files["resume"]

    job_description = request.form.get(
        "job_description", ""
    ).strip()

    if resume.filename == "":
        return "Please select a PDF resume."

    if not allowed_file(resume.filename):
        return "Invalid file format. Please upload a PDF."

    if not job_description:
        return "Please enter a job description."

    original_name = secure_filename(resume.filename)
    unique_name = f"{uuid.uuid4().hex}_{original_name}"

    pdf_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_name
    )

    resume.save(pdf_path)

    try:

        # Extract Resume Text
        resume_text = extract_text_from_pdf(pdf_path)

        if not resume_text:
            return "No readable text found in this PDF."

        # Extract and Compare Skills
        skill_data = compare_skills(
            resume_text,
            job_description
        )

        # Calculate Job Match Score
        result = generate_match_result(
            skill_data,
            resume_text,
            job_description
        )

        # Generate Career Recommendations
        result["recommendations"] = generate_recommendations(
            result["missing_skills"]
        )

        # Rank Sample Jobs
        result["ranked_jobs"] = rank_jobs(resume_text)

        # Generate Career Roadmap
        result["career_roadmap"] = generate_career_roadmap(
            result["missing_skills"]
        )

        # Save Analysis in SQLite Database
        save_analysis(job_description, result)

        # Generate Downloadable PDF Report
        result["report_filename"] = generate_pdf_report(result)

        return render_template(
            "result.html",
            result=result
        )

    except Exception:
        app.logger.exception("Analysis failed")

        return (
            "An error occurred during analysis. "
            "Check the VS Code terminal."
        )

    finally:

        if os.path.exists(pdf_path):
            os.remove(pdf_path)


# DOWNLOAD PDF REPORT
@app.route("/download-report/<filename>")
def download_report(filename):

    if not filename.endswith(".pdf"):
        return "Invalid report file.", 404

    return send_from_directory(
        REPORTS_FOLDER,
        filename,
        as_attachment=True
    )


# FILE SIZE ERROR
@app.errorhandler(413)
def file_too_large(error):

    return (
        "File too large. Maximum PDF size is 10 MB.",
        413
    )


if __name__ == "__main__":

    app.run(debug=True)
