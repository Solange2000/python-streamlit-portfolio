import streamlit as st
from ui import hero,card,footer
hero('ACADEMIC FOUNDATION','Education <span class="gradient">& growth.</span>','Formal qualifications and continued professional learning that support my software development journey.')
card('2025 — PRESENT','🎓 Advanced Diploma in ICT · Application Development','IYUNIVESITHI Walter Sisulu · In progress')
card('2021 — 2024','🎓 Diploma in ICT · Application Development (ECP)','IYUNIVESITHI Walter Sisulu')
card('2019','📚 National Senior Certificate','Mdeni Senior Secondary School')
st.markdown('<div class="section-title">Training & learning</div>',unsafe_allow_html=True)
c1,c2=st.columns(2)
with c1:card('COMPLETED CERTIFICATE','🏅 Agile Training · Simplilearn','Agile principles, iterative delivery, teamwork and continuous improvement.')
with c2:card('LEARNING CONTENT · NOT CERTIFICATIONS','☁️ Azure AZ-900 & AI-900','Introductory learning in Azure services, cloud concepts and AI workloads.')
footer()
