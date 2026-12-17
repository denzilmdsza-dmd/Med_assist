"""MedAssist: smart elderly care. Run: python -m streamlit run app.py"""
import streamlit as st
from core import i18n, profile, sos, state, ui

st.set_page_config(page_title="MedAssist - Smart Elderly Care", page_icon="🩺", layout="wide")
state.init()
with st.sidebar:
    with st.container(key="side_help"):
        if st.button(i18n.t("sos_now"), key="side_sos_btn", width="stretch"):
            st.session_state.sos_pressed = True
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
i18n.big_text_css()
pages = [
    st.Page("pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("pages/7_Profile.py", title="My Profile", icon="👤"),
    st.Page("pages/2_After_Discharge.py", title="Doctor Summary", icon="📄"),
    st.Page("pages/3_Elderly_Care.py", title="Medication Schedule", icon="💊"),
    st.Page("pages/9_Smart_Dispenser.py", title="Smart Dispenser", icon="📦"),
    st.Page("pages/4_Dashboard.py", title="Dashboard", icon="📋", visibility="hidden"),
    st.Page("pages/1_Emergency.py", title="Emergency SOS", icon="🚨"),
    # Keep legacy routes registered until links in the existing pages are updated.
    st.Page("pages/6_Companion.py", title="Daily companion", icon="💬", visibility="hidden"),
    st.Page("pages/5_Disaster_Mode.py", title="Disaster mode", icon="🌊", visibility="hidden"),
    st.Page("pages/8_About.py", title="About", icon="ℹ️", visibility="hidden"),
]
pg = st.navigation(pages)
if st.session_state.pop("sos_pressed", False):
    sos.trigger()
sos.render_panel()
pg.run()
