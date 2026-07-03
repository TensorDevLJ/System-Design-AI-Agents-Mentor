"""Dashboard page."""

import streamlit as st
from frontend.components.ui_components import (
    render_progress_ring, render_xp_badge, render_streak,
    render_weekly_chart, render_achievement_badges, render_topic_card,
)
from frontend.components.shared import render_footer
from frontend.utils.session import ensure_user, api_get, navigate_to


def show():
    user_id = ensure_user()
    data = api_get(f"/dashboard/{user_id}")

    if "error" in data:
        st.markdown('<div class="section-title">📊 Dashboard</div>', unsafe_allow_html=True)
        st.warning("No roadmap yet. Create one to start tracking your progress!")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗺️ Create Roadmap", use_container_width=True, type="primary"):
                navigate_to("onboarding")
        with col2:
            if st.button("📖 Browse Topics", use_container_width=True):
                navigate_to("search")
        render_footer()
        return

    user = data.get("user", {})
    stats = data.get("stats", {})
    today = data.get("today_topic")
    achievements = data.get("achievements", [])
    weekly = data.get("weekly_progress", [])
    topics = data.get("topics", [])
    roadmap = data.get("roadmap", {})

    st.markdown('<div class="section-title">📊 Dashboard</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"### Welcome back, **{user.get('username', 'Learner')}**! 👋")
        if roadmap:
            st.caption(f"📋 {roadmap.get('title', 'My Learning Roadmap')}")
        render_xp_badge(user.get("xp", 0), user.get("level", 1))
    with col2:
        render_streak(user.get("daily_streak", 0))

    st.markdown("---")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_progress_ring(stats.get("completion_percentage", 0), "Overall Progress")
    with col2:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;">
            <div style="font-size:2rem;font-weight:700;color:#00b894;">{stats.get('completed', 0)}</div>
            <div style="color:var(--text-secondary);">Completed</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;">
            <div style="font-size:2rem;font-weight:700;color:#fdcb6e;">{stats.get('in_progress', 0)}</div>
            <div style="color:var(--text-secondary);">In Progress</div>
        </div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;">
            <div style="font-size:2rem;font-weight:700;color:#636e72;">{stats.get('pending', 0)}</div>
            <div style="color:var(--text-secondary);">Pending</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown("### 📖 Today's Topic")
        if today:
            st.markdown(f"""
            <div class="glass-card">
                <div style="font-size:1.5rem;font-weight:700;">{today['name']}</div>
                <div style="color:var(--text-secondary);margin:8px 0;">
                    {today.get('difficulty', 'beginner').title()} · {today.get('estimated_time', 30)} min
                </div>
            </div>""", unsafe_allow_html=True)
            if st.button("Start Learning →", key="start_today", type="primary"):
                navigate_to("topic", current_topic=today["slug"])
        else:
            st.success("🎉 All topics completed!")

    with col2:
        st.markdown("### 🏆 Achievements")
        render_achievement_badges(achievements)

    st.markdown("### 📈 Weekly Progress")
    render_weekly_chart(weekly)

    st.markdown("### 📋 Your Roadmap")
    if topics:
        for i, topic in enumerate(topics):
            col_a, col_b = st.columns([4, 1])
            with col_a:
                render_topic_card(topic["name"], topic["status"], topic["week"], topic["slug"])
            with col_b:
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Learn →", key=f"dash_topic_{i}_{topic['slug']}"):
                    navigate_to("topic", current_topic=topic["slug"])
    else:
        st.info("No topics in roadmap yet.")

    render_footer()
