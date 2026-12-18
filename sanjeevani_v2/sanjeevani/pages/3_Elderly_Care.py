from datetime import date, datetime, timedelta
from core.reminders import IST
from pathlib import Path
import json
import os
import tempfile
import streamlit as st

DATA = Path(__file__).resolve().parents[1] / 'data'
STORE = DATA / 'medassist_schedule.json'
HISTORY = DATA / 'medassist_intakes.json'

def read(path, default):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else default

def save(payload):
    DATA.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=DATA, delete=False) as f:
        json.dump(payload, f, indent=2)
        temp = f.name
    os.replace(temp, HISTORY)

st.caption('DAILY CARE / YOUR REMINDERS')
st.title('Medication Schedule')
st.caption('Prototype — use dummy medicines only. Confirm only after taking the scheduled dose.')
try:
    schedule = read(STORE, {})
    history = read(HISTORY, {})
    sid = schedule.get('schedule_id')
    medicines = schedule.get('medicines', [])
    if not isinstance(history, dict) or not isinstance(medicines, list): raise ValueError()
except (OSError, ValueError, TypeError):
    st.error('Could not read saved medication data. No confirmations can be recorded.'); st.stop()
if not sid or not medicines:
    st.info('No active medication schedule. Verify and activate medicines in Doctor Summary first.')
    st.page_link('pages/2_After_Discharge.py', label='Open Doctor Summary'); st.stop()
now = datetime.now(IST); today = now.date()
st.write(today.strftime('%A, %d %B %Y'))
events = []; stocks = {}; invalid = []
for i, m in enumerate(medicines):
    try:
        name = m['medicine']; dose = int(m['dose_tablets']); stock = int(m['quantity'])
        start = date.fromisoformat(m['start_date']); end = date.fromisoformat(m['end_date'])
        times = sorted(set(datetime.strptime(t, '%H:%M').strftime('%H:%M') for t in m['times']))
        expiry = date.fromisoformat(m['expiry_date']) if m.get('expiry_date') else None
        if dose < 1 or stock < 0 or not times or end < start: raise ValueError()
        prefix = f'{sid}:{i}:'
        used = sum(int(v['dose']) for k,v in history.items() if k.startswith(prefix))
        stocks[i] = max(0, stock-used)
        if start <= today <= end:
            for t in times:
                key = prefix+today.isoformat()+':'+t
                events.append((t,i,key,m,dose,expiry))
    except (ValueError, KeyError, TypeError, AttributeError): invalid.append(str(m.get('medicine','Unknown medicine')))
if invalid: st.error('Invalid schedule entries excluded: '+', '.join(invalid))
events.sort(key=lambda e:(e[0],e[1]))
taken = sum(e[2] in history for e in events)
a,b,c = st.columns(3)
a.metric('Scheduled today',len(events)); b.metric('Confirmed',taken); c.metric('Unconfirmed',len(events)-taken)
if events: st.progress(taken/len(events))
else: st.info('No medication intakes scheduled today.')
last = None
for t,i,key,m,dose,expiry in events:
    if t != last:
        st.subheader(datetime.strptime(t,'%H:%M').strftime('%I:%M %p').lstrip('0')); last=t
    due = datetime.combine(today,datetime.strptime(t,'%H:%M').time(),tzinfo=IST)
    done = key in history
    expired = expiry is not None and expiry < today
    with st.container(border=True):
        left,right=st.columns([3,1])
        left.write('**'+m['medicine']+'**')
        left.write(f'Dose: {dose} tablet(s)'+(' · '+m['strength'] if m.get('strength') else ''))
        left.caption(f'Estimated remaining: {stocks[i]} tablet(s)')
        if m.get('loaded') and m.get('compartment') and expiry and not expired:
            left.write(f'Compartment {m["compartment"]} — loading previously confirmed')
        else: left.caption('Reminder only — no verified compartment')
        if m.get('timing_instructions'): left.caption(m['timing_instructions'])
        if not expiry: left.caption('Expiry not recorded — check packaging.')
        if done: right.success('Taken'); right.caption(history[key].get('confirmed_at',''))
        elif expired: right.error('Expired — review')
        elif now < due: right.info('Upcoming')
        else:
            right.warning('Missed / unconfirmed' if now >= due + timedelta(minutes=15) else 'Due now')
            if stocks[i]<dose: left.error('Insufficient recorded stock. Check with caregiver.')
            elif right.button('Mark as taken',key='take_'+key):
                try:
                    latest=read(STORE,{})
                    if latest.get('schedule_id')!=sid: raise ValueError('Schedule changed')
                    fresh=read(HISTORY,{})
                    prefix=f'{sid}:{i}:'
                    remaining=int(m['quantity'])-sum(int(v['dose']) for k,v in fresh.items() if k.startswith(prefix))
                    if key not in fresh and remaining>=dose:
                        fresh[key]={'medicine':m['medicine'],'dose':dose,'confirmed_at':datetime.now(IST).isoformat(timespec='seconds'),'scheduled_date':today.isoformat(),'scheduled_time':t}
                        save(fresh)
                    st.rerun()
                except (OSError,ValueError,TypeError,KeyError): st.error('Confirmation could not be saved. Refresh and check the schedule.')
            left.caption('If a dose is late, follow the prescribed missed-dose instructions; do not double doses.')
if st.button('Refresh reminders', type='primary'): st.rerun()
st.caption('Local prototype: status updates when the page refreshes. No background alarms, SMS or ESP32 connection yet. Stock is estimated from confirmations, not measured. A replacement schedule starts a new stock baseline. Single-user testing only.')
