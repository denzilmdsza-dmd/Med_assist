"""MedAssist: smart elderly care. Run: python -m streamlit run app.py"""
import streamlit as st
from core import i18n, profile, sos, state, ui

st.set_page_config(page_title="MedAssist - Smart Elderly Care", page_icon="🩺", layout="wide")
state.init()
with st.sidebar:
    with st.container(key="sb_settings"):
        st.markdown(f'<div class="sj-sb-title">⚙️ {i18n.t("settings")}</div>', unsafe_allow_html=True)
        st.selectbox("🌐 Language / ಭಾಷೆ / भाषा", list(i18n.LANGS), format_func=lambda k: i18n.LANGS[k], key="lang")
        st.toggle(i18n.t("voice_on"), value=True, key="voice_on")
        st.toggle(i18n.t("big_text"), value=True, key="big_text")
        st.session_state.fx_on = False
    profile.load_once()
ui.css()
# Override the legacy sidebar brand, without changing shared core files.
st.markdown("""<style>
[data-testid="stSidebarNav"]::before { content: "MedAssist" !important; }
</style>""", unsafe_allow_html=True)
st.markdown("""<style>
:root {--r:16px;--line:#dce7e9;--txt:#17364a;--mut:#526b79;--sj-a1:#087e83;}
.stApp,[data-testid="stAppViewContainer"] {background:linear-gradient(135deg,#d9eee8 0%,#e6f3ef 48%,#dce9f6 100%)!important;color:#17364a!important;}
[data-testid="stHeader"] {background:transparent!important;}
.stApp h1,.stApp h2,.stApp h3,.stApp h4,.mx-title {color:#17364a!important;letter-spacing:-.025em;font-weight:750;}
.stApp h1 {font-size:2.5rem;}
[data-testid="stMainBlockContainer"] {max-width:1080px;padding-top:2.4rem;}
[data-testid="stCaptionContainer"],[data-testid="stCaptionContainer"] p {color:#526b79!important;}
[data-testid="stVerticalBlockBorderWrapper"],[data-testid="stForm"],[data-testid="stExpander"] details {background:white!important;border:1px solid #dce7e9!important;border-radius:20px!important;box-shadow:0 5px 18px #163e5010;}
[data-testid="stMetric"] {background:#e4f4f2!important;border-radius:16px!important;border:1px solid #cce5e2!important;}
.stButton button,.stFormSubmitButton button,.stDownloadButton button {border-radius:12px!important;min-height:48px;font-weight:700;}
.stButton button[kind="primary"],.stFormSubmitButton button[kind="primary"] {background:#087e83!important;color:white!important;}
.stTextInput input,.stTextArea textarea,[data-baseweb="select"] > div,[data-testid="stFileUploaderDropzone"] {background:#fff!important;color:#17364a!important;border-radius:12px!important;}
[data-testid="stFileUploaderDropzone"] {border:1px dashed #87b8bc!important;}
[data-testid="stSidebar"] {background:#123b4b!important;}
[data-testid="stSidebarNav"]::before {content:"✚ MedAssist"!important;color:#fff!important;font-size:1.8rem;}
[data-testid="stSidebarNav"] a {border-radius:12px!important;padding:.8rem!important;}
[data-testid="stSidebarNav"] a[aria-current="page"] {background:#28717a!important;}
[data-testid="stPageLink"] a {border-radius:12px!important;background:#e5f4f2!important;padding:.7rem 1rem!important;color:#075c64!important;}
[data-testid="stPageLink"] a p {color:#075c64!important;font-weight:700;}
.st-key-home_sos .stButton button {background:#bd263b!important;color:white!important;}
.st-key-care_hero {background:linear-gradient(115deg,#d9f1ee,#eaf2fb)!important;border-radius:24px;padding:1.4rem;}
@media(max-width:640px){.stApp h1{font-size:1.9rem;}[data-testid="stMainBlockContainer"]{padding-top:1.2rem;}}
</style>""", unsafe_allow_html=True)
i18n.big_text_css()
pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/7_Profile.py", title="My Profile", icon="👤"),
    st.Page("pages/2_After_Discharge.py", title="Doctor Summary", icon="📄"),
    st.Page("pages/3_Elderly_Care.py", title="Medication Schedule", icon="💊"),
    st.Page("pages/9_Smart_Dispenser.py", title="Smart Dispenser", icon="📦"),
]
pg = st.navigation(pages)
if st.session_state.pop("sos_pressed", False):
    sos.trigger()
sos.render_panel()
pg.run()
