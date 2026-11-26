import streamlit as st
from ui import hero,card,pills,footer
hero('MY CAREER PATH','Experience <span class="gradient">in action.</span>','Practical experience across enterprise software, web development, testing, prototyping and collaborative delivery.')
st.markdown('<div class="timeline">',unsafe_allow_html=True)
card('AUG 2026 — PRESENT','💼 YES Trainee · Volkswagen Group Africa','Develop functional prototypes, dashboards and internal digital solutions. Work with Python, Streamlit, Angular, JavaScript, SQL Server and REST APIs. Support requirements analysis, testing, troubleshooting, documentation and Agile delivery.')
card('JUL 2025 — JUN 2026','💻 Software Developer Intern · JH Skills Development and Consultancy','Developed web and software applications with Laravel, React and .NET MAUI. Designed interfaces in Figma, worked across frontend and backend development and contributed to testing and debugging.')
card('JUN 2025 — OCT 2025','🛠️ Software Developer · Africa Tikkun Services','Developed a Java and SQL application, supported software testing and troubleshooting, and completed introductory Microsoft Azure and AI fundamentals learning.')
st.markdown('</div>',unsafe_allow_html=True)
st.markdown('<div class="section-title">How I work</div>',unsafe_allow_html=True)
pills(['Requirements analysis','Iterative development','Agile teamwork','Debugging','Functional testing','Technical documentation','Stakeholder collaboration'])
footer()
