import sounddevice as sd 
import wavio
import os
import whisper
from googletrans import Translator

# Aufnahmeparameter
DURATION = 5   
SAMPLE_RATE = 16000  
BASENAME = "microphone_test"
EXT = ".wav"

i = 1
while True:
    OUTPUT_FILE = f"{BASENAME}{i}{EXT}"
    if not os.path.exists(OUTPUT_FILE):
        break
    i += 1

print(f"Aufnahme startet... Sprich bitte jetzt! (Datei: {OUTPUT_FILE})")
recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
sd.wait()  
print("Aufnahme beendet!")

wavio.write(OUTPUT_FILE, recording, SAMPLE_RATE, sampwidth=2)
print(f"Datei gespeichert: {OUTPUT_FILE}")


print("Transkription läuft...")
model = whisper.load_model("small")  
result = model.transcribe(OUTPUT_FILE, language="fa")

persian_text = result["text"]
print("Erkannt (Persisch):")
print(persian_text)


translator = Translator()
translation_en = translator.translate(persian_text, src="fa", dest="en")

print("\nÜbersetzung (Englisch):")
print(translation_en.text)
