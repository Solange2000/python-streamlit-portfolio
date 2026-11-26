import streamlit as st
from ui import setup

st.set_page_config(
    page_title="Ongama Solange | Software Developer",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if "light_theme" not in st.session_state:
    st.session_state.light_theme = False

# Hide Streamlit's built-in navigation and use a custom horizontal navigation bar.
page = st.navigation([
    st.Page("pages/1_home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/2_projects.py", title="Projects", icon="🚀"),
    st.Page("pages/3_experience.py", title="Experience", icon="💼"),
    st.Page("pages/4_skills.py", title="Skills", icon="⚡"),
    st.Page("pages/5_education.py", title="Education", icon="🎓"),
    st.Page("pages/6_contact.py", title="Contact", icon="✉️"),
], position="hidden")

setup(light=st.session_state.light_theme)

# A responsive top navigation, shared by all six pages.
brand, *nav, theme = st.columns([1.8, 1, 1, 1.2, 0.85, 1.1, 1, 0.55], gap="small", vertical_alignment="center")
with brand:
    st.markdown('<div class="nav-brand">&lt;OS<span class="brand-accent">/</span>&gt;</div>', unsafe_allow_html=True)
links = [
    ("pages/1_home.py", "Home"),
    ("pages/2_projects.py", "Projects"),
    ("pages/3_experience.py", "Experience"),
    ("pages/4_skills.py", "Skills"),
    ("pages/5_education.py", "Education"),
    ("pages/6_contact.py", "Contact"),
]
for col, (target, label) in zip(nav, links):
    with col:
        st.page_link(target, label=label, use_container_width=True)
with theme:
    if st.button("☀️" if not st.session_state.light_theme else "🌙",
                 help="Switch to light theme" if not st.session_state.light_theme else "Switch to dark theme",
                 key="theme_toggle", use_container_width=True):
        st.session_state.light_theme = not st.session_state.light_theme
        st.rerun()
st.markdown('<div class="nav-divider"></div>', unsafe_allow_html=True)

page.run()
