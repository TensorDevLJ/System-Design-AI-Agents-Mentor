"""API route definitions."""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session

from database.connection import get_db
from database.repositories.user_repository import UserRepository
from database.repositories.roadmap_repository import RoadmapRepository
from agents import coordinator
from services.learning_service import LearningService
from reports.report_generator import ReportGenerator
from models.model_manager import model_manager

router = APIRouter()
learning_service = LearningService()
report_generator = ReportGenerator()


# --- Request/Response Models ---

class UserCreate(BaseModel):
    username: str
    email: Optional[str] = None
    experience_level: str = "beginner"
    programming_language: str = "python"
    learning_goal: str = "system design interview"
    interview_target: str = "FAANG"
    daily_learning_time: int = 60


class RoadmapRequest(BaseModel):
    experience: str = "beginner"
    programming_language: str = "python"
    learning_goal: str = "system design interview"
    interview_target: str = "FAANG"
    daily_learning_time: int = 60


class AgentRequest(BaseModel):
    action: str
    user_id: int
    payload: dict = {}
    preferred_model: Optional[str] = None


class TopicRequest(BaseModel):
    topic: str
    difficulty: str = "beginner"


class TutorQuestionRequest(BaseModel):
    topic: str
    question: str
    difficulty: str = "beginner"


class QuizRequest(BaseModel):
    topic: str
    quiz_type: str = "mcq"
    num_questions: int = 5
    difficulty: str = "intermediate"


class SearchRequest(BaseModel):
    query: str


class EmailRequest(BaseModel):
    email: str
    user_id: int


# --- User Routes ---

@router.post("/users")
async def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    existing = repo.get_by_username(user_data.username)
    if existing:
        return {"user_id": existing.id, "username": existing.username}
    user = repo.create(**user_data.model_dump())
    return {"user_id": user.id, "username": user.username}


@router.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    repo = UserRepository(db)
    user = repo.get_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {
        "id": user.id,
        "username": user.username,
        "xp": user.xp,
        "level": user.level,
        "daily_streak": user.daily_streak,
    }


# --- Dashboard ---

@router.get("/dashboard/{user_id}")
async def get_dashboard(user_id: int):
    data = await learning_service.get_dashboard_data(user_id)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data


# --- Roadmap ---

@router.post("/roadmap/{user_id}")
async def generate_roadmap(user_id: int, request: RoadmapRequest):
    result = await learning_service.generate_roadmap(user_id, request.model_dump())
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.get("/roadmap/{user_id}")
async def get_roadmap(user_id: int, db: Session = Depends(get_db)):
    repo = RoadmapRepository(db)
    roadmap = repo.get_active_roadmap(user_id)
    if not roadmap:
        raise HTTPException(status_code=404, detail="No active roadmap")
    topics = repo.get_topics(roadmap.id)
    return {
        "id": roadmap.id,
        "title": roadmap.title,
        "weeks": roadmap.weeks,
        "topics": [{"name": t.name, "slug": t.slug, "status": t.status, "week": t.week_number} for t in topics],
    }


# --- Topics ---

@router.get("/topics/{slug}")
async def get_topic(slug: str):
    return await learning_service.get_topic_content_async(slug)


@router.post("/topics/{user_id}/explain")
async def explain_topic(user_id: int, request: TopicRequest):
    result = await learning_service.explain_topic(user_id, request.topic, request.difficulty)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


@router.post("/topics/{user_id}/ask")
async def ask_tutor(user_id: int, request: TutorQuestionRequest):
    response = await coordinator.route(
        action="ask_tutor",
        user_id=user_id,
        payload=request.model_dump(),
    )
    if not response.success:
        raise HTTPException(status_code=400, detail=response.error)
    return response.data


@router.post("/topics/{user_id}/complete")
async def complete_topic(user_id: int, topic_id: int):
    result = await learning_service.complete_topic(user_id, topic_id)
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    return result


# --- Agent Routes ---

@router.post("/agent")
async def invoke_agent(request: AgentRequest):
    response = await coordinator.route(
        action=request.action,
        user_id=request.user_id,
        payload=request.payload,
        preferred_model=request.preferred_model,
    )
    return {
        "success": response.success,
        "agent": response.agent_type,
        "data": response.data,
        "message": response.message,
        "error": response.error,
    }


# --- Quiz ---

@router.post("/quiz/{user_id}")
async def generate_quiz(user_id: int, request: QuizRequest):
    response = await coordinator.route(
        action="generate_quiz",
        user_id=user_id,
        payload=request.model_dump(),
    )
    return {"success": response.success, "data": response.data, "error": response.error}


# --- Search ---

@router.post("/search")
async def search(request: SearchRequest):
    response = await coordinator.route(
        action="search",
        user_id=0,
        payload={"query": request.query},
    )
    return {"success": response.success, "data": response.data}


# --- Reports ---

@router.post("/reports/{user_id}")
async def generate_report(user_id: int, format: str = "pdf"):
    response = await coordinator.route(action="generate_report", user_id=user_id)
    if not response.success:
        raise HTTPException(status_code=400, detail=response.error)

    generators = {
        "pdf": report_generator.generate_pdf,
        "markdown": report_generator.generate_markdown,
        "docx": report_generator.generate_docx,
        "json": report_generator.generate_json,
    }
    gen_func = generators.get(format, report_generator.generate_pdf)
    filepath = gen_func(response.data)
    return {"filepath": filepath, "data": response.data}


# --- Email ---

@router.post("/email")
async def send_report_email(request: EmailRequest):
    report_response = await coordinator.route(action="generate_report", user_id=request.user_id)
    if not report_response.success:
        raise HTTPException(status_code=400, detail=report_response.error)

    pdf_path = report_generator.generate_pdf(report_response.data)
    email_response = await coordinator.route(
        action="send_email",
        user_id=request.user_id,
        payload={"email": request.email, "report_data": report_response.data, "pdf_path": pdf_path},
    )
    return {"success": email_response.success, "message": email_response.message}


# --- Models ---

@router.get("/models")
async def list_models():
    return {"available_providers": model_manager.get_available_providers()}
