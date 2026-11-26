import streamlit as st
import requests
from ui import GITHUB,hero,card,pills,footer
hero('SELECTED WORK','Projects <span class="gradient">& experiments.</span>','A look at the software ideas and practical prototypes I have explored. Some enterprise concepts are private; public source code appears where available.')
projects=[
('🚗 AUTOMOTIVE OPERATIONS','Parts Tracking System','Prototype workflow for tracking vehicle parts from order placement to delivery, with role-based status updates and visibility for customers and operations.','Python · Streamlit · Role-based workflows'),
('🎯 CAREER TECHNOLOGY','CareerMatch AI','Offline-first CV tailoring application designed to help job seekers match their experience with job descriptions and export documents.','React · TypeScript · PWA · Python'),
('🏥 COMMUNITY HEALTH','Rural Health Connect','Concept and prototype for clinic service-day appointment requests, capacity limits, staff confirmation and accessible patient journeys.','Service design · Booking workflows'),
('📚 LEARNING & DEVELOPMENT','YES Trainee Training Tracker','Training-task and progress tracking prototype for trainees and managers, including completion tracking and dashboards.','JavaScript · Firebase · Firestore'),
('⏰ ENTERPRISE AUTOMATION','Alert Reminder Tool','Reminder-management application exploring SQL Server integration, expiring service accounts and scheduled alerts.','ASP.NET Core · SQL Server · Angular'),
('📊 DATA VISUALISATION','Fitness App Analysis Dashboard','Interactive data analysis dashboard built with Python and Streamlit to explore fitness-app questionnaire responses.','Python · Streamlit · Data analysis')]
for i in range(0,len(projects),2):
 cols=st.columns(2)
 for col,(tag,title,desc,stack) in zip(cols,projects[i:i+2]):
  with col:
   card(tag,title,desc)
   pills(stack.split(' · '))
st.markdown('<div class="section-title">Public GitHub repositories</div>',unsafe_allow_html=True)
@st.cache_data(ttl=1800,show_spinner=False)
def fetch_repos():
 r=requests.get('https://api.github.com/users/Solange2000/repos',params={'sort':'updated','per_page':12},timeout=7,headers={'Accept':'application/vnd.github+json'})
 r.raise_for_status();return [x for x in r.json() if not x.get('fork')]
try:
 repos=fetch_repos()
 if not repos:st.info('No public repositories found at the moment.')
 for i in range(0,len(repos),2):
  cols=st.columns(2)
  for col,r in zip(cols,repos[i:i+2]):
   with col:
    card('🌐 '+(r.get('language') or 'Repository'),r['name'].replace('-',' ').replace('_',' '),r.get('description') or 'Explore the repository for details.')
    st.link_button('↗ View repository',r['html_url'])
except (requests.RequestException,ValueError,KeyError,TypeError):
 st.info('Live repositories are unavailable right now. The featured project summaries above remain available.')
st.link_button('🐙 Explore GitHub profile',GITHUB)
footer()
