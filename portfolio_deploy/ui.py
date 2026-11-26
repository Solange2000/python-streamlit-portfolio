import html
import streamlit as st
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).parent
EMAIL='ongamasolange240@gmail.com'
PHONE='27660423770'
LINKEDIN='https://www.linkedin.com/in/ongama-solange-97217b31b'
GITHUB='https://github.com/Solange2000'
FACEBOOK='https://www.facebook.com/search/top?q=Ongama%20Solange'

def setup(light=False):
 st.markdown('''<style>
 @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700;800&display=swap');
 :root{color-scheme:dark}html,body,.stApp{background:#080d1b;color:#e9f0ff;font-family:'DM Sans',sans-serif} .block-container{max-width:1160px;padding-top:2rem;padding-bottom:5rem}
 [data-testid="stSidebar"]{background:#0c1425}h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.04em}p{line-height:1.75}a{color:#80d8ff!important}
 .topline{color:#6de8da;font-size:.8rem;letter-spacing:.22em;font-weight:800;text-transform:uppercase;margin:1rem 0}
 .hero{position:relative;background:radial-gradient(circle at 85% 12%,#214c78 0%,transparent 42%),linear-gradient(135deg,#14243c,#0b1425);border:1px solid #2b4564;border-radius:26px;padding:44px 45px;margin:8px 0 30px;overflow:hidden;animation:rise .8s ease both}
 .hero:after{content:'';position:absolute;right:-70px;top:-75px;width:260px;height:260px;border:1px solid #3f87a750;border-radius:50%;box-shadow:0 0 0 35px #3f87a711,0 0 0 70px #3f87a709;pointer-events:none}
 .hero h1{font-size:clamp(2.4rem,5vw,4.7rem);color:#fff;line-height:1.07;margin:10px 0 18px;position:relative;z-index:1}
 .gradient{background:linear-gradient(100deg,#6cebd7,#72b8ff);background-clip:text;-webkit-background-clip:text;color:transparent}
 .lead{font-size:1.13rem;color:#e8eef6;max-width:780px}.eyebrow{color:#66e2d4;font-size:.78rem;letter-spacing:.2em;font-weight:800}
 .section-title{font-size:1.8rem;font-weight:800;margin:28px 0 15px;color:#fff}.muted{color:#b9cde2}
 .card{background:linear-gradient(150deg,#142239,#0f1a2d);border:1px solid #29415d;border-radius:20px;padding:23px;margin:0 0 16px;min-height:145px;transition:transform .25s,border-color .25s,box-shadow .25s;animation:rise .7s ease both}
 .card:hover{transform:translateY(-5px);border-color:#56c8d4;box-shadow:0 16px 36px #0005}.card h3{color:#fff;font-size:1.2rem;margin:10px 0}.card p{color:#cdd9ea;margin-bottom:6px}.tag{font-size:.75rem;letter-spacing:.12em;color:#6fe7d6;font-weight:800;text-transform:uppercase}
 .pill{display:inline-block;background:#182c46;border:1px solid #345674;color:#e2f0ff;border-radius:100px;padding:7px 12px;margin:5px 5px 5px 0;font-size:.83rem}
 .stat{background:#111f34;border:1px solid #2b4564;border-radius:16px;padding:18px;text-align:center}.stat b{display:block;font-size:1.8rem;color:#79e8db}.stat span{color:#cfe3f0;font-size:.8rem}
 .timeline{border-left:2px solid #3d8194;padding:0 0 0 25px;margin-left:8px}.timeline .card{position:relative}.timeline .card:before{content:'';position:absolute;left:-33px;top:27px;background:#72e7d7;border:4px solid #0c1729;border-radius:50%;width:13px;height:13px}
 .foot{margin-top:60px;padding-top:22px;border-top:1px solid #29415d;color:#b9cde2;font-size:.82rem}
 .stButton>button,.stDownloadButton>button,.stLinkButton>a,.stFormSubmitButton>button{background:linear-gradient(100deg,#1767bf,#168eaa)!important;color:white!important;border:1px solid #4596d1!important;border-radius:11px!important;font-weight:700!important;transition:transform .2s!important}.stButton>button:hover,.stDownloadButton>button:hover,.stLinkButton>a:hover{transform:translateY(-2px)}
 [data-testid="stImage"] img{border-radius:24px;border:1px solid #3b607c;box-shadow:0 22px 60px #0008}
 @keyframes rise{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
 @media(max-width:650px){.hero{padding:25px 23px}.hero h1{font-size:2.3rem}}
 </style>''',unsafe_allow_html=True)


 # Theme styles are injected after the base stylesheet to override its colors.
 if light:
  st.markdown("""<style>
  :root{color-scheme:light}html,body,.stApp,[data-testid="stAppViewContainer"]{background:#f3f7fc!important;color:#14243c!important}
  .stApp p,.stApp label,.stApp [data-testid="stMarkdownContainer"]{color:#253d59}
  .hero{background:radial-gradient(circle at 85% 12%,#d4f4ff 0%,transparent 42%),linear-gradient(135deg,#ffffff,#e9f2ff);border-color:#c9daee}
  .hero h1,.section-title,.card h3{color:#152b46!important}
  .lead,.card p,.muted{color:#435a74!important}
  .card,.stat{background:linear-gradient(150deg,#ffffff,#eef5ff);border-color:#d1dfef}
  .pill{background:#e1efff;border-color:#b9d4ed;color:#234f79}
  .foot{color:#4d6680;border-color:#c6d7e8}
  .gradient{background:linear-gradient(100deg,#007d83,#246ac0);background-clip:text;-webkit-background-clip:text}
  .eyebrow,.tag,.topline{color:#007b81}
  .nav-brand{color:#132d4a!important}
  .nav-divider{border-color:#cbdced!important}
  [data-testid="stPageLink-NavLink"]{color:#244364!important}
  [data-testid="stPageLink-NavLink"]:hover{background:#e1efff!important}
  .stApp [data-testid="stTextInput"] input,.stApp textarea{background:#fff!important;color:#14243c!important}
  </style>""",unsafe_allow_html=True)
 st.markdown("""<style>
 [data-testid="stSidebar"], [data-testid="collapsedControl"]{display:none!important}
 .block-container{padding-top:1rem!important}
 .nav-brand{font-family:'Space Grotesk',sans-serif;font-size:1.65rem;font-weight:800;color:#f5faff;white-space:nowrap}
 .brand-accent{color:#58dfd0}
 .nav-divider{border-bottom:1px solid #29415d;margin:9px 0 26px}
 [data-testid="stPageLink-NavLink"]{border-radius:10px;padding:9px 4px!important;text-align:center;justify-content:center;font-weight:700;transition:background .2s,transform .2s}
 [data-testid="stPageLink-NavLink"]:hover{background:#21334b;transform:translateY(-2px)}
 [data-testid="stPageLink-NavLink"] p{font-size:.88rem!important}
 [data-testid="stHorizontalBlock"]{flex-wrap:wrap}
 </style>""",unsafe_allow_html=True)


 if not light:
  st.markdown("""<style>

  /* DARK MODE CONTRAST FIX */

  .stApp,
  [data-testid="stAppViewContainer"],
  [data-testid="stHeader"] {
      background: #080d1b !important;
      color: #ffffff !important;
  }

  .stApp p,
  .stApp label,
  .stApp li,
  .stApp h2,
  .stApp h3,
  .stApp h4 {
      color: #f1f5f9 !important;
  }

  .stApp h1,
  .section-title,
  .card h3 {
      color: #ffffff !important;
  }

  .card p,
  .lead,
  .muted {
      color: #e2e8f0 !important;
  }

  [data-testid="stPageLink-NavLink"],
  [data-testid="stPageLink-NavLink"] p {
      color: #ffffff !important;
      font-weight: 700 !important;
  }

  [data-testid="stPageLink-NavLink"]:hover {
      background: #21334b !important;
  }

  [data-testid="stCaptionContainer"],
  [data-testid="stCaptionContainer"] p,
  [data-testid="stImageCaption"],
  .foot {
      color: #cbd5e1 !important;
  }

  .pill {
      color: #ffffff !important;
      background: #182c46 !important;
  }

  .eyebrow,
  .tag,
  .topline,
  .brand-accent {
      color: #6de8da !important;
  }

  .stTextInput input,
  .stTextArea textarea {
      background: #142239 !important;
      color: #ffffff !important;
      caret-color: #ffffff !important;
  }

  .stTextInput input::placeholder,
  .stTextArea textarea::placeholder {
      color: #cbd5e1 !important;
      opacity: 1;
  }

  [data-baseweb="input"],
  [data-baseweb="textarea"] {
      background: #142239 !important;
      border-color: #345674 !important;
  }

  [data-testid="stAlert"] {
      background: #142239 !important;
      color: #ffffff !important;
  }

  .stButton button,
  .stDownloadButton button,
  .stLinkButton a,
  .stFormSubmitButton button {
      color: #ffffff !important;
  }

  .gradient {
      color: transparent !important;
      background: linear-gradient(100deg,#6cebd7,#72b8ff);
      background-clip: text;
      -webkit-background-clip: text;
  }

  </style>""", unsafe_allow_html=True)

def hero(label,title,description):
 st.markdown(f'<div class="hero"><div class="eyebrow">{html.escape(label)}</div><h1>{title}</h1><p class="lead">{html.escape(description)}</p></div>',unsafe_allow_html=True)

def card(tag,title,description):
 st.markdown(f'<div class="card"><div class="tag">{html.escape(tag)}</div><h3>{html.escape(title)}</h3><p>{html.escape(description)}</p></div>',unsafe_allow_html=True)

def pills(items):
 st.markdown(''.join(f'<span class="pill">{html.escape(x)}</span>' for x in items),unsafe_allow_html=True)

def footer():
 st.markdown('<div class="foot">© 2026 Ongama Solange · Designed and built with Python + Streamlit · Gqeberha, South Africa</div>',unsafe_allow_html=True)
