"""Email Agent - sends reports via email."""

from config.constants import AgentType, TaskType
from agents.base import AgentRequest, AgentResponse, BaseAgent
from emails.email_service import EmailService


class EmailAgent(BaseAgent):
    agent_type = AgentType.EMAIL
    task_type = TaskType.REPORT

    async def process(self, request: AgentRequest) -> AgentResponse:
        email = request.payload.get("email", "")
        report_data = request.payload.get("report_data", {})
        pdf_path = request.payload.get("pdf_path", "")

        if not email:
            return self.error_response("Email address is required")

        try:
            email_service = EmailService()
            success = await email_service.send_report(
                to_email=email,
                report_data=report_data,
                pdf_path=pdf_path,
            )
            if success:
                return self.success_response(
                    data={"email": email, "sent": True},
                    message=f"Report sent to {email}!",
                )
            return self.error_response("Failed to send email. Check SMTP configuration.")
        except Exception as e:
            return self.error_response(str(e))
