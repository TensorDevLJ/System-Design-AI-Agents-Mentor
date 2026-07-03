"""Topic content data - structured learning content for each topic."""

TOPIC_CONTENT = {
    "networking": {
        "name": "Networking",
        "slug": "networking",
        "category": "fundamentals",
        "difficulty": "beginner",
        "estimated_time": 40,
        "definition": "Networking is the practice of connecting computers and devices to share data and resources. It forms the foundation of every distributed system, enabling communication between clients, servers, load balancers, databases, and microservices over the internet.",
        "why_it_exists": "Without networking, computers cannot communicate. Every web request, API call, database query, and microservice interaction depends on network protocols. Understanding networking is essential for designing scalable, reliable systems.",
        "analogy": "Think of networking like a postal system — your data is the letter, IP addresses are home addresses, routers are post offices that decide the best route, and protocols (TCP/HTTP) are the rules for how mail is sent and received.",
        "how_it_works": "Data is broken into packets. Each packet has a header (source IP, destination IP, port) and payload. Routers forward packets hop-by-hop across the internet. At the destination, packets are reassembled. TCP ensures reliable delivery; UDP prioritizes speed over reliability.",
        "architecture": "The OSI model has 7 layers: Physical → Data Link → Network (IP) → Transport (TCP/UDP) → Session → Presentation → Application (HTTP/DNS). In practice, engineers focus on Layers 3-7.",
        "industry_examples": {
            "Google": "Operates one of the world's largest networks with custom switches and global fiber infrastructure.",
            "Cloudflare": "Routes 20%+ of all internet traffic through its global edge network.",
            "AWS": "VPC (Virtual Private Cloud) lets customers create isolated networks in the cloud.",
        },
        "types": ["LAN", "WAN", "VPN", "SDN", "CDN Networks"],
        "pros": ["Global connectivity", "Resource sharing", "Scalable communication"],
        "cons": ["Latency over distance", "Security vulnerabilities", "Complexity at scale"],
        "interview_tips": [
            "Explain OSI model layers and which ones matter for system design",
            "Know the difference between TCP and UDP and when to use each",
            "Discuss how DNS, HTTP, and TLS work together in a web request",
        ],
        "common_mistakes": ["Confusing TCP with HTTP", "Ignoring network latency in design", "Not considering bandwidth limits"],
        "best_practices": ["Use connection pooling", "Minimize round trips", "Place services close to users (edge computing)"],
        "summary": "Networking is the backbone of system design. Master TCP/IP, HTTP, DNS, and understand how data flows between components in a distributed system.",
        "animation_id": "networking",
    },
    "load-balancer": {
        "name": "Load Balancer",
        "slug": "load-balancer",
        "category": "infrastructure",
        "difficulty": "intermediate",
        "estimated_time": 45,
        "definition": "A load balancer distributes incoming network traffic across multiple servers to ensure no single server bears too much load.",
        "why_it_exists": "As web applications grow, a single server cannot handle all incoming requests. Load balancers prevent server overload, improve response times, and increase availability.",
        "analogy": "Think of a load balancer like a restaurant host who seats customers at different tables to balance the workload among waiters.",
        "industry_examples": {
            "Netflix": "Uses AWS ELB to distribute billions of streaming requests across thousands of servers globally.",
            "Instagram": "Distributes photo upload and feed requests across multiple application servers.",
            "Amazon": "Routes millions of shopping requests through load balancers during peak events like Prime Day.",
        },
        "types": ["Round Robin", "Least Connections", "IP Hash", "Weighted Round Robin"],
        "pros": ["High availability", "Scalability", "Fault tolerance", "SSL termination"],
        "cons": ["Single point of failure (without redundancy)", "Added latency", "Configuration complexity"],
        "interview_tips": [
            "Always mention health checks",
            "Discuss L4 vs L7 load balancing",
            "Explain session persistence (sticky sessions)",
            "Mention auto-scaling integration",
        ],
        "animation_id": "load_balancer",
    },
    "cache": {
        "name": "Cache",
        "slug": "cache",
        "category": "infrastructure",
        "difficulty": "beginner",
        "estimated_time": 35,
        "definition": "A cache is a high-speed data storage layer that stores a subset of data, typically transient in nature, so that future requests for that data are served up faster.",
        "why_it_exists": "Reading from databases is slow compared to memory. Caching reduces database load and dramatically improves response times.",
        "analogy": "Like keeping your most-used tools on your desk instead of walking to the storage room every time you need them.",
        "industry_examples": {
            "Facebook": "Uses Memcached to cache user profiles, reducing database queries by 90%.",
            "Twitter": "Caches timeline data to serve feeds in milliseconds.",
        },
        "types": ["In-memory Cache", "Distributed Cache", "CDN Cache", "Browser Cache", "Database Cache"],
        "pros": ["Faster response times", "Reduced database load", "Better scalability"],
        "cons": ["Cache invalidation complexity", "Memory cost", "Stale data risk"],
        "interview_tips": [
            "Explain cache-aside vs write-through patterns",
            "Discuss cache eviction policies (LRU, LFU, FIFO)",
            "Mention cache stampede problem",
        ],
        "animation_id": "cache",
    },
    "redis": {
        "name": "Redis",
        "slug": "redis",
        "category": "infrastructure",
        "difficulty": "intermediate",
        "estimated_time": 40,
        "definition": "Redis is an open-source, in-memory data structure store used as a database, cache, message broker, and streaming engine.",
        "why_it_exists": "Applications need sub-millisecond data access. Redis provides in-memory storage with rich data structures and persistence options.",
        "analogy": "Redis is like a super-fast sticky note board that everyone in the office can read and write to instantly.",
        "industry_examples": {
            "Twitter": "Uses Redis for timeline caching and real-time analytics.",
            "GitHub": "Uses Redis for job queues and caching.",
            "Snapchat": "Uses Redis for stories and messaging features.",
        },
        "types": ["String", "Hash", "List", "Set", "Sorted Set", "Streams"],
        "pros": ["Sub-millisecond latency", "Rich data structures", "Pub/Sub messaging", "Persistence options"],
        "cons": ["Memory-bound", "Single-threaded (mostly)", "Data loss risk without persistence"],
        "interview_tips": [
            "Know Redis data structures and use cases",
            "Explain Redis Cluster for horizontal scaling",
            "Discuss Redis vs Memcached trade-offs",
        ],
        "animation_id": "redis",
    },
    "dns": {
        "name": "DNS",
        "slug": "dns",
        "category": "fundamentals",
        "difficulty": "beginner",
        "estimated_time": 30,
        "definition": "The Domain Name System (DNS) translates human-readable domain names into IP addresses that computers use to identify each other.",
        "why_it_exists": "Humans can't remember IP addresses like 142.250.80.46. DNS provides a phonebook for the internet.",
        "analogy": "DNS is like a phone contact list — you search for 'Mom' instead of remembering her phone number.",
        "industry_examples": {
            "Cloudflare": "Operates one of the world's largest DNS networks with 1.1.1.1.",
            "Google": "Runs Google Public DNS (8.8.8.8) serving billions of queries daily.",
        },
        "types": ["Recursive DNS", "Authoritative DNS", "DNS Resolver", "DNS Cache"],
        "pros": ["Human-readable addresses", "Load distribution", "Failover support"],
        "cons": ["DNS propagation delay", "DNS hijacking risk", "Caching issues"],
        "interview_tips": [
            "Explain the full DNS resolution flow",
            "Discuss DNS record types (A, AAAA, CNAME, MX, TXT)",
            "Mention DNS caching at multiple levels",
        ],
        "animation_id": "dns",
    },
    "kafka": {
        "name": "Kafka",
        "slug": "kafka",
        "category": "messaging",
        "difficulty": "advanced",
        "estimated_time": 50,
        "definition": "Apache Kafka is a distributed event streaming platform capable of handling trillions of events per day for real-time data pipelines and streaming analytics.",
        "why_it_exists": "Modern applications need to process massive streams of data in real-time. Kafka provides durable, fault-tolerant message streaming.",
        "analogy": "Kafka is like a postal system for data — messages are written to topics (mailboxes), and consumers pick up their mail at their own pace.",
        "industry_examples": {
            "LinkedIn": "Created Kafka to handle billions of messages daily for activity streams.",
            "Netflix": "Uses Kafka for real-time event processing and recommendations.",
            "Uber": "Uses Kafka for trip data streaming and real-time analytics.",
        },
        "types": ["Topics", "Partitions", "Consumer Groups", "Producers", "Brokers"],
        "pros": ["High throughput", "Fault tolerance", "Scalability", "Durability"],
        "cons": ["Operational complexity", "Not ideal for simple queuing", "Steep learning curve"],
        "interview_tips": [
            "Explain partitions and consumer groups",
            "Discuss exactly-once semantics",
            "Compare Kafka vs RabbitMQ use cases",
        ],
        "animation_id": "kafka",
    },
}


def get_topic_content(slug: str) -> dict:
    """Get structured content for a topic, with fallback for unknown topics."""
    content = TOPIC_CONTENT.get(slug)
    if content:
        return content
    # Generate slug from name if needed
    for key, value in TOPIC_CONTENT.items():
        if value["name"].lower() == slug.lower().replace("-", " "):
            return value
    return {
        "name": slug.replace("-", " ").title(),
        "slug": slug,
        "category": "general",
        "difficulty": "intermediate",
        "estimated_time": 30,
        "definition": f"Learn about {slug.replace('-', ' ').title()} in system design.",
        "why_it_exists": "This concept is fundamental to building scalable systems.",
        "analogy": "Ask the AI Tutor for a personalized analogy!",
        "industry_examples": {},
        "types": [],
        "pros": [],
        "cons": [],
        "interview_tips": [],
        "animation_id": slug,
    }
