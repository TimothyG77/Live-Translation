import streamlit as st
import sounddevice as sd
import numpy as np
import whisper
from deep_translator import GoogleTranslator
import queue
import threading
import wavio


@st.cache_resource
def load_whisper():
    return whisper.load_model("small")  

model = load_whisper()


audio_queue = queue.Queue()
SAMPLE_RATE = 16000
CHUNK_DURATION = 3  


recording_flag = False

def audio_callback(indata, frames, time_, status):
    if status:
        print("Audio Status:", status)
    audio_queue.put(indata.copy())

def record_audio():
    """Separater Thread für Mikrofon-Aufnahme"""
    global recording_flag
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, callback=audio_callback):
        while recording_flag:  
            sd.sleep(int(CHUNK_DURATION * 1000))


st.set_page_config(layout="wide")
st.title("⛪ Live Streaming Übersetzung (Persisch → Englisch)")

col1, col2 = st.columns(2)
persian_placeholder = col1.empty()
english_placeholder = col2.empty()


if "persian_full" not in st.session_state:
    st.session_state.persian_full = ""
if "english_full" not in st.session_state:
    st.session_state.english_full = ""


if st.button("Start Live Übersetzung"):
    if not recording_flag:
        recording_flag = True
        threading.Thread(target=record_audio, daemon=True).start()


if st.button("Stop"):
    recording_flag = False

if recording_flag:
    try:
        audio_chunk = audio_queue.get(timeout=1)
        audio_np = np.squeeze(audio_chunk)

        wavio.write("temp_chunk.wav", audio_np, SAMPLE_RATE, sampwidth=2)

        result = model.transcribe("temp_chunk.wav", language="fa", fp16=False)
        persian_text = result["text"].strip()
        print("Persisch erkannt:", persian_text)

        if persian_text:
            try:
                english_text = GoogleTranslator(source='fa', target='en').translate(persian_text)
            except Exception as e:
                english_text = f"[Fehler: {e}]"

            st.session_state.persian_full += " " + persian_text
            st.session_state.english_full += " " + english_text

        persian_placeholder.markdown(
            f"<h2 style='color:white;'>{st.session_state.persian_full}</h2>", unsafe_allow_html=True
        )
        english_placeholder.markdown(
            f"<h2 style='color:white;'>{st.session_state.english_full}</h2>", unsafe_allow_html=True
        )

    except queue.Empty:
        st.write("Warten auf Audio...")
