"""MedAssist home dashboard."""
from datetime import datetime
from pathlib import Path
import json
import streamlit as st
from core import profile, sos
from core.reminders import IST

now = datetime.now(IST)
p = profile.get()
st.caption("MEDASSIST • SMART ELDERLY CARE")
st.title("Welcome, " + (p.get("name", "").split()[0] if p.get("name", "").strip() else "friend"))
st.write("Your daily care, made simpler.")
st.caption(now.strftime("%A, %d %B %Y"))
left, right = st.columns([2,1])
with left:
    with st.container(border=True):
        st.subheader("Your medication reminders")
        try:
            folder = Path(__file__).resolve().parents[1] / "data"
            schedule = json.loads((folder / "medassist_schedule.json").read_text(encoding="utf-8"))
            hp = folder / "medassist_intakes.json"
            history = json.loads(hp.read_text(encoding="utf-8")) if hp.exists() else {}
            today = now.date().isoformat()
            due = []
            for i,m in enumerate(schedule.get("medicines", [])):
                if m["start_date"] <= today <= m["end_date"]:
                    for t in m["times"]:
                        key = f'{schedule["schedule_id"]}:{i}:{today}:{t}'
                        if key not in history:
                            due.append((t,m["medicine"]))
            if due:
                t,name = sorted(due)[0]
                st.write(f"**{name}** — {t}")
                st.caption("Check your schedule for dose and status.")
            else:
                st.info("No unconfirmed reminders today.")
        except FileNotFoundError:
            st.info("Add a verified prescription to start.")
        except (ValueError, KeyError, TypeError, OSError):
            st.warning("Schedule unavailable. Open Medication Schedule to check.")
        st.page_link("pages/3_Elderly_Care.py", label="View reminders", icon="💊")
with right:
    with st.container(border=True, key="home_sos"):
        st.subheader("Emergency help")
        st.markdown("""<style>.st-key-home_sos .stButton button {background:#bd263b!important;color:#fff!important;border:0!important;min-height:64px!important;max-width:180px;border-radius:14px!important;font-weight:800;}</style>""", unsafe_allow_html=True)
        if st.button("SOS", key="home_sos_button", type="primary", width="stretch"):
            sos.trigger()
            st.rerun()
        st.caption("Alerts registered contacts when configured. For immediate danger, call emergency services.")
st.subheader("Your care tools")
for pair in [
    [("👤", "My Profile", "Personal details, photo and two caregivers", "pages/7_Profile.py"), ("📄", "Doctor Summary", "Upload, review and activate prescriptions", "pages/2_After_Discharge.py")],
    [("💊", "Medication Schedule", "Today's doses and confirmations", "pages/3_Elderly_Care.py"), ("📦", "Smart Dispenser", "Explore the proposed dispensing system", "pages/9_Smart_Dispenser.py")]
]:
    for col, (icon,title,desc,path) in zip(st.columns(2),pair):
        with col:
            with st.container(border=True):
                st.subheader(icon+" "+title)
                st.caption(desc)
                st.page_link(path, label="Open "+title)
st.subheader("More tools")
for pair in [
    [("💬", "Daily Companion", "A supportive daily check-in", "pages/6_Companion.py"),
     ("🌊", "Disaster Mode", "Community emergency coordination demo", "pages/5_Disaster_Mode.py")],
    [("📋", "Care Dashboard", "A summary of care activity", "pages/4_Dashboard.py"),
     ("ℹ️", "About MedAssist", "Project information and safety notes", "pages/8_About.py")]
]:
    for col, (icon,title,desc,path) in zip(st.columns(2), pair):
        with col:
            with st.container(border=True):
                st.subheader(icon+" "+title)
                st.caption(desc)
                st.page_link(path, label="Open "+title)
st.caption("MedAssist prototype • Use dummy patient and medication data for demonstrations.")
