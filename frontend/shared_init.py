"""Shared setup for every Streamlit page."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from frontend.styles.custom_css import CUSTOM_CSS
from frontend.components.shared import BRAND_FOOTER
from frontend.utils.session import init_session_state
from database.connection import init_db

_configured = False


def setup_app():
    global _configured
    if not _configured:
        st.set_page_config(
            page_title="System Design AI Mentor",
            page_icon="🏗️",
            layout="wide",
            initial_sidebar_state="expanded",
        )
        _configured = True

    init_session_state()
    init_db()
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    with st.sidebar:
        st.markdown("""
        <div class="sidebar-brand">
            <div class="sidebar-logo">🏗️</div>
            <div class="sidebar-title">SD AI Mentor</div>
            <div class="sidebar-sub">System Design Learning</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<p class="sidebar-section-label">Navigation</p>', unsafe_allow_html=True)

        # Label only — no icon= param (that caused double emojis)
        st.page_link("app.py", label="Home")
        st.page_link("pages/dashboard.py", label="Dashboard")
        st.page_link("pages/onboarding.py", label="Roadmap")
        st.page_link("pages/search.py", label="Search")
        st.page_link("pages/profile.py", label="Profile")

        st.markdown("---")
        st.markdown('<p class="sidebar-section-label">Quick Learn</p>', unsafe_allow_html=True)

        quick = [
            ("load-balancer", "Load Balancer"),
            ("cache", "Cache"),
            ("redis", "Redis"),
            ("dns", "DNS"),
            ("kafka", "Kafka"),
        ]
        for slug, label in quick:
            if st.button(label, key=f"quick_{slug}", use_container_width=True):
                st.session_state.current_topic = slug
                st.switch_page("pages/topic.py")

        st.markdown("---")
        st.markdown(
            f'<div class="sidebar-footer">❤️ {BRAND_FOOTER}</div>',
            unsafe_allow_html=True,
        )
