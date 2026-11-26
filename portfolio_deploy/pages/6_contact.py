import streamlit as st
from urllib.parse import quote
from email.message import EmailMessage
import smtplib
from ui import EMAIL,PHONE,LINKEDIN,GITHUB,FACEBOOK,hero,card,footer
hero('LET’S CONNECT','Have a project <span class="gradient">in mind?</span>','Recruiters, collaborators and fellow builders: I would love to hear from you. Choose a channel or send a message below.')
c1,c2=st.columns(2)
with c1:
 card('EMAIL','✉️ Email','Reach me directly at '+EMAIL)
 st.link_button('✉️ Open email app',f'mailto:{EMAIL}',use_container_width=True)
 card('LINKEDIN','💼 Professional network','Connect with me on LinkedIn.')
 st.link_button('💼 LinkedIn profile',LINKEDIN,use_container_width=True)
with c2:
 card('WHATSAPP','💬 Chat on WhatsApp','Send me a direct message on +27 66 042 3770.')
 st.link_button('💬 WhatsApp message',f'https://wa.me/{PHONE}?text='+quote('Hi Ongama, I found your software developer portfolio and would like to connect.'),use_container_width=True)
 card('GITHUB & FACEBOOK','🌐 Find me online','Browse my code or find my Facebook profile by name.')
 a,b=st.columns(2)
 with a:st.link_button('🐙 GitHub',GITHUB,use_container_width=True)
 with b:st.link_button('🌐 Facebook search',FACEBOOK,use_container_width=True)
st.markdown('<div class="section-title">Send me a message</div>',unsafe_allow_html=True)
st.caption('Messages are sent directly from this website when SMTP is configured. Otherwise, the form prepares an email in your mail application.')
with st.form('contact',clear_on_submit=False):
 name=st.text_input('Your name *',max_chars=100)
 sender=st.text_input('Your email *',max_chars=200)
 subject=st.text_input('Subject *',max_chars=160)
 message=st.text_area('Your message *',height=160,max_chars=4000)
 submit=st.form_submit_button('🚀 Send message',use_container_width=True)
if submit:
 if not all([name.strip(),sender.strip(),subject.strip(),message.strip()]) or '@' not in sender or '\n' in sender or '\r' in sender:
  st.error('Please complete all fields and provide a valid email address.')
 else:
  body=f'From: {name}\nReply-to: {sender}\n\n{message}'
  smtp=st.secrets.get('smtp',{})
  if smtp and all(k in smtp for k in ['host','port','username','password']):
   try:
    msg=EmailMessage();msg['From']=smtp['username'];msg['To']=EMAIL;msg['Reply-To']=sender;msg['Subject']='Portfolio contact: '+subject.replace('\n',' ').replace('\r',' ');msg.set_content(body)
    with smtplib.SMTP(smtp['host'],int(smtp['port']),timeout=15) as server:
     server.starttls();server.login(smtp['username'],smtp['password']);server.send_message(msg)
    st.success('Your message has been sent. Thank you!')
   except (smtplib.SMTPException,OSError,ValueError) as exc:
    st.error('The mail service could not send your message. Please use the email button above.')
  else:
   link='mailto:'+EMAIL+'?subject='+quote(subject)+'&body='+quote(body)
   st.info('The website is not connected to an email server yet. Select the button below to open your email app and send the message.')
   st.link_button('✉️ Send using my email app',link,use_container_width=True)
footer()
