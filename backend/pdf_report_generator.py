
import os
from uuid import uuid4

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(result):

    reports_folder = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "reports")
    )

    os.makedirs(reports_folder, exist_ok=True)

    filename = f"career_report_{uuid4().hex[:8]}.pdf"
    file_path = os.path.join(reports_folder, filename)

    document = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=0.6 * inch,
        leftMargin=0.6 * inch,
        topMargin=0.6 * inch,
        bottomMargin=0.6 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#2563eb"),
        fontSize=22,
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#1e40af"),
        spaceBefore=14,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    story.append(
        Paragraph("CareerMatch AI", title_style)
    )

    story.append(
        Paragraph("Career Analysis Report", styles["Heading2"])
    )

    story.append(Spacer(1, 15))

    # Match Scores

    story.append(
        Paragraph("Job Match Summary", heading_style)
    )

    score_data = [
        ["Metric", "Score"],
        ["Overall Match", f"{result['match_score']}%"],
        ["Skill Match", f"{result['skill_match_score']}%"],
        ["Text Similarity", f"{result['text_similarity_score']}%"]
    ]

    score_table = Table(
        score_data,
        colWidths=[3.5 * inch, 2 * inch]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    story.append(score_table)

    # Skills

    sections = [
        ("Matching Skills", result.get("matching_skills", [])),
        ("Missing Skills", result.get("missing_skills", [])),
        ("All Resume Skills", result.get("resume_skills", []))
    ]

    for heading, skills in sections:

        story.append(
            Paragraph(heading, heading_style)
        )

        skill_text = ", ".join(skills) if skills else "None"

        story.append(
            Paragraph(skill_text, normal_style)
        )

    # Recommendations

    story.append(
        Paragraph("Career Learning Recommendations", heading_style)
    )

    for item in result.get("recommendations", []):

        story.append(
            Paragraph(
                f"<b>{item['skill']}</b><br/>"
                f"Course: {item['course']}<br/>"
                f"Platform: {item['platform']}<br/>"
                f"Action: {item['action']}",
                normal_style
            )
        )

        story.append(Spacer(1, 8))

    # Ranked Jobs

    story.append(
        Paragraph("Top Job Matches", heading_style)
    )

    for index, job in enumerate(
        result.get("ranked_jobs", []), start=1
    ):

        story.append(
            Paragraph(
                f"<b>{index}. {job['title']}</b><br/>"
                f"Company: {job['company']}<br/>"
                f"Match Score: {job['match_score']}%<br/>"
                f"Matching Skills: {', '.join(job['matching_skills']) or 'None'}",
                normal_style
            )
        )

        story.append(Spacer(1, 8))

    # Career Roadmap

    story.append(
        Paragraph("Career Roadmap", heading_style)
    )

    for stage in result.get("career_roadmap", []):

        story.append(
            Paragraph(
                f"<b>{stage['stage']} Level</b><br/>"
                f"Duration: {stage['duration']}<br/>"
                f"Goal: {stage['goal']}<br/>"
                f"Skills: {', '.join(stage['skills'])}",
                normal_style
            )
        )

        story.append(Spacer(1, 8))

    document.build(story)

    return filename
