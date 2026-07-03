"""Landing page."""

import streamlit as st
from frontend.components.ui_components import (
    render_hero, render_stats, render_features, render_testimonials,
)
from frontend.components.shared import render_footer
from frontend.utils.session import navigate_to, ensure_user


def show():
    render_hero()
    render_stats()

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 Start Learning", use_container_width=True, type="primary"):
            ensure_user()
            navigate_to("onboarding")

        if st.session_state.user_id:
            if st.button("📚 Continue Learning", use_container_width=True):
                navigate_to("dashboard")

    render_features()
    render_testimonials()
    render_footer()
