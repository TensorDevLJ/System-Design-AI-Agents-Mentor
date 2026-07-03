"""Profile and settings page."""

import streamlit as st
from frontend.components.shared import render_footer, BRAND_FOOTER
from frontend.utils.session import ensure_user, api_get, api_post, navigate_to
from frontend.components.ui_components import render_xp_badge, render_achievement_badges


def show():
    user_id = ensure_user()
    data = api_get(f"/dashboard/{user_id}")

    st.markdown('<div class="section-title">👤 Profile</div>', unsafe_allow_html=True)

    if "error" in data:
        st.warning("Profile not found. Start learning to create your profile!")
        if st.button("🚀 Get Started"):
            navigate_to("onboarding")
        render_footer()
        return

    user = data.get("user", {})
    achievements = data.get("achievements", [])

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(f"""
        <div class="glass-card" style="text-align:center;padding:30px;">
            <div style="font-size:4rem;">👤</div>
            <div style="font-size:1.5rem;font-weight:700;margin:12px 0;">{user.get('username', 'Learner')}</div>
            <div style="color:var(--text-secondary);font-size:0.85rem;">❤️ {BRAND_FOOTER}</div>
        </div>""", unsafe_allow_html=True)
        render_xp_badge(user.get("xp", 0), user.get("level", 1))

    with col2:
        st.markdown("### ⚙️ Settings")
        st.selectbox("Theme", ["dark", "light"], index=0)
        st.selectbox("Preferred Model", ["auto", "groq", "gemini", "claude", "mistral"])
        st.selectbox("Learning Speed", ["slow", "normal", "fast"])

        st.markdown("### 📊 Stats")
        st.markdown(f"- **XP:** {user.get('xp', 0)}")
        st.markdown(f"- **Level:** {user.get('level', 1)}")
        st.markdown(f"- **Streak:** {user.get('daily_streak', 0)} days")
        st.markdown(f"- **Experience:** {user.get('experience_level', 'beginner').title()}")

    st.markdown("---")
    st.markdown("### 🏆 Achievements")
    render_achievement_badges(achievements)

    st.markdown("---")
    st.markdown("### 📧 Email Report")
    st.markdown("""
    To enable email reports, configure SMTP in your `.env` file:

    1. **SMTP_HOST** = `smtp.gmail.com` (for Gmail)
    2. **SMTP_PORT** = `587`
    3. **SMTP_USER** = your Gmail address (e.g. `you@gmail.com`)
    4. **SMTP_PASSWORD** = Gmail **App Password** (not your regular password)
    5. **SMTP_FROM_EMAIL** = same as SMTP_USER

    **How to get Gmail App Password:**
    - Go to [Google Account → Security](https://myaccount.google.com/security)
    - Enable **2-Step Verification**
    - Search "App passwords" → Create one for "Mail"
    - Copy the 16-character password into `SMTP_PASSWORD` in `.env`
  - Restart the app with `./start.sh`
    """)

    email = st.text_input("Your email address", placeholder="your@gmail.com")
    if st.button("📨 Send Learning Report"):
        if email:
            with st.spinner("Generating and sending..."):
                result = api_post("/email", {"email": email, "user_id": user_id})
            if result.get("success"):
                st.success(f"✅ Report sent to {email}!")
            else:
                st.warning("Email failed. Set SMTP_USER and SMTP_PASSWORD in `.env` (see instructions above).")
        else:
            st.error("Enter your email address.")

    st.markdown("---")
    st.markdown("### 📄 Download Report")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📄 PDF"):
            result = api_post(f"/reports/{user_id}?format=pdf")
            if "filepath" in result:
                st.success(f"Saved: {result['filepath']}")
    with col2:
        if st.button("📝 Markdown"):
            result = api_post(f"/reports/{user_id}?format=markdown")
            if "filepath" in result:
                st.success(f"Saved: {result['filepath']}")
    with col3:
        if st.button("📊 JSON"):
            result = api_post(f"/reports/{user_id}?format=json")
            if "filepath" in result:
                st.success(f"Saved: {result['filepath']}")

    render_footer()
