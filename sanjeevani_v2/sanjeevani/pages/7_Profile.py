import re
import streamlit as st
from core import notify, profile

st.title('My Profile')
st.caption('Enter your details and two family members or caregivers.')
p = profile.get()
contacts = list(p.get('contacts') or [])[:2]
contacts += [{} for _ in range(2-len(contacts))]
with st.form('medassist_profile'):
    name = st.text_input('Full name', value=p.get('name', ''), max_chars=60)
    age = st.text_input('Age', value=str(p.get('age', '')), max_chars=3)
    address = st.text_area('Residential address', value=p.get('village', ''), max_chars=100)
    phone = st.text_input('Your phone number (optional)', value=p.get('phone', ''), max_chars=16)
    people = []
    for i, c in enumerate(contacts, 1):
        st.subheader(f'Emergency contact {i}')
        n = st.text_input('Name', value=c.get('name', ''), key=f'contact_name_{i}', max_chars=40)
        r = st.text_input('Relationship', value=c.get('relation', ''), key=f'contact_relation_{i}', max_chars=30)
        ph = st.text_input('Mobile number (include country code)', value=c.get('phone', ''), key=f'contact_phone_{i}', max_chars=16)
        people.append({'name': n.strip(), 'relation': r.strip(), 'phone': notify.normalize(ph) if ph.strip() else ''})
    submitted = st.form_submit_button('Save Profile', type='primary', width='stretch')
if submitted:
    if not name.strip() or not address.strip() or not age.isdecimal() or not 1 <= int(age) <= 120:
        st.error('Enter your name, valid age and address.')
    elif any(not c['name'] or not c['relation'] or not re.fullmatch(r'\+?[0-9]{10,15}', c['phone']) for c in people):
        st.error('Enter valid details for both emergency contacts.')
    elif people[0]['phone'].lstrip('+') == people[1]['phone'].lstrip('+'):
        st.error('Please enter two different emergency phone numbers.')
    else:
        saved = profile.save({**p, 'name': name.strip(), 'age': age, 'village': address.strip(), 'phone': notify.normalize(phone) if phone.strip() else '', 'contacts': people})
        st.success('Profile updated with two emergency contacts.')
        if not saved:
            st.warning('Saved for this session only.')
        else:
            st.caption('Browser storage requested. Refresh to verify your details persist.')
st.info('Use test details during development. Emergency SMS delivery must be configured and tested separately.')
