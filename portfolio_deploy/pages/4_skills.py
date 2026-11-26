import streamlit as st
from ui import hero,card,pills,footer
hero('MY TECHNICAL TOOLKIT','Skills <span class="gradient">& capabilities.</span>','A practical toolkit spanning application development, data, design and quality engineering.')
groups=[('🐍 Programming languages',['Python','Java','JavaScript','C#','SQL','Dart']),('🌐 Frameworks & web',['React','Angular','Laravel','Streamlit','.NET MAUI','HTML5','CSS3']),('🗄️ Data & cloud',['SQL Server','Firestore','Firebase','Oracle APEX','Azure fundamentals learning']),('🧰 Tools & platforms',['Git','VS Code','XAMPP','Android Studio','Figma']),('🧪 Engineering practices',['REST APIs','Debugging','Testing','Requirements analysis','Documentation','Agile delivery']),('🤖 Emerging interests',['AI-assisted development','AI-enabled engineering','Process automation','Data dashboards'])]
for i in range(0,len(groups),2):
 cols=st.columns(2)
 for col,(title,items) in zip(cols,groups[i:i+2]):
  with col:
   card('TECHNICAL EXPERTISE',title,'Technologies and practices I have used or studied.')
   pills(items)
st.info('Skills represent a mix of hands-on experience and introductory learning, not a claim of expert proficiency in every technology.')
footer()
