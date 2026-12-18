from pathlib import Path
from datetime import date
import json
import streamlit as st

st.caption('DEVICE CONCEPT / SMART CARE')
st.title('Smart Dispenser')
st.info('Prototype preview — no physical dispenser connected.')
with st.container(border=True):
    st.subheader('How it would work')
    a,b,c=st.columns(3)
    a.write('**1. Schedule**')
    a.caption('Verified medicine timings')
    b.write('**2. Dispense**')
    b.caption('Proposed motor selects compartment')
    c.write('**3. Confirm**')
    c.caption('Patient confirms intake')
st.caption('8 fixed compartments • One medicine type per compartment • Dummy medicines only')
data = Path(__file__).resolve().parents[1] / 'data'
try:
    def read(name):
        p = data / name
        return json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
    schedule = read('medassist_schedule.json')
    history = read('medassist_intakes.json')
    sid = schedule.get('schedule_id')
    slots = {}
    unassigned = []
    for i, m in enumerate(schedule.get('medicines', [])):
        slot = m.get('compartment')
        if not m.get('loaded') or slot is None:
            unassigned.append(m['medicine']); continue
        if not isinstance(slot, int) or not 1 <= slot <= 8 or slot in slots:
            raise ValueError('Invalid compartment allocation')
        used = sum(int(v['dose']) for k,v in history.items() if k.startswith(f'{sid}:{i}:'))
        remaining = max(0, int(m['quantity']) - used)
        expiry = date.fromisoformat(m['expiry_date'])
        slots[slot] = (m, remaining, expiry)
except (OSError, ValueError, TypeError, KeyError, AttributeError):
    st.error('Cannot read dispenser data safely. Check the saved schedule.'); st.stop()
st.metric('Demo assigned compartments', f'{len(slots)} / 8')
for base in (1, 5):
    cols = st.columns(4)
    for slot, col in zip(range(base, base+4), cols):
        with col:
            with st.container(border=True):
                st.subheader(f'Compartment {slot}')
                if slot not in slots:
                    st.info('Unassigned')
                    st.caption('Check physically empty before loading.')
                    continue
                m, remaining, expiry = slots[slot]
                st.write(m['medicine'])
                st.caption(m.get('strength',''))
                st.metric('Estimated tablets', remaining)
                st.caption(f'Dose: {m["dose_tablets"]} | Expiry: {expiry}')
                if expiry < date.today(): st.error('Expired — do not use')
                elif remaining < int(m['dose_tablets']): st.error('Insufficient stock')
                elif remaining <= 2 * int(m['dose_tablets']): st.warning('Low stock')
                else: st.success('Demo loading confirmed')
if unassigned: st.info('Reminder only: '+', '.join(unassigned))
st.page_link('pages/2_After_Discharge.py', label='Manage assignments in Doctor Summary')
st.page_link('pages/3_Elderly_Care.py', label='Open Medication Schedule')
if st.button('Refresh stock'): st.rerun()
st.caption('Stock is estimated from confirmed intakes. No sensors or automatic dispensing connected. Refill editing is not yet supported; replacing a schedule resets its stock baseline.')
