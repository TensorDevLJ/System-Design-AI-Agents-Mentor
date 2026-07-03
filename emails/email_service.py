"""Email service for sending reports."""

import logging
from email.mime.application import MIMEApplication
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Optional

import aiosmtplib

from config.settings import settings

logger = logging.getLogger(__name__)


class EmailService:
    async def send_report(
        self,
        to_email: str,
        report_data: dict,
        pdf_path: Optional[str] = None,
    ) -> bool:
        if not settings.smtp_user or not settings.smtp_password:
            logger.warning("SMTP not configured. Email sending skipped.")
            return False

        msg = MIMEMultipart()
        msg["From"] = settings.smtp_from_email
        msg["To"] = to_email
        msg["Subject"] = "Your System Design Learning Report"

        user = report_data.get("user", {})
        stats = report_data.get("stats", {})
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; padding: 20px;">
            <h1>System Design AI Mentor - Learning Report</h1>
            <p>Hello {user.get('username', 'Learner')}!</p>
            <p>Here's your learning progress summary:</p>
            <ul>
                <li><strong>Level:</strong> {user.get('level', 1)}</li>
                <li><strong>XP:</strong> {user.get('xp', 0)}</li>
                <li><strong>Streak:</strong> {user.get('streak', 0)} days</li>
                <li><strong>Completion:</strong> {stats.get('completion_percentage', 0):.1f}%</li>
            </ul>
            <p>Keep up the great work!</p>
            <p><em>— System Design AI Mentor</em></p>
        </body>
        </html>
        """
        msg.attach(MIMEText(body, "html"))

        if pdf_path and Path(pdf_path).exists():
            with open(pdf_path, "rb") as f:
                attachment = MIMEApplication(f.read(), _subtype="pdf")
                attachment.add_header("Content-Disposition", "attachment", filename="learning_report.pdf")
                msg.attach(attachment)

        try:
            await aiosmtplib.send(
                msg,
                hostname=settings.smtp_host,
                port=settings.smtp_port,
                username=settings.smtp_user,
                password=settings.smtp_password,
                start_tls=True,
            )
            return True
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False
