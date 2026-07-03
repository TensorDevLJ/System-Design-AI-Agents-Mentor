"""Topic learning page — full AI-powered experience."""

import streamlit as st
import streamlit.components.v1 as components
from frontend.components.shared import render_footer
from frontend.utils.session import ensure_user, api_get, api_post, navigate_to
from animations.concept_animations import get_animation, ANIMATION_COMPONENTS

TOPIC_TABS = [
    ("learn", "📖 Learn"),
    ("animation", "🎬 Animation"),
    ("tutor", "🤖 AI Tutor"),
    ("quiz", "📝 Quiz"),
    ("interview", "💼 Interview"),
    ("resources", "📚 Resources"),
    ("revision", "🔄 Revision"),
]


def _render_topic_tab_bar():
    if "topic_active_tab" not in st.session_state:
        st.session_state.topic_active_tab = "learn"

    active = st.session_state.topic_active_tab
    st.markdown('<div class="topic-tab-bar">', unsafe_allow_html=True)

    row1 = TOPIC_TABS[:4]
    row2 = TOPIC_TABS[4:]
    for row in (row1, row2):
        cols = st.columns(len(row), gap="medium")
        for col, (tab_id, label) in zip(cols, row):
            with col:
                btn_type = "primary" if active == tab_id else "secondary"
                if st.button(label, key=f"topic_tab_{tab_id}", use_container_width=True, type=btn_type):
                    st.session_state.topic_active_tab = tab_id
                    st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown('<div class="topic-tab-content">', unsafe_allow_html=True)


def show():
    slug = st.session_state.get("current_topic", "networking")
    user_id = ensure_user()
    name = slug.replace("-", " ").title()

    if st.button("← Back to Dashboard"):
        navigate_to("dashboard")

    st.markdown(f'<div class="hero-title" style="font-size: 2.5rem;">{name}</div>', unsafe_allow_html=True)

    _render_topic_tab_bar()

    tab = st.session_state.get("topic_active_tab", "learn")
    if tab == "learn":
        _render_learn_tab(slug, name)
    elif tab == "animation":
        _render_animation_tab(slug, name)
    elif tab == "tutor":
        _render_tutor_tab(user_id, name)
    elif tab == "quiz":
        _render_quiz_tab(user_id, name)
    elif tab == "interview":
        _render_interview_tab(user_id, name)
    elif tab == "resources":
        _render_resources_tab(user_id, name)
    elif tab == "revision":
        _render_revision_tab(user_id, name)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("✅ Mark as Complete", type="primary", use_container_width=True):
        result = api_post("/agent", {
            "action": "track_progress",
            "user_id": user_id,
            "payload": {"activity_type": "lesson", "xp": 50},
        })
        if result.get("success"):
            st.balloons()
            motivation = api_post("/agent", {
                "action": "motivate", "user_id": user_id,
                "payload": {"context": "lesson_complete"},
            })
            msg = motivation.get("data", {}).get("message", "Great job!")
            st.success(f"🎉 {msg} +50 XP")
        else:
            st.success("🎉 Lesson completed! +50 XP")

    render_footer()


def _render_learn_tab(slug, name):
    cache_key = f"content_{slug}"
    if cache_key not in st.session_state:
        with st.spinner(f"🤖 Generating comprehensive content for {name}..."):
            content = api_get(f"/topics/{slug}")
            st.session_state[cache_key] = content

    content = st.session_state[cache_key]

    st.markdown(f"""
    <div class="glass-card">
        <h3>What is {content.get('name', name)}?</h3>
        <p>{content.get('definition', '')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="glass-card">
        <h3>Why does it exist?</h3>
        <p>{content.get('why_it_exists', '')}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="glass-card">
        <h3>💡 Real-World Analogy</h3>
        <p>{content.get('analogy', '')}</p>
    </div>
    """, unsafe_allow_html=True)

    if content.get("how_it_works"):
        st.markdown(f"""
        <div class="glass-card">
            <h3>⚙️ How It Works</h3>
            <p>{content.get('how_it_works', '')}</p>
        </div>
        """, unsafe_allow_html=True)

    if content.get("architecture"):
        st.markdown(f"""
        <div class="glass-card">
            <h3>🏗️ Architecture</h3>
            <p>{content.get('architecture', '')}</p>
        </div>
        """, unsafe_allow_html=True)

    examples = content.get("industry_examples", {})
    if examples:
        st.markdown('<h3>🏢 Industry Examples</h3>', unsafe_allow_html=True)
        for company, example in examples.items():
            st.markdown(f'<div class="glass-card"><strong>{company}:</strong> {example}</div>', unsafe_allow_html=True)

    types = content.get("types", [])
    if types:
        st.markdown('<h3>📋 Types / Variants</h3>', unsafe_allow_html=True)
        cols = st.columns(min(len(types), 4))
        for i, t in enumerate(types):
            with cols[i % len(cols)]:
                st.markdown(f'<div class="glass-card" style="text-align:center;">{t}</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        pros = content.get("pros", [])
        if pros:
            st.markdown('<h4>✅ Advantages</h4>', unsafe_allow_html=True)
            for p in pros:
                st.markdown(f"- {p}")
    with col2:
        cons = content.get("cons", [])
        if cons:
            st.markdown('<h4>❌ Disadvantages</h4>', unsafe_allow_html=True)
            for c in cons:
                st.markdown(f"- {c}")

    mistakes = content.get("common_mistakes", [])
    if mistakes:
        st.markdown('<h3>⚠️ Common Mistakes</h3>', unsafe_allow_html=True)
        for m in mistakes:
            st.markdown(f'<div class="glass-card" style="border-left:3px solid #e17055;">❌ {m}</div>', unsafe_allow_html=True)

    practices = content.get("best_practices", [])
    if practices:
        st.markdown('<h3>✨ Best Practices</h3>', unsafe_allow_html=True)
        for p in practices:
            st.markdown(f'<div class="glass-card" style="border-left:3px solid #00b894;">✅ {p}</div>', unsafe_allow_html=True)

    tips = content.get("interview_tips", [])
    if tips:
        st.markdown('<h3>💼 Interview Tips</h3>', unsafe_allow_html=True)
        for tip in tips:
            st.markdown(f'<div class="glass-card" style="border-left:3px solid #667eea;">💡 {tip}</div>', unsafe_allow_html=True)

    if content.get("summary"):
        st.markdown(f"""
        <div class="glass-card" style="background:rgba(102,126,234,0.1);">
            <h3>📝 Summary</h3>
            <p>{content.get('summary', '')}</p>
        </div>
        """, unsafe_allow_html=True)


def _render_animation_tab(slug, name):
    animation_html = get_animation(slug)
    components.html(animation_html, height=380, scrolling=False)

    components_data = ANIMATION_COMPONENTS.get(slug, ANIMATION_COMPONENTS.get("default", []))
    if components_data:
        st.markdown('<p style="color:var(--text-secondary);text-align:center;margin:12px 0;">👇 Click each component for detailed explanation</p>', unsafe_allow_html=True)
        for comp in components_data:
            with st.expander(f"🔍 {comp['name']}"):
                st.markdown(comp["explanation"])
    else:
        st.info(f"Explore the {name} animation above. Switch to the AI Tutor tab to ask about any component!")


def _render_tutor_tab(user_id, topic):
    if "tutor_messages" not in st.session_state:
        st.session_state.tutor_messages = []

    # Handle pending question from suggestion click
    if st.session_state.get("pending_tutor_question"):
        question = st.session_state.pending_tutor_question
        st.session_state.pending_tutor_question = None
        st.session_state.tutor_messages.append({"role": "user", "content": question})
        with st.spinner("Thinking..."):
            result = api_post(f"/topics/{user_id}/ask", {
                "topic": topic, "question": question, "difficulty": "intermediate",
            })
        answer = result.get("answer", result.get("error", "Sorry, I could not answer that. Please try again."))
        st.session_state.tutor_messages.append({"role": "assistant", "content": answer})

    st.markdown("**Ask me anything about this topic — I'm your System Design mentor!**")

    for msg in st.session_state.tutor_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input(f"Ask about {topic}...")
    if question:
        st.session_state.tutor_messages.append({"role": "user", "content": question})
        with st.spinner("Thinking..."):
            result = api_post(f"/topics/{user_id}/ask", {
                "topic": topic, "question": question, "difficulty": "intermediate",
            })
        answer = result.get("answer", result.get("error", "Sorry, I could not answer that. Please try again."))
        st.session_state.tutor_messages.append({"role": "assistant", "content": answer})

    col1, col2 = st.columns([1, 4])
    with col1:
        if st.button("🗑️ Clear", key="clear_tutor"):
            st.session_state.tutor_messages = []
            st.rerun()

    if not st.session_state.tutor_messages:
        st.markdown('<div class="tutor-suggestions">', unsafe_allow_html=True)
        st.markdown("**Try asking:**")
        suggestions = [
            f"What is {topic} and why is it important?",
            f"Give me a real-world example of {topic}",
            f"What are common interview questions about {topic}?",
            f"How does {topic} work step by step?",
        ]
        for row_start in range(0, len(suggestions), 2):
            cols = st.columns(2, gap="medium")
            for col, s in zip(cols, suggestions[row_start:row_start + 2]):
                with col:
                    if st.button(s, key=f"suggest_{hash(s)}"):
                        st.session_state.pending_tutor_question = s
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


def _render_quiz_tab(user_id, topic):
    quiz_type = st.selectbox("Quiz Type", ["mcq", "true_false", "scenario", "architecture"], key="quiz_type_sel")
    num_q = st.slider("Number of Questions", 3, 8, 5, key="quiz_num")

    if st.button("📝 Generate Quiz", key="quiz_gen_btn"):
        with st.spinner("Generating quiz questions..."):
            result = api_post(f"/quiz/{user_id}", {
                "topic": topic,
                "quiz_type": quiz_type,
                "num_questions": num_q,
                "difficulty": "intermediate",
            })
        if result.get("success") and result.get("data", {}).get("questions"):
            st.session_state.quiz_questions = result["data"]["questions"]
            st.session_state.quiz_topic = topic
            st.session_state.quiz_submitted = False
        else:
            st.error(result.get("error", "Failed to generate quiz. Please try again."))
            st.session_state.quiz_questions = None

    questions = st.session_state.get("quiz_questions")
    if not questions:
        if st.button("🔄 Generate Quiz Now", key="quiz_retry"):
            st.rerun()
        return

    st.markdown(f"**{len(questions)} questions about {topic}**")
    user_answers = {}

    for i, q in enumerate(questions):
        st.markdown(f"**Q{i+1}: {q.get('question', '')}**")
        options = q.get("options", [])
        if options:
            answer = st.radio("Choose:", options, key=f"quiz_q_{i}", label_visibility="collapsed")
            user_answers[i] = answer

            if st.session_state.get("quiz_submitted"):
                correct_idx = q.get("correct", 0)
                correct_answer = options[correct_idx] if correct_idx < len(options) else options[0]
                is_correct = answer == correct_answer
                if is_correct:
                    st.success(f"✅ Correct! {q.get('explanation', '')}")
                else:
                    st.error(f"❌ Wrong. Correct answer: **{correct_answer}**")
                    st.info(f"💡 {q.get('explanation', 'Review this concept in the Learn tab.')}")
        st.markdown("---")

    if st.button("📤 Submit Answers", key="quiz_submit", type="primary"):
        st.session_state.quiz_submitted = True

        correct_count = 0
        for i, q in enumerate(questions):
            options = q.get("options", [])
            if options:
                correct_idx = q.get("correct", 0)
                correct_answer = options[correct_idx] if correct_idx < len(options) else options[0]
                if user_answers.get(i) == correct_answer:
                    correct_count += 1

        score = int(correct_count / len(questions) * 100) if questions else 0
        st.session_state.quiz_score = score

        if score >= 70:
            st.balloons()
            st.success(f"🎉 Score: {score}% ({correct_count}/{len(questions)}) — Great job!")
        else:
            st.warning(f"Score: {score}% ({correct_count}/{len(questions)}) — Keep practicing!")

        api_post("/agent", {
            "action": "track_progress",
            "user_id": user_id,
            "payload": {"activity_type": "quiz", "xp": 30 if score >= 70 else 10},
        })


def _render_interview_tab(user_id, topic):
    difficulty = st.selectbox("Difficulty", ["beginner", "intermediate", "advanced"], key="int_diff")

    if st.button("💼 Start Mock Interview", key="interview_start"):
        with st.spinner("Preparing interview question..."):
            result = api_post("/agent", {
                "action": "start_interview",
                "user_id": user_id,
                "payload": {"topic": topic, "difficulty": difficulty},
            })
        if result.get("success"):
            st.session_state.interview_q = result["data"].get("question", {})
        else:
            st.session_state.interview_q = {
                "question": f"Explain how {topic} works and when you would use it in a large-scale system.",
                "hints": ["Start with the problem it solves", "Mention real-world examples"],
            }

    if st.session_state.get("interview_q"):
        q = st.session_state.interview_q
        st.markdown(f"""
        <div class="glass-card" style="border-left:4px solid #667eea;">
            <h4>🎤 Interview Question:</h4>
            <p>{q.get('question', '')}</p>
        </div>
        """, unsafe_allow_html=True)

        hints = q.get("hints", [])
        if hints:
            with st.expander("💡 Hints"):
                for h in hints:
                    st.markdown(f"- {h}")

        answer = st.text_area("Your Answer:", height=150, key="interview_ans")
        if st.button("Submit Answer", key="interview_submit"):
            with st.spinner("Evaluating..."):
                result = api_post("/agent", {
                    "action": "evaluate_interview",
                    "user_id": user_id,
                    "payload": {
                        "topic": topic,
                        "question": q.get("question", ""),
                        "answer": answer,
                        "difficulty": difficulty,
                    },
                })
            if result.get("success"):
                data = result.get("data", {})
                score = data.get("score", 0)
                st.markdown(f"### Score: {score}/100")
                st.markdown(data.get("feedback", ""))
                for s in data.get("strengths", []):
                    st.success(f"✅ {s}")
                for imp in data.get("improvements", []):
                    st.warning(f"📈 {imp}")
            else:
                st.info("Good effort! Practice explaining concepts out loud for interviews.")


def _render_resources_tab(user_id, topic):
    from frontend.components.shared import render_resource_card, render_youtube_channel_card
    from resources.global_resources import YOUTUBE_CHANNELS, GLOBAL_PLATFORMS, DOCUMENTATION_SITES

    cache_key = f"resources_{topic}"
    if cache_key not in st.session_state:
        with st.spinner("Loading resources..."):
            result = api_post("/agent", {
                "action": "find_resources",
                "user_id": user_id,
                "payload": {"topic": topic},
            })
        st.session_state[cache_key] = result.get("data", {}).get("resources", {}) if result.get("success") else {}

    resources = st.session_state[cache_key]

    st.markdown("### 🌐 Top Learning Platforms")
    for platform in GLOBAL_PLATFORMS:
        render_resource_card(platform, "learning_platforms")

    st.markdown("---")
    st.markdown("### 📺 Recommended YouTube Channels")
    cols = st.columns(2)
    for i, ch in enumerate(YOUTUBE_CHANNELS):
        with cols[i % 2]:
            render_youtube_channel_card(ch["name"], ch["url"], ch["description"], ch.get("emoji", "📺"))

    st.markdown("---")
    st.markdown(f"### 📚 Resources for **{topic}**")

    category_labels = {
        "videos": "🎬 YouTube Videos",
        "official_docs": "📄 Official Documentation",
        "architecture_blogs": "📝 Architecture Blogs & Articles",
        "github_repos": "💻 GitHub Repositories",
        "documentation": "📖 Reference Documentation",
        "learning_platforms": "🌐 Learning Platforms",
        "youtube_channels": "📺 YouTube Channels",
    }

    shown = False
    for category, items in resources.items():
        if category in ("learning_platforms", "youtube_channels", "documentation"):
            continue
        if items and isinstance(items, list):
            shown = True
            st.markdown(f"#### {category_labels.get(category, category.replace('_', ' ').title())}")
            for item in items:
                render_resource_card(item, category)

    if not shown:
        st.info("Topic-specific resources loading... Click refresh below.")

    if st.button("🔄 Refresh Resources", key="res_refresh"):
        del st.session_state[cache_key]
        st.rerun()


def _render_revision_tab(user_id, topic):
    st.markdown("**Generate study materials for quick revision:**")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📇 Flashcards", key="flash_btn", use_container_width=True):
            with st.spinner("Generating flashcards..."):
                result = api_post("/agent", {
                    "action": "flashcards",
                    "user_id": user_id,
                    "payload": {"topic": topic},
                })
            if result.get("success"):
                cards = result.get("data", {}).get("flashcards", [])
                st.session_state.flashcards = cards
            else:
                st.error(result.get("error", "Failed to generate flashcards"))

    with col2:
        if st.button("📋 Cheat Sheet", key="cheat_btn", use_container_width=True):
            with st.spinner("Generating cheat sheet..."):
                result = api_post("/agent", {
                    "action": "cheat_sheet",
                    "user_id": user_id,
                    "payload": {"topic": topic},
                })
            if result.get("success"):
                st.session_state.cheat_sheet = result.get("data", {}).get("cheat_sheet", "")
            else:
                st.error(result.get("error", "Failed to generate cheat sheet"))

    with col3:
        if st.button("📝 Revision Notes", key="rev_btn", use_container_width=True):
            with st.spinner("Generating revision notes..."):
                result = api_post("/agent", {
                    "action": "revision",
                    "user_id": user_id,
                    "payload": {"topic": topic},
                })
            if result.get("success"):
                st.session_state.revision_notes = result.get("data", {}).get("notes", "")
            else:
                st.error(result.get("error", "Failed to generate notes"))

    if st.session_state.get("flashcards"):
        st.markdown("### 📇 Flashcards")
        for card in st.session_state.flashcards:
            with st.expander(f"❓ {card.get('front', '')}"):
                st.markdown(f"**Answer:** {card.get('back', '')}")

    if st.session_state.get("cheat_sheet"):
        st.markdown("### 📋 Cheat Sheet")
        st.markdown(st.session_state.cheat_sheet)

    if st.session_state.get("revision_notes"):
        st.markdown("### 📝 Revision Notes")
        st.markdown(st.session_state.revision_notes)
