"""Reusable UI components."""

import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import plotly.express as px


def render_hero():
    """Render the landing page hero section."""
    st.markdown("""
    <div style="text-align:center;padding:2rem 1rem 1.5rem;">
        <div class="hero-title">System Design AI Mentor</div>
        <div class="hero-subtitle">
            Master System Design through visual learning, AI tutoring, and personalized roadmaps.
            From beginner to interview-ready — your AI mentor guides every step.
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_stats():
    """Render statistics — responsive grid."""
    st.markdown("""
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px;margin:1rem 0;">
        <div class="stat-card"><div class="stat-number">50+</div><div class="stat-label">Topics Covered</div></div>
        <div class="stat-card"><div class="stat-number">15</div><div class="stat-label">AI Agents</div></div>
        <div class="stat-card"><div class="stat-number">7+</div><div class="stat-label">LLM Providers</div></div>
        <div class="stat-card"><div class="stat-number">100%</div><div class="stat-label">Visual Learning</div></div>
    </div>
    """, unsafe_allow_html=True)


def render_features():
    """Render features grid — responsive."""
    st.markdown('<div class="section-title">Why System Design AI Mentor?</div>', unsafe_allow_html=True)
    features = [
        ("🎯", "Personalized Roadmaps", "AI-generated learning paths tailored to your experience and goals."),
        ("🤖", "AI Tutor", "Deep explanations covering What, Why, How with real-world examples."),
        ("📊", "Visual Learning", "Interactive animations and diagrams for every concept."),
        ("💼", "Mock Interviews", "Practice system design interviews with AI feedback."),
        ("📝", "Smart Quizzes", "Adaptive MCQ, scenario, and architecture quizzes."),
        ("🏆", "Gamification", "XP, levels, streaks, badges, and achievements."),
        ("📄", "Reports & Export", "Professional PDF reports with progress analytics."),
        ("🔍", "Instant Search", "Search any system design concept instantly."),
    ]
    cards_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;">'
    for icon, title, desc in features:
        cards_html += f"""
        <div class="glass-card" style="min-height:150px;">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-desc">{desc}</div>
        </div>"""
    cards_html += "</div>"
    st.markdown(cards_html, unsafe_allow_html=True)


def render_testimonials():
    """Render testimonials — responsive."""
    st.markdown('<div class="section-title">What Learners Say</div>', unsafe_allow_html=True)
    testimonials = [
        ("The visual animations made complex concepts like Kafka and load balancing click instantly.", "Sarah K.", "Software Engineer"),
        ("The AI interview mode prepared me perfectly for my Google system design round.", "Michael R.", "Senior Developer"),
        ("Personalized roadmap kept me on track. Went from zero to confident in 8 weeks.", "Priya M.", "Backend Engineer"),
    ]
    html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;">'
    for text, name, role in testimonials:
        html += f"""
        <div class="testimonial-card">
            <div class="testimonial-text">"{text}"</div>
            <div class="testimonial-author">{name}</div>
            <div style="color:var(--text-secondary);font-size:0.8rem;">{role}</div>
        </div>"""
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def render_progress_ring(percentage: float, label: str = ""):
    """Render a circular progress indicator."""
    st.markdown(f"""
    <div class="progress-ring" style="--progress: {percentage}%;">
        <div class="progress-ring-inner">{percentage:.0f}%</div>
    </div>
    <div style="text-align: center; color: var(--text-secondary); margin-top: 8px;">{label}</div>
    """, unsafe_allow_html=True)


def render_xp_badge(xp: int, level: int):
    """Render XP and level badge."""
    st.markdown(f"""
    <div style="display: flex; gap: 12px; align-items: center;">
        <span class="xp-badge">⭐ Level {level}</span>
        <span class="xp-badge">{xp} XP</span>
    </div>
    """, unsafe_allow_html=True)


def render_streak(streak: int):
    """Render streak indicator."""
    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 8px;">
        <span class="streak-fire">🔥</span>
        <span style="font-size: 1.3rem; font-weight: 700;">{streak} day streak</span>
    </div>
    """, unsafe_allow_html=True)


def render_topic_card(name: str, status: str, week: int, slug: str):
    """Render a topic card."""
    status_class = f"topic-{status.replace('_', '-')}"
    status_icons = {"completed": "✅", "in_progress": "🔄", "pending": "⏳"}
    icon = status_icons.get(status, "⏳")
    st.markdown(f"""
    <div class="topic-card {status_class}">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="font-weight: 600;">{icon} {name}</div>
                <div style="color: var(--text-secondary); font-size: 0.85rem;">Week {week}</div>
            </div>
            <div style="color: var(--text-secondary); font-size: 0.8rem;">{status.replace('_', ' ').title()}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_weekly_chart(data: list):
    """Render weekly progress chart using Plotly."""
    if not data:
        st.info("No activity data yet. Start learning to see your progress!")
        return

    import pandas as pd
    df = pd.DataFrame(data)
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df.get("date", []),
        y=df.get("xp", []),
        marker_color="#667eea",
        name="XP Earned",
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0aec0",
        height=300,
        margin=dict(l=20, r=20, t=30, b=20),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.05)"),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_celebration(message: str, xp: int = 0):
    """Render celebration overlay after completing a lesson."""
    st.markdown(f"""
    <div class="celebration-overlay">
        <div style="font-size: 3rem;">🎉</div>
        <div style="font-size: 1.5rem; font-weight: 700; margin: 12px 0;">{message}</div>
        <div class="xp-badge">+{xp} XP</div>
    </div>
    """, unsafe_allow_html=True)
    components.html("""
    <script>
    // Simple confetti effect
  const colors = ['#667eea', '#764ba2', '#f093fb', '#00b894', '#fdcb6e'];
    for(let i = 0; i < 50; i++) {
        const el = document.createElement('div');
        el.style.cssText = `position:fixed;width:8px;height:8px;background:${colors[i%5]};
            left:${Math.random()*100}vw;top:-10px;border-radius:50%;
            animation:fall ${2+Math.random()*2}s linear forwards;z-index:9999;`;
        document.body.appendChild(el);
        setTimeout(() => el.remove(), 4000);
    }
    const style = document.createElement('style');
    style.textContent = '@keyframes fall { to { transform: translateY(100vh) rotate(720deg); opacity: 0; } }';
    document.head.appendChild(style);
    </script>
    """, height=0)


def render_animation(animation_html: str):
    """Render an interactive animation."""
    components.html(animation_html, height=350, scrolling=False)


def render_mermaid_diagram(mermaid_code: str):
    """Render a Mermaid.js diagram."""
    components.html(f"""
    <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>
    <div class="mermaid">{mermaid_code}</div>
    <script>mermaid.initialize({{startOnLoad: true, theme: 'dark'}});</script>
    """, height=400)


def render_achievement_badges(achievements: list):
    """Render achievement badges."""
    if not achievements:
        st.info("Complete lessons to earn achievements!")
        return
    html = '<div style="display: flex; flex-wrap: wrap; gap: 8px;">'
    for a in achievements:
        html += f"""
        <div class="achievement-badge">
            <div style="font-size: 1.5rem;">{a.get('icon', '🏆')}</div>
            <div style="font-weight: 600; font-size: 0.85rem;">{a.get('name', '')}</div>
        </div>"""
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)
