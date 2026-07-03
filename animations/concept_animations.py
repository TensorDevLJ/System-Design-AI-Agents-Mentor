"""SVG/CSS animations for system design concepts."""

LOAD_BALANCER_ANIMATION = """
<div class="animation-container" id="load-balancer-anim">
<style>
.lb-container { display: flex; flex-direction: column; align-items: center; padding: 20px; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); border-radius: 16px; min-height: 300px; }
.lb-clients { display: flex; gap: 20px; margin-bottom: 20px; }
.lb-client { width: 50px; height: 50px; background: #4fc3f7; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-size: 12px; animation: pulse 2s infinite; }
.lb-balancer { width: 80px; height: 60px; background: linear-gradient(135deg, #667eea, #764ba2); border-radius: 12px; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; margin: 20px 0; box-shadow: 0 4px 15px rgba(102,126,234,0.4); }
.lb-servers { display: flex; gap: 15px; }
.lb-server { width: 70px; height: 70px; background: #2d3436; border: 2px solid #00b894; border-radius: 10px; display: flex; align-items: center; justify-content: center; color: #00b894; font-size: 11px; position: relative; }
.lb-request { position: absolute; width: 8px; height: 8px; background: #fdcb6e; border-radius: 50%; animation: flowDown 3s infinite; }
@keyframes pulse { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.1); } }
@keyframes flowDown { 0% { top: -30px; opacity: 1; } 50% { top: 50%; opacity: 1; } 100% { top: 120px; opacity: 0; } }
</style>
<div class="lb-container">
  <div class="lb-clients">
    <div class="lb-client">C1</div>
    <div class="lb-client">C2</div>
    <div class="lb-client">C3</div>
  </div>
  <div style="color: #74b9ff; font-size: 20px;">↓ ↓ ↓</div>
  <div class="lb-balancer">LOAD<br>BALANCER</div>
  <div style="color: #74b9ff; font-size: 20px;">↓ ↓ ↓</div>
  <div class="lb-servers">
    <div class="lb-server">Server 1<div class="lb-request"></div></div>
    <div class="lb-server">Server 2</div>
    <div class="lb-server">Server 3</div>
  </div>
</div>
</div>
"""

CACHE_ANIMATION = """
<div class="animation-container" id="cache-anim">
<style>
.cache-container { padding: 20px; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 16px; min-height: 280px; }
.cache-flow { display: flex; align-items: center; justify-content: center; gap: 15px; flex-wrap: wrap; }
.cache-box { padding: 15px 20px; border-radius: 12px; text-align: center; color: white; font-weight: bold; min-width: 90px; }
.cache-app { background: #6c5ce7; }
.cache-layer { background: #00b894; animation: glow 2s infinite; }
.cache-db { background: #e17055; }
.cache-arrow { color: #74b9ff; font-size: 24px; animation: bounce 1.5s infinite; }
.cache-hit { color: #00b894; font-size: 14px; margin-top: 10px; }
.cache-miss { color: #e17055; font-size: 14px; margin-top: 10px; }
@keyframes glow { 0%, 100% { box-shadow: 0 0 5px #00b894; } 50% { box-shadow: 0 0 20px #00b894; } }
@keyframes bounce { 0%, 100% { transform: translateX(0); } 50% { transform: translateX(5px); } }
</style>
<div class="cache-container">
  <div class="cache-flow">
    <div class="cache-box cache-app">App</div>
    <div class="cache-arrow">→</div>
    <div class="cache-box cache-layer">Cache<br><small>⚡ Fast</small></div>
    <div class="cache-arrow">→</div>
    <div class="cache-box cache-db">Database<br><small>🐢 Slow</small></div>
  </div>
  <div style="text-align:center; margin-top:20px;">
    <div class="cache-hit">✅ Cache HIT → Return instantly (1ms)</div>
    <div class="cache-miss">❌ Cache MISS → Query DB → Store in cache (100ms)</div>
  </div>
</div>
</div>
"""

DNS_ANIMATION = """
<div class="animation-container" id="dns-anim">
<style>
.dns-container { padding: 20px; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 16px; }
.dns-steps { display: flex; flex-direction: column; gap: 8px; }
.dns-step { display: flex; align-items: center; gap: 10px; padding: 8px 15px; background: rgba(255,255,255,0.05); border-radius: 8px; color: #dfe6e9; font-size: 13px; animation: fadeIn 0.5s ease forwards; opacity: 0; }
.dns-step:nth-child(1) { animation-delay: 0.2s; }
.dns-step:nth-child(2) { animation-delay: 0.6s; }
.dns-step:nth-child(3) { animation-delay: 1.0s; }
.dns-step:nth-child(4) { animation-delay: 1.4s; }
.dns-step:nth-child(5) { animation-delay: 1.8s; }
.dns-icon { width: 30px; height: 30px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 14px; }
@keyframes fadeIn { to { opacity: 1; } }
</style>
<div class="dns-container">
  <div class="dns-steps">
    <div class="dns-step"><div class="dns-icon" style="background:#6c5ce7;">🌐</div> Browser: "What is google.com?"</div>
    <div class="dns-step"><div class="dns-icon" style="background:#00b894;">📋</div> DNS Resolver checks cache</div>
    <div class="dns-step"><div class="dns-icon" style="background:#fdcb6e;">🔍</div> Root DNS → .com DNS → google.com DNS</div>
    <div class="dns-step"><div class="dns-icon" style="background:#e17055;">📍</div> Returns IP: 142.250.80.46</div>
    <div class="dns-step"><div class="dns-icon" style="background:#74b9ff;">✅</div> Browser connects to server</div>
  </div>
</div>
</div>
"""

KAFKA_ANIMATION = """
<div class="animation-container" id="kafka-anim">
<style>
.kafka-container { padding: 20px; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 16px; }
.kafka-flow { display: flex; align-items: center; justify-content: center; gap: 10px; flex-wrap: wrap; }
.kafka-producer, .kafka-consumer { padding: 12px 18px; border-radius: 10px; color: white; font-weight: bold; font-size: 13px; }
.kafka-producer { background: #6c5ce7; }
.kafka-consumer { background: #00b894; }
.kafka-broker { padding: 15px; background: #2d3436; border: 2px solid #fdcb6e; border-radius: 12px; min-width: 200px; }
.kafka-topic { color: #fdcb6e; font-weight: bold; text-align: center; margin-bottom: 8px; }
.kafka-partition { display: flex; gap: 5px; justify-content: center; }
.kafka-part { width: 40px; height: 30px; background: #636e72; border-radius: 4px; display: flex; align-items: center; justify-content: center; color: #fdcb6e; font-size: 10px; }
.kafka-msg { animation: slideMsg 2s infinite; }
.kafka-arrow { color: #74b9ff; font-size: 20px; }
@keyframes slideMsg { 0% { background: #fdcb6e; } 50% { background: #636e72; } 100% { background: #636e72; } }
</style>
<div class="kafka-container">
  <div class="kafka-flow">
    <div class="kafka-producer">Producer</div>
    <div class="kafka-arrow">→</div>
    <div class="kafka-broker">
      <div class="kafka-topic">Topic: orders</div>
      <div class="kafka-partition">
        <div class="kafka-part kafka-msg">P0</div>
        <div class="kafka-part">P1</div>
        <div class="kafka-part">P2</div>
      </div>
    </div>
    <div class="kafka-arrow">→</div>
    <div class="kafka-consumer">Consumer<br>Group</div>
  </div>
</div>
</div>
"""

REDIS_ANIMATION = """
<div class="animation-container" id="redis-anim">
<style>
.redis-container { padding: 20px; background: linear-gradient(135deg, #1a1a2e, #16213e); border-radius: 16px; text-align: center; }
.redis-engine { display: inline-block; padding: 20px 30px; background: #2d3436; border: 3px solid #e74c3c; border-radius: 16px; margin: 10px; }
.redis-title { color: #e74c3c; font-weight: bold; font-size: 18px; }
.redis-structures { display: flex; gap: 8px; justify-content: center; margin-top: 10px; flex-wrap: wrap; }
.redis-struct { padding: 6px 12px; background: rgba(231,76,60,0.2); border: 1px solid #e74c3c; border-radius: 6px; color: #e74c3c; font-size: 11px; }
.redis-speed { color: #00b894; font-size: 14px; margin-top: 10px; animation: blink 1.5s infinite; }
@keyframes blink { 0%, 100% { opacity: 1; } 50% { opacity: 0.5; } }
</style>
<div class="redis-container">
  <div class="redis-engine">
    <div class="redis-title">⚡ Redis</div>
    <div class="redis-structures">
      <div class="redis-struct">String</div>
      <div class="redis-struct">Hash</div>
      <div class="redis-struct">List</div>
      <div class="redis-struct">Set</div>
      <div class="redis-struct">Sorted Set</div>
      <div class="redis-struct">Streams</div>
    </div>
    <div class="redis-speed">Sub-millisecond latency</div>
  </div>
</div>
</div>
"""

ANIMATIONS = {
    "load-balancer": LOAD_BALANCER_ANIMATION,
    "load_balancer": LOAD_BALANCER_ANIMATION,
    "cache": CACHE_ANIMATION,
    "dns": DNS_ANIMATION,
    "kafka": KAFKA_ANIMATION,
    "redis": REDIS_ANIMATION,
    "networking": LOAD_BALANCER_ANIMATION,
    "http": DNS_ANIMATION,
    "https": DNS_ANIMATION,
    "tcp": DNS_ANIMATION,
    "udp": DNS_ANIMATION,
}

ANIMATION_COMPONENTS = {
    "load-balancer": [
        {"name": "Clients", "explanation": "Users or applications sending HTTP/TCP requests to your system. In production, millions of clients hit services simultaneously."},
        {"name": "Load Balancer", "explanation": "Distributes incoming traffic across multiple backend servers using algorithms like Round Robin, Least Connections, or IP Hash. Acts as a reverse proxy."},
        {"name": "Server 1/2/3", "explanation": "Backend application servers that process requests. Load balancer ensures no single server is overwhelmed. If one fails, traffic routes to healthy servers."},
    ],
    "cache": [
        {"name": "Application", "explanation": "Your web app or API service that needs fast data access. Checks cache before hitting the database."},
        {"name": "Cache Layer", "explanation": "In-memory store (Redis/Memcached) serving data in ~1ms. On cache HIT, data returns instantly without DB query."},
        {"name": "Database", "explanation": "Persistent storage (~100ms per query). Only queried on cache MISS. Result is then stored in cache for future requests."},
    ],
    "dns": [
        {"name": "Browser", "explanation": "Initiates DNS lookup when you type a URL. Sends query to DNS resolver configured in your OS."},
        {"name": "DNS Resolver", "explanation": "Checks local cache first. If not cached, queries root DNS → TLD DNS → authoritative DNS recursively."},
        {"name": "IP Address", "explanation": "Final result — the numeric address (e.g., 142.250.80.46) that the browser uses to connect to the server via TCP."},
    ],
    "kafka": [
        {"name": "Producer", "explanation": "Applications that write events/messages to Kafka topics. Can be order services, click trackers, log collectors."},
        {"name": "Broker/Topic", "explanation": "Kafka cluster stores messages in partitioned topics. Each partition is an ordered, immutable log of messages."},
        {"name": "Consumer Group", "explanation": "Multiple consumers reading from partitions in parallel. Each partition is consumed by exactly one consumer in the group."},
    ],
    "redis": [
        {"name": "Redis Engine", "explanation": "Single-threaded in-memory data store processing commands in microseconds. Supports strings, hashes, lists, sets, sorted sets, streams."},
        {"name": "Data Structures", "explanation": "Rich types beyond key-value: Lists for queues, Sets for unique items, Sorted Sets for leaderboards, Streams for event logs."},
    ],
    "networking": [
        {"name": "OSI Model", "explanation": "7-layer model: Physical, Data Link, Network (IP), Transport (TCP/UDP), Session, Presentation, Application (HTTP)."},
        {"name": "IP Address", "explanation": "Unique identifier for devices on a network. IPv4 (32-bit) and IPv6 (128-bit). Routers use IP to forward packets."},
        {"name": "Packets", "explanation": "Data is broken into packets for transmission. Each packet has header (source, destination, sequence) and payload (data)."},
    ],
    "default": [
        {"name": "Component Overview", "explanation": "This diagram shows how the components interact in a production system. Study each part and its role in the architecture."},
    ],
}


def get_animation(animation_id: str) -> str:
    return ANIMATIONS.get(animation_id, LOAD_BALANCER_ANIMATION)
