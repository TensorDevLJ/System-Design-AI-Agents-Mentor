"""Report generation service - PDF, DOCX, Markdown, PPT exports."""

import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from config.settings import settings


class ReportGenerator:
    def __init__(self):
        self.output_dir = settings.data_dir / "reports"
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def generate_pdf(self, report_data: dict, filename: Optional[str] = None) -> str:
        from fpdf import FPDF

        filename = filename or f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = self.output_dir / filename

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 24)
        pdf.cell(0, 20, "System Design Learning Report", align="C")
        pdf.ln(25)

        user = report_data.get("user", {})
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, f"Learner: {user.get('username', 'N/A')}")
        pdf.ln(8)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 8, f"Level: {user.get('level', 1)} | XP: {user.get('xp', 0)} | Streak: {user.get('streak', 0)} days")
        pdf.ln(15)

        stats = report_data.get("stats", {})
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 10, "Progress Summary")
        pdf.ln(8)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 8, f"Completion: {stats.get('completion_percentage', 0):.1f}%")
        pdf.ln(6)
        pdf.cell(0, 8, f"Completed Topics: {stats.get('completed', 0)} / {stats.get('total_topics', 0)}")
        pdf.ln(15)

        completed = report_data.get("completed_topics", [])
        if completed:
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Completed Topics")
            pdf.ln(8)
            pdf.set_font("Helvetica", size=11)
            for topic in completed[:20]:
                pdf.cell(0, 7, f"  - {topic}")
                pdf.ln(6)

        achievements = report_data.get("achievements", [])
        if achievements:
            pdf.ln(10)
            pdf.set_font("Helvetica", "B", 14)
            pdf.cell(0, 10, "Achievements")
            pdf.ln(8)
            pdf.set_font("Helvetica", size=11)
            for a in achievements[:10]:
                pdf.cell(0, 7, f"  - {a.get('name', '')}")
                pdf.ln(6)

        pdf.output(str(filepath))
        return str(filepath)

    def generate_markdown(self, report_data: dict, filename: Optional[str] = None) -> str:
        filename = filename or f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        filepath = self.output_dir / filename

        user = report_data.get("user", {})
        stats = report_data.get("stats", {})

        content = f"""# System Design Learning Report

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Learner Profile
- **Name:** {user.get('username', 'N/A')}
- **Level:** {user.get('level', 1)}
- **XP:** {user.get('xp', 0)}
- **Streak:** {user.get('streak', 0)} days

## Progress
- **Completion:** {stats.get('completion_percentage', 0):.1f}%
- **Completed:** {stats.get('completed', 0)} / {stats.get('total_topics', 0)} topics

## Completed Topics
"""
        for topic in report_data.get("completed_topics", []):
            content += f"- {topic}\n"

        content += "\n## Pending Topics\n"
        for topic in report_data.get("pending_topics", []):
            content += f"- {topic}\n"

        content += "\n## Achievements\n"
        for a in report_data.get("achievements", []):
            content += f"- **{a.get('name', '')}**: {a.get('description', '')}\n"

        filepath.write_text(content)
        return str(filepath)

    def generate_docx(self, report_data: dict, filename: Optional[str] = None) -> str:
        from docx import Document

        filename = filename or f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
        filepath = self.output_dir / filename

        doc = Document()
        doc.add_heading("System Design Learning Report", 0)

        user = report_data.get("user", {})
        doc.add_heading("Learner Profile", level=1)
        doc.add_paragraph(f"Name: {user.get('username', 'N/A')}")
        doc.add_paragraph(f"Level: {user.get('level', 1)} | XP: {user.get('xp', 0)}")

        stats = report_data.get("stats", {})
        doc.add_heading("Progress", level=1)
        doc.add_paragraph(f"Completion: {stats.get('completion_percentage', 0):.1f}%")

        doc.add_heading("Completed Topics", level=1)
        for topic in report_data.get("completed_topics", []):
            doc.add_paragraph(topic, style="List Bullet")

        doc.save(str(filepath))
        return str(filepath)

    def generate_json(self, report_data: dict, filename: Optional[str] = None) -> str:
        filename = filename or f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = self.output_dir / filename
        filepath.write_text(json.dumps(report_data, indent=2, default=str))
        return str(filepath)
