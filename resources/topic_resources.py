"""Curated learning resources with YouTube links for all major topics."""

TOPIC_RESOURCES = {
    "networking": {
        "videos": [
            {"title": "Computer Networking Full Course", "url": "https://www.youtube.com/watch?v=qiQR5rTSshw", "description": "FreeCodeCamp networking fundamentals"},
            {"title": "How the Internet Works", "url": "https://www.youtube.com/watch?v=7_LPdttKXPc", "description": "Fireship - Internet in 5 minutes"},
        ],
        "official_docs": [
            {"title": "Cloudflare Learning Center", "url": "https://www.cloudflare.com/learning/network/what-is-computer-networking/", "description": "Networking fundamentals"},
        ],
        "architecture_blogs": [
            {"title": "ByteByteGo - Networking", "url": "https://bytebytego.com/courses/system-design-interview/networking-101", "description": "System design networking guide"},
        ],
    },
    "http": {
        "videos": [
            {"title": "HTTP Crash Course", "url": "https://www.youtube.com/watch?v=iYM2HzFPAG4", "description": "Traversy Media HTTP tutorial"},
            {"title": "HTTP/HTTPS Explained", "url": "https://www.youtube.com/watch?v=duB0FRsaYc8", "description": "PowerCert animated explanation"},
        ],
        "official_docs": [
            {"title": "MDN HTTP Documentation", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP", "description": "Official HTTP reference"},
        ],
    },
    "https": {
        "videos": [
            {"title": "HTTPS Explained", "url": "https://www.youtube.com/watch?v=T4Df5_cojAs", "description": "SSL/TLS and HTTPS explained"},
        ],
        "official_docs": [
            {"title": "Cloudflare - What is HTTPS?", "url": "https://www.cloudflare.com/learning/ssl/what-is-https/", "description": "HTTPS and SSL/TLS guide"},
        ],
    },
    "tcp": {
        "videos": [
            {"title": "TCP vs UDP", "url": "https://www.youtube.com/watch?v=2JYT5f2isg4", "description": "PowerCert TCP vs UDP"},
            {"title": "TCP 3-Way Handshake", "url": "https://www.youtube.com/watch?v=KEj_wUeYj7Y", "description": "TCP handshake explained"},
        ],
        "official_docs": [
            {"title": "RFC 793 - TCP", "url": "https://www.rfc-editor.org/rfc/rfc793", "description": "Official TCP specification"},
        ],
    },
    "udp": {
        "videos": [
            {"title": "TCP vs UDP Explained", "url": "https://www.youtube.com/watch?v=2JYT5f2isg4", "description": "Differences and use cases"},
        ],
    },
    "dns": {
        "videos": [
            {"title": "DNS Explained", "url": "https://www.youtube.com/watch?v=72wnZ_5FcI4", "description": "PowerCert DNS animation"},
            {"title": "How DNS Works", "url": "https://www.youtube.com/watch?v=UVR9lhUGAyU", "description": "Gaurav Sen DNS deep dive"},
        ],
        "official_docs": [
            {"title": "Cloudflare DNS Learning", "url": "https://www.cloudflare.com/learning/dns/", "description": "Comprehensive DNS guide"},
            {"title": "AWS Route 53", "url": "https://docs.aws.amazon.com/route53/", "description": "AWS DNS service docs"},
        ],
    },
    "load-balancer": {
        "videos": [
            {"title": "Load Balancer Explained", "url": "https://www.youtube.com/watch?v=8KpJ8nL0eWg", "description": "Gaurav Sen load balancing"},
            {"title": "System Design - Load Balancer", "url": "https://www.youtube.com/watch?v=K0Ta65MB_ik", "description": "ByteByteGo load balancer"},
        ],
        "official_docs": [
            {"title": "AWS Elastic Load Balancing", "url": "https://docs.aws.amazon.com/elasticloadbalancing/", "description": "Official AWS ELB docs"},
            {"title": "NGINX Load Balancing", "url": "https://docs.nginx.com/nginx/admin-guide/load-balancer/", "description": "NGINX LB guide"},
        ],
        "architecture_blogs": [
            {"title": "ByteByteGo - Load Balancer", "url": "https://bytebytego.com/courses/system-design-interview/load-balancer", "description": "System design guide"},
        ],
    },
    "cache": {
        "videos": [
            {"title": "Caching Explained", "url": "https://www.youtube.com/watch?v=U3RkDLtS7uY", "description": "Gaurav Sen caching"},
            {"title": "System Design - Caching", "url": "https://www.youtube.com/watch?v=U3RkDLtS7uY", "description": "Caching strategies"},
        ],
        "official_docs": [
            {"title": "AWS ElastiCache", "url": "https://docs.aws.amazon.com/elasticache/", "description": "AWS caching service"},
        ],
    },
    "redis": {
        "videos": [
            {"title": "Redis Crash Course", "url": "https://www.youtube.com/watch?v=jgpVdJB2sKQ", "description": "Traversy Media Redis tutorial"},
            {"title": "Redis Explained", "url": "https://www.youtube.com/watch?v=G1rOthIU-uo", "description": "Fireship Redis in 100 seconds"},
        ],
        "official_docs": [
            {"title": "Redis Documentation", "url": "https://redis.io/docs/", "description": "Official Redis docs"},
        ],
        "github_repos": [
            {"title": "Redis", "url": "https://github.com/redis/redis", "description": "Official Redis source"},
        ],
    },
    "reverse-proxy": {
        "videos": [
            {"title": "Reverse Proxy vs Load Balancer", "url": "https://www.youtube.com/watch?v=4NB4NDkGoNg", "description": "Gaurav Sen comparison"},
        ],
        "official_docs": [
            {"title": "NGINX Reverse Proxy", "url": "https://docs.nginx.com/nginx/admin-guide/web-server/reverse-proxy/", "description": "NGINX reverse proxy guide"},
        ],
    },
    "database": {
        "videos": [
            {"title": "SQL vs NoSQL", "url": "https://www.youtube.com/watch?v=ZS_kXvOvqQ8", "description": "Fireship SQL vs NoSQL"},
            {"title": "Database Sharding", "url": "https://www.youtube.com/watch?v=5faMjKuB9bc", "description": "Gaurav Sen sharding"},
        ],
    },
    "sql": {
        "videos": [
            {"title": "SQL Full Course", "url": "https://www.youtube.com/watch?v=HXV3zeQKqGY", "description": "FreeCodeCamp SQL course"},
        ],
        "official_docs": [
            {"title": "PostgreSQL Docs", "url": "https://www.postgresql.org/docs/", "description": "PostgreSQL documentation"},
        ],
    },
    "nosql": {
        "videos": [
            {"title": "NoSQL Explained", "url": "https://www.youtube.com/watch?v=ZS_kXvOvqQ8", "description": "NoSQL databases overview"},
        ],
    },
    "replication": {
        "videos": [
            {"title": "Database Replication", "url": "https://www.youtube.com/watch?v=geTTfXU1iZ4", "description": "Gaurav Sen replication"},
        ],
    },
    "sharding": {
        "videos": [
            {"title": "Database Sharding Explained", "url": "https://www.youtube.com/watch?v=5faMjKuB9bc", "description": "Sharding strategies"},
        ],
    },
    "kafka": {
        "videos": [
            {"title": "Apache Kafka in 5 minutes", "url": "https://www.youtube.com/watch?v=aj9RXysH-9U", "description": "Confluent Kafka overview"},
            {"title": "Kafka Crash Course", "url": "https://www.youtube.com/watch?v=aj9RXysH-9U", "description": "Kafka fundamentals"},
        ],
        "official_docs": [
            {"title": "Apache Kafka Documentation", "url": "https://kafka.apache.org/documentation/", "description": "Official Kafka docs"},
        ],
        "github_repos": [
            {"title": "Apache Kafka", "url": "https://github.com/apache/kafka", "description": "Official Kafka source"},
        ],
    },
    "rabbitmq": {
        "videos": [
            {"title": "RabbitMQ Tutorial", "url": "https://www.youtube.com/watch?v=deG25y_r6OY", "description": "RabbitMQ message queues"},
        ],
        "official_docs": [
            {"title": "RabbitMQ Documentation", "url": "https://www.rabbitmq.com/documentation.html", "description": "Official RabbitMQ docs"},
        ],
    },
    "queues": {
        "videos": [
            {"title": "Message Queues Explained", "url": "https://www.youtube.com/watch?v=oUJbuFMyBDk", "description": "Gaurav Sen message queues"},
        ],
    },
    "cdn": {
        "videos": [
            {"title": "CDN Explained", "url": "https://www.youtube.com/watch?v=Bsq5cKkS33I", "description": "Gaurav Sen CDN"},
        ],
        "official_docs": [
            {"title": "Cloudflare CDN", "url": "https://www.cloudflare.com/learning/cdn/what-is-a-cdn/", "description": "What is a CDN"},
        ],
    },
    "microservices": {
        "videos": [
            {"title": "Microservices Explained", "url": "https://www.youtube.com/watch?v=rv4LlmLmVWk", "description": "Gaurav Sen microservices"},
            {"title": "Monolith vs Microservices", "url": "https://www.youtube.com/watch?v=GBTdnfD6s5Q", "description": "Architecture comparison"},
        ],
        "official_docs": [
            {"title": "Microservices.io", "url": "https://microservices.io/", "description": "Patterns by Chris Richardson"},
        ],
    },
    "api-gateway": {
        "videos": [
            {"title": "API Gateway Explained", "url": "https://www.youtube.com/watch?v=6vG_amA0ThM", "description": "Gaurav Sen API gateway"},
        ],
        "official_docs": [
            {"title": "AWS API Gateway", "url": "https://docs.aws.amazon.com/apigateway/", "description": "AWS API Gateway docs"},
        ],
    },
    "authentication": {
        "videos": [
            {"title": "OAuth 2.0 Explained", "url": "https://www.youtube.com/watch?v=ZV5yTm4pT8g", "description": "OAuth 2.0 and OpenID Connect"},
            {"title": "JWT Authentication", "url": "https://www.youtube.com/watch?v=7Q17ubqLfaM", "description": "JWT explained"},
        ],
    },
    "high-level-design": {
        "videos": [
            {"title": "System Design Interview", "url": "https://www.youtube.com/watch?v=UzLMhqg3_Wc", "description": "Gaurav Sen HLD walkthrough"},
            {"title": "System Design Basics", "url": "https://www.youtube.com/watch?v=xpDnVSmNFX0", "description": "ByteByteGo system design"},
        ],
    },
    "low-level-design": {
        "videos": [
            {"title": "SOLID Principles", "url": "https://www.youtube.com/watch?v=pTB3E4jgIEE", "description": "Fireship SOLID in 100 seconds"},
            {"title": "Design Patterns", "url": "https://www.youtube.com/watch?v=NU_1StN5Tkk", "description": "Design patterns overview"},
        ],
    },
    "youtube-system-design": {
        "videos": [
            {"title": "Design YouTube - System Design", "url": "https://www.youtube.com/watch?v=jPKTo1iGQiE", "description": "Gaurav Sen YouTube design"},
            {"title": "YouTube System Design", "url": "https://www.youtube.com/watch?v=DHvRnyZdQyE", "description": "ByteByteGo YouTube"},
        ],
    },
    "netflix-system-design": {
        "videos": [
            {"title": "Design Netflix", "url": "https://www.youtube.com/watch?v=psQzyFfsUG4", "description": "Gaurav Sen Netflix design"},
        ],
    },
    "instagram-system-design": {
        "videos": [
            {"title": "Design Instagram", "url": "https://www.youtube.com/watch?v=VJpfO5K0WEI", "description": "Gaurav Sen Instagram design"},
        ],
    },
    "uber-system-design": {
        "videos": [
            {"title": "Design Uber", "url": "https://www.youtube.com/watch?v=umWjZ8a0l3M", "description": "Gaurav Sen Uber design"},
        ],
    },
    "rate-limiter": {
        "videos": [
            {"title": "Rate Limiting Explained", "url": "https://www.youtube.com/watch?v=FU6VtI0C5-0", "description": "Gaurav Sen rate limiting"},
        ],
    },
    "circuit-breaker": {
        "videos": [
            {"title": "Circuit Breaker Pattern", "url": "https://www.youtube.com/watch?v=5_B1yqlgUH4", "description": "Microservices resilience patterns"},
        ],
    },
    "storage": {
        "videos": [
            {"title": "Object Storage Explained", "url": "https://www.youtube.com/watch?v=wfq4lnYqgmU", "description": "S3 and object storage"},
        ],
        "official_docs": [
            {"title": "AWS S3 Documentation", "url": "https://docs.aws.amazon.com/s3/", "description": "Amazon S3 docs"},
        ],
    },
    "event-driven-architecture": {
        "videos": [
            {"title": "Event Driven Architecture", "url": "https://www.youtube.com/watch?v=SToHZ0m1Pd8", "description": "EDA explained"},
        ],
    },
}


def get_resources_for_topic(topic: str) -> dict:
    """Get resources for a topic by slug or name."""
    slug = topic.lower().replace(" ", "-").replace("_", "-")
    if slug in TOPIC_RESOURCES:
        return TOPIC_RESOURCES[slug]
    # Partial match
    for key, resources in TOPIC_RESOURCES.items():
        if key in slug or slug in key:
            return resources
    return {}
