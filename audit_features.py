#!/usr/bin/env python3
"""End-to-end feature audit script."""
import json
import httpx

API = "http://127.0.0.1:8000"
BASE = f"{API}/api/v1"
results = []

def check(name, passed, detail=""):
    status = "✅ WORKING" if passed else "❌ BROKEN"
    results.append({"feature": name, "status": status, "passed": passed, "detail": detail})
    print(f"{status}  {name}")
    if detail and not passed:
        print(f"         → {detail[:200]}")


print("=" * 60)
print("SYSTEM DESIGN AI MENTOR — FEATURE AUDIT")
print("=" * 60)

# ── Infrastructure ──
print("\n📦 INFRASTRUCTURE")
try:
    r = httpx.get(f"{API}/health", timeout=10)
    check("Backend API Health", r.status_code == 200, r.text)
except Exception as e:
    check("Backend API Health", False, str(e))

try:
    r = httpx.get("http://127.0.0.1:8501", timeout=10)
    check("Frontend (Streamlit)", r.status_code == 200)
except Exception as e:
    check("Frontend (Streamlit)", False, str(e))

try:
    r = httpx.get(f"{BASE}/models", timeout=10)
    providers = r.json().get("available_providers", [])
    check("LLM Providers Available", len(providers) > 0, f"Providers: {providers}")
except Exception as e:
    check("LLM Providers Available", False, str(e))

# ── User & Auth ──
print("\n👤 USER MANAGEMENT")
user_id = None
try:
    r = httpx.post(f"{BASE}/users", json={"username": "audit_user"}, timeout=10)
    user_id = r.json().get("user_id")
    check("Create User", user_id is not None, r.text)
except Exception as e:
    check("Create User", False, str(e))

if user_id:
    try:
        r = httpx.get(f"{BASE}/users/{user_id}", timeout=10)
        check("Get User Profile", r.status_code == 200 and r.json().get("username"))
    except Exception as e:
        check("Get User Profile", False, str(e))

# ── Roadmap ──
print("\n🗺️ ROADMAP")
if user_id:
    try:
        r = httpx.post(f"{BASE}/roadmap/{user_id}", json={
            "experience": "beginner", "programming_language": "python",
            "learning_goal": "system design interview", "daily_learning_time": 60
        }, timeout=30)
        data = r.json()
        check("Generate Roadmap", "weeks" in data or "roadmap_id" in data, r.text[:150])
    except Exception as e:
        check("Generate Roadmap", False, str(e))

    try:
        r = httpx.get(f"{BASE}/roadmap/{user_id}", timeout=10)
        check("Get Roadmap", r.status_code == 200 and "topics" in r.json())
    except Exception as e:
        check("Get Roadmap", False, str(e))

# ── Dashboard ──
print("\n📊 DASHBOARD")
if user_id:
    try:
        r = httpx.get(f"{BASE}/dashboard/{user_id}", timeout=10)
        d = r.json()
        check("Dashboard Data", "user" in d and "stats" in d)
        check("Dashboard Topics List", "topics" in d and len(d.get("topics", [])) > 0)
        check("Today's Topic", d.get("today_topic") is not None or d.get("stats", {}).get("completed", 0) > 0)
    except Exception as e:
        check("Dashboard Data", False, str(e))

# ── Topic Content ──
print("\n📖 TOPIC LEARNING")
for slug in ["networking", "load-balancer", "http", "kafka"]:
    try:
        r = httpx.get(f"{BASE}/topics/{slug}", timeout=120)
        d = r.json()
        has_content = bool(d.get("definition")) and "Learn about" not in d.get("definition", "")
        check(f"Topic Content: {slug}", has_content, d.get("definition", "")[:80])
    except Exception as e:
        check(f"Topic Content: {slug}", False, str(e))

# ── AI Tutor ──
print("\n🤖 AI TUTOR")
if user_id:
    try:
        r = httpx.post(f"{BASE}/topics/{user_id}/explain", json={
            "topic": "Load Balancer", "difficulty": "beginner"
        }, timeout=120)
        d = r.json()
        check("AI Tutor Explain", "explanation" in d and len(d.get("explanation", "")) > 50, str(d)[:150])
    except Exception as e:
        check("AI Tutor Explain", False, str(e))

    try:
        r = httpx.post(f"{BASE}/topics/{user_id}/ask", json={
            "topic": "DNS", "question": "What is DNS?", "difficulty": "beginner"
        }, timeout=120)
        d = r.json()
        check("AI Tutor Q&A Chat", "answer" in d and len(d.get("answer", "")) > 30, str(d)[:150])
    except Exception as e:
        check("AI Tutor Q&A Chat", False, str(e))

# ── Quiz ──
print("\n📝 QUIZ")
if user_id:
    try:
        r = httpx.post(f"{BASE}/quiz/{user_id}", json={
            "topic": "Load Balancer", "quiz_type": "mcq", "num_questions": 3
        }, timeout=120)
        d = r.json()
        questions = d.get("data", {}).get("questions", [])
        check("Generate Quiz", d.get("success") and len(questions) > 0, str(d)[:150])
        if questions:
            r2 = httpx.post(f"{BASE}/agent", json={
                "action": "evaluate_quiz", "user_id": user_id,
                "payload": {"topic": "Load Balancer", "questions": questions,
                            "answers": [{"question": questions[0].get("question"), "answer": questions[0].get("options", ["A"])[0]}]}
            }, timeout=120)
            d2 = r2.json()
            check("Evaluate Quiz", d2.get("success"), str(d2)[:150])
    except Exception as e:
        check("Generate Quiz", False, str(e))

# ── Interview ──
print("\n💼 INTERVIEW")
if user_id:
    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "start_interview", "user_id": user_id,
            "payload": {"topic": "Cache", "difficulty": "intermediate"}
        }, timeout=120)
        d = r.json()
        check("Start Mock Interview", d.get("success") and d.get("data", {}).get("question"), str(d)[:150])
    except Exception as e:
        check("Start Mock Interview", False, str(e))

    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "evaluate_interview", "user_id": user_id,
            "payload": {"topic": "Cache", "question": "Explain caching",
                        "answer": "Cache stores frequently accessed data in memory for faster retrieval.",
                        "difficulty": "intermediate"}
        }, timeout=120)
        d = r.json()
        check("Evaluate Interview Answer", d.get("success"), str(d)[:150])
    except Exception as e:
        check("Evaluate Interview Answer", False, str(e))

# ── Search ──
print("\n🔍 SEARCH")
try:
    r = httpx.post(f"{BASE}/search", json={"query": "kafka"}, timeout=30)
    d = r.json()
    results_list = d.get("data", {}).get("results", [])
    check("Search Concepts", d.get("success") and len(results_list) > 0, str(results_list)[:100])
except Exception as e:
    check("Search Concepts", False, str(e))

# ── Resources ──
print("\n📚 RESOURCES")
if user_id:
    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "find_resources", "user_id": user_id,
            "payload": {"topic": "Load Balancer"}
        }, timeout=30)
        d = r.json()
        resources = d.get("data", {}).get("resources", {})
        has_videos = bool(resources.get("videos")) or bool(resources.get("learning_platforms"))
        check("Find Resources", d.get("success") and has_videos, str(list(resources.keys())))
    except Exception as e:
        check("Find Resources", False, str(e))

# ── Revision ──
print("\n🔄 REVISION")
if user_id:
    for action, label in [("flashcards", "Flashcards"), ("cheat_sheet", "Cheat Sheet"), ("revision", "Revision Notes")]:
        try:
            r = httpx.post(f"{BASE}/agent", json={
                "action": action, "user_id": user_id, "payload": {"topic": "DNS"}
            }, timeout=120)
            d = r.json()
            check(f"Generate {label}", d.get("success"), d.get("error", str(d)[:100]))
        except Exception as e:
            check(f"Generate {label}", False, str(e))

# ── Progress & Gamification ──
print("\n🏆 PROGRESS & GAMIFICATION")
if user_id:
    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "track_progress", "user_id": user_id,
            "payload": {"activity_type": "lesson", "xp": 50}
        }, timeout=10)
        check("Track Progress / XP", r.json().get("success"))
    except Exception as e:
        check("Track Progress / XP", False, str(e))

    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "motivate", "user_id": user_id,
            "payload": {"context": "lesson_complete"}
        }, timeout=10)
        check("Motivation Messages", r.json().get("success"))
    except Exception as e:
        check("Motivation Messages", False, str(e))

    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "plan_schedule", "user_id": user_id, "payload": {}
        }, timeout=10)
        check("Daily Schedule Planner", r.json().get("success"))
    except Exception as e:
        check("Daily Schedule Planner", False, str(e))

# ── Reports ──
print("\n📄 REPORTS & EXPORT")
if user_id:
    for fmt in ["pdf", "markdown", "json"]:
        try:
            r = httpx.post(f"{BASE}/reports/{user_id}?format={fmt}", timeout=30)
            check(f"Export Report ({fmt.upper()})", "filepath" in r.json(), r.text[:100])
        except Exception as e:
            check(f"Export Report ({fmt.upper()})", False, str(e))

# ── Email ──
print("\n📧 EMAIL")
if user_id:
    try:
        r = httpx.post(f"{BASE}/email", json={"email": "test@test.com", "user_id": user_id}, timeout=30)
        d = r.json()
        # Will fail without SMTP - that's expected
        smtp_configured = d.get("success", False)
        if not smtp_configured:
            check("Email Report", False, "SMTP not configured in .env (expected if not set up)")
        else:
            check("Email Report", True)
    except Exception as e:
        check("Email Report", False, str(e))

# ── Visualization ──
print("\n🎬 VISUALIZATION")
if user_id:
    try:
        r = httpx.post(f"{BASE}/agent", json={
            "action": "visualize", "user_id": user_id,
            "payload": {"topic": "Load Balancer", "diagram_type": "architecture"}
        }, timeout=120)
        d = r.json()
        check("Generate Diagram (Mermaid)", d.get("success"), str(d)[:150])
    except Exception as e:
        check("Generate Diagram (Mermaid)", False, str(e))

# ── Summary ──
print("\n" + "=" * 60)
passed = sum(1 for r in results if r["passed"])
total = len(results)
print(f"SUMMARY: {passed}/{total} features working ({int(passed/total*100)}%)")
print("=" * 60)

broken = [r for r in results if not r["passed"]]
if broken:
    print("\n❌ NEEDS ATTENTION:")
    for r in broken:
        print(f"  • {r['feature']}: {r['detail'][:100]}")

working = [r for r in results if r["passed"]]
print(f"\n✅ WORKING ({len(working)}):")
for r in working:
    print(f"  • {r['feature']}")
