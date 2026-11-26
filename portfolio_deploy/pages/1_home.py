import streamlit as st
from ui import ROOT,GITHUB,LINKEDIN,EMAIL,hero,card,pills,footer
st.markdown('<div class="topline">✦ Available for meaningful software opportunities</div>',unsafe_allow_html=True)
left,right=st.columns([1.5,1],gap='large',vertical_alignment='center')
with left:
 hero('HELLO, I AM ONGAMA SOLANGE','I build <span class="gradient">software that solves real problems.</span>','Software Developer · Python, React, Angular & SQL · Enterprise applications, AI-assisted engineering and practical digital solutions.')
 st.write('I am an Information Technology graduate specialising in Software Development, currently gaining enterprise experience at Volkswagen Group Africa. I turn business challenges into functional prototypes, dashboards and maintainable applications.')
 a,b=st.columns(2)
 with a: st.page_link('pages/2_projects.py',label='🚀 Explore my work',use_container_width=True)
 with b: st.page_link('pages/6_contact.py',label='✉️ Contact me',use_container_width=True)
 with open(ROOT/'assets/Ongama_Solange_CV.pdf','rb') as f: st.download_button('📄 Download my CV',f,file_name='Ongama_Solange_CV.pdf')
with right:
 st.image(str(ROOT/'assets/profile.jpg'),caption='Ongama Solange · Software Developer',use_container_width=True)
st.markdown('<div class="section-title">What I bring to the team</div>',unsafe_allow_html=True)
cols=st.columns(3)
for c,(tag,title,desc) in zip(cols,[('01 · DEVELOPMENT','💻 Full-stack thinking','Build user-facing interfaces, backend integrations and data-driven workflows.'),('02 · ENTERPRISE','🏢 Business-focused delivery','Translate real operational challenges into practical software solutions.'),('03 · INNOVATION','🤖 AI-assisted engineering','Use AI tools thoughtfully for prototyping, debugging and documentation.')]):
 with c:card(tag,title,desc)
st.markdown('<div class="section-title">My toolkit</div>',unsafe_allow_html=True)
pills(['🐍 Python','⚛️ React','🅰️ Angular','🗄️ SQL Server','📊 Streamlit','🔥 Firebase','🌐 REST APIs','🎨 Figma','⚙️ Git'])
st.markdown('<div class="section-title">Explore my journey</div>',unsafe_allow_html=True)
c1,c2,c3=st.columns(3)
with c1:st.page_link('pages/2_projects.py',label='🚀 Featured projects',use_container_width=True)
with c2:st.page_link('pages/3_experience.py',label='💼 Work experience',use_container_width=True)
with c3:st.page_link('pages/4_skills.py',label='⚡ Technical skills',use_container_width=True)
footer()
