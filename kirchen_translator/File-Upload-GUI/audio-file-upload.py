import streamlit as st
import whisper
from googletrans import Translator
import tempfile

# There are 3 types to choose from the whisper API.
# 1) Small
# 2) Medium
# 3) Large
# The larger the model, the better the results, but also the longer the processing time.
@st.cache_resource
def load_whisper():
    return whisper.load_model("medium") 

model = load_whisper()
translator = Translator()


st.title("Live Übersetzung (Persisch → Englisch)")


uploaded_file = st.file_uploader(
    "Lade eine persische Audio-Datei hoch", 
    type=["mp3", "wav", "m4a"]
)

if uploaded_file is not None:
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=".m4a") as tmp_file:
        tmp_file.write(uploaded_file.read())
        temp_path = tmp_file.name

 
    result = model.transcribe(temp_path, language="fa")
    persian_text = result["text"]

    # Translation into the english language
    translation_en = translator.translate(persian_text, src="fa", dest="en")
    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Persisch")
        st.markdown(
            f"<h2 style='color: white;'>{persian_text}</h2>", 
            unsafe_allow_html=True
        )

    with col2:
        st.subheader("Englisch")
        st.markdown(
            f"<h2 style='color: white;'>{translation_en.text}</h2>", 
            unsafe_allow_html=True
        )
