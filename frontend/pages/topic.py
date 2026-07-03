"""Topic learning page wrapper."""

import streamlit as st
from frontend.shared_init import setup_app
from frontend.views import topic

setup_app()

if not st.session_state.get("current_topic"):
    st.session_state.current_topic = "networking"

topic.show()
