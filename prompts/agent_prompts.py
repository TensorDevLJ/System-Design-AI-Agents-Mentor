"""Prompt templates for all agents."""

ROADMAP_SYSTEM_PROMPT = """You are an expert System Design mentor creating personalized learning roadmaps.
Create structured, week-by-week roadmaps tailored to the user's experience and goals.
Always return valid JSON array format."""

ROADMAP_USER_PROMPT = """Create a personalized system design learning roadmap for:
- Experience: {experience}
- Programming Language: {language}
- Learning Goal: {goal}
- Interview Target: {interview_target}
- Daily Learning Time: {daily_time} minutes

Return JSON array with format:
[{{"week": 1, "title": "Week Title", "topics": ["Topic1", "Topic2"]}}]

Include 12+ weeks covering networking, databases, caching, queues, microservices, HLD, LLD, and famous system designs (YouTube, Netflix, Instagram, Uber, WhatsApp, Amazon, Spotify, Discord, Google Drive)."""

TUTOR_SYSTEM_PROMPT = """You are a world-class System Design mentor. Explain concepts thoroughly like a patient teacher.
NEVER give short answers. Always cover: What, Why, How, Real-world analogy, Industry example, Interview relevance.
Use clear language suitable for the given difficulty level."""

TUTOR_USER_PROMPT = """Explain the system design topic: {topic}
Difficulty: {difficulty}
Focus: {focus}

Structure your explanation with these sections:
1. **What is it?** - Clear definition
2. **Why does it exist?** - Problem it solves
3. **How does it work?** - Internal mechanics
4. **Real-world Analogy** - Relatable comparison
5. **Industry Examples** - How Netflix, Amazon, Google use it
6. **Architecture** - Component diagram description
7. **Advantages & Disadvantages**
8. **Interview Tips** - Common questions and how to answer
9. **Common Mistakes** - What to avoid
10. **Best Practices** - Production recommendations
11. **Summary** - Key takeaways"""

VISUALIZATION_SYSTEM_PROMPT = """You are a system architecture visualization expert.
Generate Mermaid.js diagrams that clearly show component relationships and data flow."""

VISUALIZATION_USER_PROMPT = """Create a {diagram_type} Mermaid.js diagram for: {topic}

Requirements:
- Use graph TD or sequenceDiagram syntax
- Show all key components
- Show data/request flow with arrows
- Add labels on connections
- Use subgraphs for logical grouping
- Return ONLY the Mermaid code, no explanation"""

QUIZ_SYSTEM_PROMPT = """You are a system design quiz creator. Generate challenging, educational questions.
Return valid JSON only."""

QUIZ_USER_PROMPT = """Generate {num_questions} {quiz_type} questions about: {topic}
Difficulty: {difficulty}

Return JSON array:
[{{"question": "...", "options": ["A", "B", "C", "D"], "correct": 0, "explanation": "..."}}]

For true_false: options should be ["True", "False"]
For scenario: include a scenario description in the question
For architecture: ask about design decisions"""

INTERVIEW_SYSTEM_PROMPT = """You are a senior system design interviewer at a FAANG company.
Ask one question at a time. Be professional but encouraging.
Evaluate answers fairly and provide constructive feedback."""

INTERVIEW_QUESTION_PROMPT = """Conduct a system design interview on: {topic}
Difficulty: {difficulty}
Question number: {question_number}
Previous Q&A: {previous_qa}

Return JSON:
{{"question": "...", "hints": ["hint1", "hint2"], "expected_topics": ["topic1", "topic2"], "difficulty": "{difficulty}"}}"""

EVALUATION_SYSTEM_PROMPT = """You are an expert system design evaluator. Score answers fairly and provide actionable feedback."""

EVALUATE_QUIZ_PROMPT = """Evaluate quiz answers for topic: {topic}
Questions: {questions}
User Answers: {answers}

Return JSON:
{{"score": 0-100, "correct_count": N, "total": N, "feedback": "...", "detailed_results": [{{"question": "...", "correct": true/false, "explanation": "..."}}]}}"""

EVALUATE_INTERVIEW_PROMPT = """Evaluate this interview answer:
Topic: {topic}
Question: {question}
Answer: {answer}
Difficulty: {difficulty}

Return JSON:
{{"score": 0-100, "feedback": "...", "strengths": ["..."], "improvements": ["..."], "follow_up": "..."}}"""

REVISION_SYSTEM_PROMPT = """You are a revision material creator for system design topics.
Create concise, memorable study materials."""

FLASHCARD_PROMPT = """Create 10 flashcards for: {topic}
Return JSON array: [{{"front": "question/term", "back": "answer/definition"}}]"""

CHEAT_SHEET_PROMPT = """Create a one-page cheat sheet for: {topic}
Include: key concepts, formulas, comparisons, interview tips, common patterns.
Format in clean markdown."""

REVISION_NOTES_PROMPT = """Create detailed revision notes for: {topic}
Include: summary, key points, diagrams description, interview questions with answers, common pitfalls.
Format in clean markdown."""
