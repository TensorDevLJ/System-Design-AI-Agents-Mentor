"""Onboarding - roadmap generator questionnaire."""

import streamlit as st
from frontend.components.shared import render_footer
from frontend.utils.session import navigate_to, ensure_user, api_post


def show():
    st.markdown('<div class="section-title">🗺️ Create Your Learning Roadmap</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="color:var(--text-secondary);">Answer a few questions to get a personalized system design learning path.</p>',
        unsafe_allow_html=True,
    )

    user_id = ensure_user()

    with st.form("roadmap_form"):
        col1, col2 = st.columns(2)

        with col1:
            experience = st.selectbox(
                "Your Experience Level",
                ["beginner", "intermediate", "advanced"],
                format_func=lambda x: x.title(),
            )
            language = st.selectbox(
                "Primary Programming Language",
                ["python", "java", "javascript", "go", "c++", "rust"],
                format_func=lambda x: x.title(),
            )
            goal = st.selectbox(
                "Learning Goal",
                [
                    "system design interview",
                    "architecture fundamentals",
                    "become a better engineer",
                    "prepare for senior role",
                ],
                format_func=lambda x: x.title(),
            )

        with col2:
            interview_target = st.selectbox(
                "Interview Target",
                ["FAANG", "Startup", "Enterprise", "General Knowledge"],
            )
            daily_time = st.slider("Daily Learning Time (minutes)", 15, 180, 60, 15)

        submitted = st.form_submit_button("✨ Generate My Roadmap", use_container_width=True, type="primary")

        if submitted:
            with st.spinner("Creating your personalized roadmap..."):
                result = api_post(f"/roadmap/{user_id}", {
                    "experience": experience,
                    "programming_language": language,
                    "learning_goal": goal,
                    "interview_target": interview_target,
                    "daily_learning_time": daily_time,
                })

            if "error" in result:
                st.error(f"Failed: {result['error']}")
            else:
                st.session_state.roadmap_generated = True
                st.success("🎉 Your roadmap is ready!")
                st.balloons()
                navigate_to("dashboard")

    render_footer()
