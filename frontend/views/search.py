"""Search page — instant local + API search."""

import streamlit as st
from frontend.components.shared import render_footer
from frontend.utils.session import api_post, navigate_to
from resources.topic_catalog import TOPIC_CATALOG


def _local_search(query: str) -> list:
    q = query.lower().strip()
    results = []
    for topic in TOPIC_CATALOG:
        name = topic["name"].lower()
        tags = topic.get("tags", [])
        category = topic.get("category", "").lower()
        if q in name or q in category or any(q in t for t in tags):
            results.append(topic)
    return results[:12]


def show():
    st.markdown('<div class="section-title">🔍 Search System Design Concepts</div>', unsafe_allow_html=True)
    st.markdown(
        '<p style="color:var(--text-secondary);">Search any topic — Load Balancer, Kafka, DNS, Microservices, and more.</p>',
        unsafe_allow_html=True,
    )

    query = st.text_input(
        "Search",
        value=st.session_state.get("search_query", ""),
        placeholder="e.g., load balancer, kafka, caching",
        label_visibility="collapsed",
    )

    if not query:
        st.markdown("**Popular searches:**")
        cols = st.columns(4)
        popular = ["Load Balancer", "Redis", "Kafka", "DNS", "Microservices", "CDN", "Caching", "Sharding"]
        for i, term in enumerate(popular):
            with cols[i % 4]:
                if st.button(term, key=f"pop_{term}", use_container_width=True):
                    st.session_state.search_query = term
        if st.session_state.get("search_query"):
            query = st.session_state.search_query
        else:
            render_footer()
            return

    results = _local_search(query)

    if not results:
        with st.spinner("Searching..."):
            api_result = api_post("/search", {"query": query})
        if api_result.get("success"):
            api_results = api_result.get("data", {}).get("results", [])
            if isinstance(api_results, str):
                st.info(api_results)
            elif isinstance(api_results, list):
                results = api_results

    if results:
        st.markdown(f"**Found {len(results)} result(s) for \"{query}\"**")
        for i, item in enumerate(results):
            if isinstance(item, dict):
                name = item.get("name", "Unknown")
                slug = item.get("slug", name.lower().replace(" ", "-"))
                category = item.get("category", "general")
                desc = item.get("description", f"Learn about {name} in system design.")
                st.markdown(f"""
                <div class="glass-card">
                    <div style="font-weight:600;font-size:1.1rem;">📖 {name}</div>
                    <div style="color:var(--text-secondary);font-size:0.85rem;">{category.title()}</div>
                    <div style="margin-top:6px;font-size:0.9rem;">{desc}</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"Start Learning →", key=f"search_{slug}_{i}", use_container_width=True):
                    navigate_to("topic", current_topic=slug)
    else:
        st.warning(f"No results for \"{query}\". Try: load balancer, cache, dns, kafka")

    render_footer()
