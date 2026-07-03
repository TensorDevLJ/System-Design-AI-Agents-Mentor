"""Application-wide constants."""

from enum import Enum


class TaskType(str, Enum):
    TUTOR = "tutor"
    QUIZ = "quiz"
    ROADMAP = "roadmap"
    VISUALIZATION = "visualization"
    INTERVIEW = "interview"
    EVALUATION = "evaluation"
    REPORT = "report"
    SEARCH = "search"
    MOTIVATION = "motivation"
    RESOURCE = "resource"
    REVISION = "revision"
    PLANNER = "planner"
    COORDINATOR = "coordinator"


class AgentType(str, Enum):
    COORDINATOR = "coordinator"
    ROADMAP = "roadmap"
    TUTOR = "tutor"
    VISUALIZATION = "visualization"
    QUIZ = "quiz"
    INTERVIEW = "interview"
    PROGRESS = "progress"
    MOTIVATION = "motivation"
    RESOURCE = "resource"
    REPORT = "report"
    EMAIL = "email"
    SEARCH = "search"
    EVALUATION = "evaluation"
    PLANNER = "planner"
    REVISION = "revision"


class DifficultyLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class TopicStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"


class QuizType(str, Enum):
    MCQ = "mcq"
    SCENARIO = "scenario"
    CODING = "coding"
    ARCHITECTURE = "architecture"
    TRUE_FALSE = "true_false"


# XP rewards
XP_LESSON_COMPLETE = 50
XP_QUIZ_PASS = 30
XP_QUIZ_PERFECT = 50
XP_INTERVIEW_COMPLETE = 40
XP_DAILY_STREAK = 10
XP_ACHIEVEMENT = 100

# Level thresholds (cumulative XP)
LEVEL_THRESHOLDS = [
    0, 100, 300, 600, 1000, 1500, 2200, 3000, 4000, 5200,
    6600, 8200, 10000, 12000, 14500, 17500, 21000, 25000, 30000, 36000,
]

# Motivational messages
MOTIVATION_MESSAGES = [
    "Excellent work! You're mastering system design!",
    "You're improving every day! Keep it up!",
    "Fantastic progress! Another concept conquered!",
    "Another milestone completed! You're unstoppable!",
    "Keep your streak alive! Consistency is key!",
    "Congratulations on finishing today's lesson!",
    "Your dedication to learning is inspiring!",
    "One step closer to acing that interview!",
    "Brilliant! You're building real expertise!",
    "Outstanding! System design is becoming second nature!",
]

# Default roadmap template weeks
DEFAULT_ROADMAP_WEEKS = [
    {
        "week": 1,
        "title": "Networking Fundamentals",
        "topics": ["Networking", "HTTP", "HTTPS", "TCP", "UDP", "DNS"],
    },
    {
        "week": 2,
        "title": "Load Balancing & Caching",
        "topics": ["Load Balancer", "Cache", "Redis", "Reverse Proxy"],
    },
    {
        "week": 3,
        "title": "Databases",
        "topics": ["Database", "SQL", "NoSQL", "Replication", "Sharding"],
    },
    {
        "week": 4,
        "title": "Message Queues",
        "topics": ["Queues", "Kafka", "RabbitMQ", "Event Driven Architecture"],
    },
    {
        "week": 5,
        "title": "Storage & CDN",
        "topics": ["Storage", "CDN", "Object Storage"],
    },
    {
        "week": 6,
        "title": "Microservices",
        "topics": ["Microservices", "API Gateway", "Authentication"],
    },
    {
        "week": 7,
        "title": "High-Level Design",
        "topics": ["High-Level Design", "Requirements", "Traffic Estimation", "API Design"],
    },
    {
        "week": 8,
        "title": "Low-Level Design",
        "topics": ["Low-Level Design", "OOP", "SOLID", "Design Patterns", "UML"],
    },
    {
        "week": 9,
        "title": "Design: YouTube",
        "topics": ["YouTube System Design"],
    },
    {
        "week": 10,
        "title": "Design: Netflix",
        "topics": ["Netflix System Design"],
    },
    {
        "week": 11,
        "title": "Design: Instagram",
        "topics": ["Instagram System Design"],
    },
    {
        "week": 12,
        "title": "Design: Uber",
        "topics": ["Uber System Design"],
    },
]
