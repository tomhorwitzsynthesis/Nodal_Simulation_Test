"""
Streamlit dashboard for the Tenant Mix Foot Traffic Simulation (editable).
Publish via: streamlit run streamlit_app.py
"""

import streamlit as st
from pathlib import Path

# Page config - must be first Streamlit command
st.set_page_config(
    page_title="Akropolis vs Ozas — Tenant Mix Foot Traffic Simulation",
    page_icon="≡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load the editable HTML file
html_path = Path(__file__).parent / "preview_designed_editable.html"
html_content = html_path.read_text(encoding="utf-8")

# Hide Streamlit header/footer for a cleaner embedded view
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {padding-top: 1rem; padding-bottom: 0;}
</style>
""", unsafe_allow_html=True)

# Embed the full HTML page in an iframe
st.components.v1.html(html_content, height=950, scrolling=True)
