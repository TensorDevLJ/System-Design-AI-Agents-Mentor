"""Premium responsive CSS — glassmorphism + Material-inspired."""

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

:root {
    --primary: #667eea;
    --primary-dark: #5a67d8;
    --secondary: #764ba2;
    --accent: #f093fb;
    --success: #00b894;
    --warning: #fdcb6e;
    --bg-dark: #0f0f1a;
    --glass-bg: rgba(255, 255, 255, 0.07);
    --glass-border: rgba(255, 255, 255, 0.12);
    --text-primary: #ffffff;
    --text-secondary: #a0aec0;
    --sidebar-width: 280px;
    --radius: 12px;
    --shadow: 0 4px 24px rgba(0, 0, 0, 0.25);
}

/* ── Base ── */
.stApp {
    background: linear-gradient(160deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    font-family: 'Inter', sans-serif;
    color: var(--text-primary);
}

#MainMenu, footer { visibility: hidden; height: 0; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: rgba(12, 12, 22, 0.97) !important;
    border-right: 1px solid var(--glass-border);
    min-width: var(--sidebar-width) !important;
    max-width: var(--sidebar-width) !important;
}

section[data-testid="stSidebar"] > div {
    padding: 0.5rem 0.75rem;
}

.sidebar-brand {
    text-align: center;
    padding: 1.25rem 0.5rem 1rem;
    border-bottom: 1px solid var(--glass-border);
    margin-bottom: 0.75rem;
}
.sidebar-logo { font-size: 2.2rem; line-height: 1; }
.sidebar-title {
    font-weight: 700;
    font-size: 1.05rem;
    background: linear-gradient(135deg, #667eea, #f093fb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-top: 0.4rem;
}
.sidebar-sub {
    color: var(--text-secondary);
    font-size: 0.75rem;
    margin-top: 0.15rem;
}
.sidebar-section-label {
    color: var(--text-secondary);
    font-size: 0.7rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin: 0.5rem 0 0.25rem 0.25rem;
}
.sidebar-footer {
    color: var(--text-secondary);
    font-size: 0.72rem;
    text-align: center;
    padding: 0.5rem 0;
}

/* Page links in sidebar — clean, no double icons */
section[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"] {
    display: flex !important;
    align-items: center;
    padding: 0.55rem 0.85rem !important;
    border-radius: var(--radius) !important;
    color: var(--text-secondary) !important;
    font-size: 0.92rem !important;
    font-weight: 500 !important;
    text-decoration: none !important;
    margin: 2px 0 !important;
    transition: background 0.2s, color 0.2s !important;
    border: 1px solid transparent !important;
}
section[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"]:hover {
    background: var(--glass-bg) !important;
    color: var(--text-primary) !important;
    border-color: var(--glass-border) !important;
}
section[data-testid="stSidebar"] a[data-testid="stPageLink-NavLink"][aria-current="page"] {
    background: linear-gradient(135deg, rgba(102,126,234,0.25), rgba(118,75,162,0.2)) !important;
    color: #fff !important;
    border-color: rgba(102,126,234,0.4) !important;
    font-weight: 600 !important;
}

/* Single emoji per nav link via CSS (no double icons) */
section[data-testid="stSidebar"] a[href*="app.py"]::before { content: "🏠  "; }
section[data-testid="stSidebar"] a[href*="dashboard"]::before { content: "📊  "; }
section[data-testid="stSidebar"] a[href*="onboarding"]::before { content: "🗺️  "; }
section[data-testid="stSidebar"] a[href*="search"]::before { content: "🔍  "; }
section[data-testid="stSidebar"] a[href*="profile"]::before { content: "👤  "; }

/* Sidebar toggle arrow — keep visible */
[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    display: flex !important;
    color: #667eea !important;
}

/* ── Main content area ── */
section.main .block-container {
    padding: 1.5rem 2rem 3rem !important;
    max-width: 1200px !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    color: white !important;
    border: none !important;
    border-radius: var(--radius) !important;
    padding: 0.5rem 1.25rem !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    transition: transform 0.2s, box-shadow 0.2s !important;
    box-shadow: 0 2px 8px rgba(102,126,234,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 16px rgba(102,126,234,0.45) !important;
}

/* Sidebar quick-learn buttons — subtler */
section[data-testid="stSidebar"] .stButton > button {
    background: var(--glass-bg) !important;
    border: 1px solid var(--glass-border) !important;
    color: var(--text-primary) !important;
    box-shadow: none !important;
    font-size: 0.82rem !important;
    padding: 0.35rem 0.75rem !important;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(102,126,234,0.2) !important;
    border-color: rgba(102,126,234,0.4) !important;
    transform: none !important;
}

/* ── Cards ── */
.glass-card {
    background: var(--glass-bg);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 1.25rem 1.5rem;
    margin: 0.5rem 0;
    box-shadow: var(--shadow);
    transition: transform 0.2s, box-shadow 0.2s;
}
.glass-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(102,126,234,0.15);
    border-color: rgba(102,126,234,0.3);
}

/* ── Typography ── */
.hero-title {
    font-size: clamp(2rem, 5vw, 3.2rem);
    font-weight: 800;
    background: linear-gradient(135deg, #667eea, #764ba2, #f093fb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.2;
    margin-bottom: 1rem;
    text-align: center;
}
.hero-subtitle {
    font-size: clamp(0.95rem, 2.5vw, 1.2rem);
    color: var(--text-secondary);
    margin-bottom: 2rem;
    line-height: 1.65;
    text-align: center;
    max-width: 700px;
    margin-left: auto;
    margin-right: auto;
}
.section-title {
    font-size: clamp(1.3rem, 3vw, 1.75rem);
    font-weight: 700;
    margin: 2rem 0 1rem;
    background: linear-gradient(135deg, #667eea, #f093fb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* ── Stats ── */
.stat-card {
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 1.25rem 1rem;
    text-align: center;
    box-shadow: var(--shadow);
}
.stat-number {
    font-size: clamp(1.8rem, 4vw, 2.4rem);
    font-weight: 700;
    background: linear-gradient(135deg, #667eea, #f093fb);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.stat-label {
    color: var(--text-secondary);
    font-size: 0.85rem;
    margin-top: 0.25rem;
}

/* ── Features ── */
.feature-icon { font-size: 2rem; margin-bottom: 0.5rem; }
.feature-title { font-size: 1rem; font-weight: 600; margin-bottom: 0.35rem; }
.feature-desc { color: var(--text-secondary); font-size: 0.85rem; line-height: 1.5; }

/* ── Progress ring ── */
.progress-ring {
    width: 110px; height: 110px;
    border-radius: 50%;
    background: conic-gradient(#667eea var(--progress), rgba(255,255,255,0.08) 0);
    display: flex; align-items: center; justify-content: center;
    margin: 0 auto;
}
.progress-ring-inner {
    width: 82px; height: 82px;
    border-radius: 50%;
    background: #1a1a2e;
    display: flex; align-items: center; justify-content: center;
    font-size: 1.3rem; font-weight: 700; color: #667eea;
}

/* ── Badges ── */
.xp-badge {
    display: inline-block;
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.82rem;
    font-weight: 600;
    margin: 2px;
}

/* ── Topic cards ── */
.topic-card {
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 0.9rem 1rem;
    margin: 0.25rem 0;
}
.topic-completed { border-left: 3px solid #00b894; }
.topic-in-progress { border-left: 3px solid #fdcb6e; }
.topic-pending { border-left: 3px solid #636e72; }

/* ── Testimonials ── */
.testimonial-card {
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 1.25rem;
    margin: 0.5rem 0;
    box-shadow: var(--shadow);
}
.testimonial-text { font-style: italic; color: var(--text-secondary); line-height: 1.6; margin-bottom: 0.75rem; font-size: 0.9rem; }
.testimonial-author { font-weight: 600; color: var(--primary); font-size: 0.9rem; }

/* ── Achievement badges ── */
.achievement-badge {
    display: inline-block;
    background: var(--glass-bg);
    border: 1px solid var(--glass-border);
    border-radius: var(--radius);
    padding: 0.75rem 1rem;
    margin: 0.25rem;
    text-align: center;
    min-width: 90px;
}

/* ── Topic page custom tab bar (replaces cramped st.tabs) ── */
.topic-tab-bar {
    margin: 1.25rem 0 1.75rem;
}
.topic-tab-bar [data-testid="stHorizontalBlock"] {
    gap: 0.85rem !important;
    margin-bottom: 0.85rem !important;
}
.topic-tab-bar [data-testid="column"] {
    padding: 0 4px !important;
}
.topic-tab-bar .stButton > button {
    width: 100% !important;
    padding: 0.65rem 0.5rem !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    border-radius: 10px !important;
    white-space: nowrap !important;
    min-height: 2.75rem;
}
.topic-tab-bar .stButton > button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.06) !important;
    border: 1px solid var(--glass-border) !important;
    color: var(--text-secondary) !important;
    box-shadow: none !important;
}
.topic-tab-bar .stButton > button[kind="secondary"]:hover {
    background: rgba(102, 126, 234, 0.15) !important;
    border-color: rgba(102, 126, 234, 0.35) !important;
    color: var(--text-primary) !important;
    transform: none !important;
}
.topic-tab-bar .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 2px 10px rgba(102, 126, 234, 0.35) !important;
}
.topic-tab-content {
    margin-top: 0.5rem;
    padding-top: 0.5rem;
}

/* ── Tabs (legacy / other pages) ── */
.stTabs {
    margin-bottom: 1.5rem;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background: var(--glass-bg);
    border-radius: var(--radius);
    padding: 10px 12px;
    border: 1px solid var(--glass-border);
    flex-wrap: wrap;
    row-gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    color: var(--text-secondary);
    font-size: 0.88rem;
    font-weight: 500;
    padding: 0.55rem 1.1rem !important;
    margin: 0 2px !important;
    white-space: nowrap;
    flex-shrink: 0;
    transition: background 0.2s, color 0.2s;
}
.stTabs [data-baseweb="tab"]:hover {
    color: var(--text-primary);
    background: rgba(255, 255, 255, 0.06);
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    color: white !important;
}

/* Tutor suggestion buttons — spaced grid, not stacked wall */
.tutor-suggestions {
    margin-top: 1.25rem;
}
.tutor-suggestions .stButton > button {
    width: 100%;
    text-align: left !important;
    padding: 0.75rem 1rem !important;
    margin-bottom: 0.5rem !important;
    background: rgba(102, 126, 234, 0.12) !important;
    border: 1px solid rgba(102, 126, 234, 0.25) !important;
    box-shadow: none !important;
    font-weight: 500 !important;
    line-height: 1.4 !important;
    white-space: normal !important;
    min-height: 3rem;
}
.tutor-suggestions .stButton > button:hover {
    background: rgba(102, 126, 234, 0.22) !important;
    border-color: rgba(102, 126, 234, 0.45) !important;
    transform: none !important;
}

/* ── Responsive: Tablet ── */
@media (max-width: 992px) {
    section.main .block-container {
        padding: 1rem 1.25rem 2rem !important;
    }
}

/* ── Responsive: Mobile ── */
@media (max-width: 768px) {
    section[data-testid="stSidebar"] {
        min-width: 240px !important;
        max-width: 240px !important;
    }
    section.main .block-container {
        padding: 0.75rem 1rem 2rem !important;
    }
    .hero-title { font-size: 1.8rem; }
    .hero-subtitle { font-size: 0.95rem; }
    .glass-card { padding: 1rem; }
    .stat-number { font-size: 1.6rem; }
    .topic-tab-bar .stButton > button {
        font-size: 0.78rem !important;
        padding: 0.5rem 0.35rem !important;
        white-space: normal !important;
        line-height: 1.25 !important;
    }
}

/* ── Responsive: Small mobile ── */
@media (max-width: 480px) {
    .hero-title { font-size: 1.5rem; }
    section.main .block-container { padding: 0.5rem 0.75rem 1.5rem !important; }
}
</style>
"""
