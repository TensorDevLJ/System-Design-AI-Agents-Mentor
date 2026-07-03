"""Agent registry - initializes and wires all agents to the coordinator."""

from agents.coordinator import CoordinatorAgent
from agents.roadmap_agent import RoadmapAgent
from agents.tutor_agent import TutorAgent
from agents.visualization_agent import VisualizationAgent
from agents.quiz_agent import QuizAgent
from agents.interview_agent import InterviewAgent
from agents.progress_agent import ProgressAgent
from agents.motivation_agent import MotivationAgent
from agents.resource_agent import ResourceAgent
from agents.report_agent import ReportAgent
from agents.email_agent import EmailAgent
from agents.search_agent import SearchAgent
from agents.evaluation_agent import EvaluationAgent
from agents.planner_agent import PlannerAgent
from agents.revision_agent import RevisionAgent


def create_coordinator() -> CoordinatorAgent:
    """Create and wire up the coordinator with all specialized agents."""
    coordinator = CoordinatorAgent()

    agents = [
        RoadmapAgent(),
        TutorAgent(),
        VisualizationAgent(),
        QuizAgent(),
        InterviewAgent(),
        ProgressAgent(),
        MotivationAgent(),
        ResourceAgent(),
        ReportAgent(),
        EmailAgent(),
        SearchAgent(),
        EvaluationAgent(),
        PlannerAgent(),
        RevisionAgent(),
    ]

    for agent in agents:
        coordinator.register_agent(agent)

    return coordinator


# Singleton coordinator instance
coordinator = create_coordinator()
