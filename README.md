# MedX

A voice-first AI health assistant for emergencies, recovery after discharge and everyday elderly care, in Kannada, Hindi and English.

Built by Team Orbit, St Joseph Engineering College, Mangaluru, for the Agentic AI For Billions track.

## Features

- **Emergency help:** understands a voice note, finds the nearest hospital that has the right treatment in stock (for example antivenom), alerts the family with a map link and guides first aid on the way.
- **After discharge:** reads a discharge paper or prescription photo, builds a morning, afternoon and night medicine timetable, and shows cheaper Jan Aushadhi generics.
- **Daily companion:** a daily check-in chat, typed or spoken. Danger signs send an SOS to the family.
- **Reminders and doctor summary:** medicine reminders on the patient's phone and a one-page summary to show the doctor.
- **Elderly care:** checks a photo of the medicine strip before each dose, and flags missed doses and the same medicine prescribed twice.
- **Disaster mode:** sorts flood and landslide reports by danger, groups them into rescue zones and suggests which teams to send. An officer confirms every dispatch.

MedX never diagnoses and never changes a prescription. Medical decisions always go to a doctor or pharmacist.

## Tech stack

| Part | What we used |
|---|---|
| App | Python, Streamlit (multi-page app) |
| API | FastAPI, Uvicorn |
| AI | Groq API, with NVIDIA NIM as backup (reading prescriptions and strip photos, chat) |
| Voice | SpeechRecognition (speech to text), gTTS (text to speech) |
| Maps | OpenStreetMap (live nearby hospitals) |
| Alerts | ntfy (alarms and reminders), SMS Gateway for Android, Twilio (optional calls) |
| Data | JSON files and pandas |

Hospital stock, pharmacies, medicine prices and sample patients are demo data.

## Run it

```bash
git clone https://github.com/joylandsouza2008-ops/MedassistULTRA.git
cd MedassistULTRA/sanjeevani_v2/sanjeevani
pip install -r requirements.txt
streamlit run app.py
```

It works without an API key in demo mode. To turn on the AI, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key. Never commit `secrets.toml`.
