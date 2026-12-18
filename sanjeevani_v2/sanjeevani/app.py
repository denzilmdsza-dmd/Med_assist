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
:root {--line:rgba(208,229,255,.20);--txt:#edf5ff;--mut:#b9d2e8;--sj-a1:#087e83;}
.stApp,[data-testid="stAppViewContainer"] {background:#152f49!important;}
[data-testid="stHeader"] {background:#152f49!important;}
section[data-testid="stSidebar"] {background:#10243a!important;}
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
