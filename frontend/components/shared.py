"""Shared UI helpers."""

import re

import streamlit as st

BRAND_FOOTER = "Built with love by likhithajagadeesh"


def render_footer():
    st.markdown("---")
    st.markdown(
        f'<div style="text-align:center;color:var(--text-secondary);padding:16px 0;font-size:0.9rem;">'
        f"❤️ {BRAND_FOOTER}"
        f"</div>",
        unsafe_allow_html=True,
    )


def youtube_thumbnail(url: str) -> str:
    """Extract YouTube video ID and return thumbnail URL."""
    patterns = [
        r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})",
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return f"https://img.youtube.com/vi/{match.group(1)}/mqdefault.jpg"
    return ""


def is_youtube_url(url: str) -> bool:
    return "youtube.com" in url or "youtu.be" in url


def render_resource_card(item: dict, category: str = ""):
    """Render a resource as a rich card with thumbnail for YouTube links."""
    title = item.get("title", "Resource")
    url = item.get("url", "#")
    desc = item.get("description", "")
    source = item.get("source", "")
    thumb = item.get("thumbnail", "")

    if not thumb and is_youtube_url(url):
        thumb = youtube_thumbnail(url)

    if thumb:
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown(
                f'<a href="{url}" target="_blank">'
                f'<img src="{thumb}" style="width:100%;border-radius:10px;border:1px solid rgba(255,255,255,0.1);">'
                f"</a>",
                unsafe_allow_html=True,
            )
        with col2:
            st.markdown(f"**[{title}]({url})**")
            if source:
                st.caption(f"📺 {source}")
            if desc:
                st.markdown(f'<span style="color:var(--text-secondary);font-size:0.9rem;">{desc}</span>', unsafe_allow_html=True)
            st.markdown(f"[Open link →]({url})")
    else:
        icon = "📄"
        if category == "videos":
            icon = "🎬"
        elif category == "official_docs":
            icon = "📄"
        elif category == "architecture_blogs":
            icon = "📝"
        elif category == "github_repos":
            icon = "💻"
        elif category == "learning_platforms":
            icon = "🌐"
        st.markdown(
            f'<div class="glass-card" style="margin:6px 0;">'
            f'<div style="font-weight:600;">{icon} <a href="{url}" target="_blank">{title}</a></div>'
            f'<div style="color:var(--text-secondary);font-size:0.85rem;margin-top:4px;">{desc}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )


def render_youtube_channel_card(name: str, url: str, desc: str, avatar_emoji: str = "📺"):
    st.markdown(
        f'<div class="glass-card" style="display:flex;align-items:center;gap:16px;margin:8px 0;">'
        f'<div style="font-size:2.5rem;">{avatar_emoji}</div>'
        f'<div>'
        f'<div style="font-weight:700;font-size:1.05rem;"><a href="{url}" target="_blank">{name}</a></div>'
        f'<div style="color:var(--text-secondary);font-size:0.85rem;">{desc}</div>'
        f"</div></div>",
        unsafe_allow_html=True,
    )
