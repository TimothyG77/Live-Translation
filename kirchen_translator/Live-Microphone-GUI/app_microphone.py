import streamlit as st
import sounddevice as sd
import wavio
import os
import tempfile
import whisper
from googletrans import Translator


@st.cache_resource
def load_whisper():
    return whisper.load_model("small")  
model = load_whisper()
translator = Translator()


DURATION = 5  
SAMPLE_RATE = 16000
BASENAME = "microphone_test"
EXT = ".wav"


st.title("Live Mikrofon Übersetzung (Persisch → Englisch)")

if st.button("Aufnahme starten"):
    i = 1
    while True:
        OUTPUT_FILE = f"{BASENAME}{i}{EXT}"
        if not os.path.exists(OUTPUT_FILE):
            break
        i += 1

    st.write(f"Aufnahme läuft... Sprich bitte jetzt ({DURATION} Sekunden)")

    recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
    sd.wait()
    wavio.write(OUTPUT_FILE, recording, SAMPLE_RATE, sampwidth=2)
    st.write(f"Aufnahme beendet, gespeichert: {OUTPUT_FILE}")

   
    result = model.transcribe(OUTPUT_FILE, language="fa")
    persian_text = result["text"]

    translation_en = translator.translate(persian_text, src="fa", dest="en")

    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Persisch")
        st.markdown(f"<h2 style='color: white;'>{persian_text}</h2>", unsafe_allow_html=True)

    with col2:
        st.subheader("Englisch")
        st.markdown(f"<h2 style='color: white;'>{translation_en.text}</h2>", unsafe_allow_html=True)
