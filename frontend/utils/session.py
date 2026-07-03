"""Session state and API helpers for the frontend."""

import streamlit as st
import httpx
from config.settings import settings

API_BASE = f"{settings.api_url.rstrip('/')}/api/v1"

PAGE_PATHS = {
    "landing": "app.py",
    "dashboard": "pages/dashboard.py",
    "onboarding": "pages/onboarding.py",
    "search": "pages/search.py",
    "profile": "pages/profile.py",
    "topic": "pages/topic.py",
}


def init_session_state():
    """Initialize Streamlit session state."""
    defaults = {
        "user_id": None,
        "username": None,
        "page": "landing",
        "current_topic": None,
        "theme": "dark",
        "roadmap_generated": False,
        "quiz_data": None,
        "quiz_questions": None,
        "quiz_submitted": False,
        "quiz_topic": None,
        "tutor_messages": [],
        "interview_data": None,
        "celebration": None,
        "search_query": None,
        "sidebar_collapsed": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def api_get(endpoint: str) -> dict:
    """Make GET request to backend API."""
    try:
        response = httpx.get(f"{API_BASE}{endpoint}", timeout=30)
        if response.status_code == 200:
            return response.json()
        return {"error": f"API error: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def api_post(endpoint: str, data: dict = None) -> dict:
    """Make POST request to backend API."""
    try:
        response = httpx.post(f"{API_BASE}{endpoint}", json=data or {}, timeout=120)
        if response.status_code in (200, 201):
            return response.json()
        return {"error": f"API error: {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def ensure_user():
    """Ensure a user exists in session, create if needed."""
    if not st.session_state.user_id:
        username = st.session_state.get("username_input", "learner")
        result = api_post("/users", {"username": username})
        if "user_id" in result:
            st.session_state.user_id = result["user_id"]
            st.session_state.username = result["username"]
    return st.session_state.user_id


def navigate_to(page: str, **kwargs):
    """Navigate to a page using Streamlit multipage routing."""
    st.session_state.page = page
    for key, value in kwargs.items():
        st.session_state[key] = value

    path = PAGE_PATHS.get(page, "app.py")
    st.switch_page(path)
