import sounddevice as sd
import wavio
import os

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

print(f"Aufnahme startet... Sprich jetzt! (Datei: {OUTPUT_FILE})")
recording = sd.rec(int(DURATION * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
sd.wait()  
print("Aufnahme beendet!")

wavio.write(OUTPUT_FILE, recording, SAMPLE_RATE, sampwidth=2)
print(f"Datei gespeichert: {OUTPUT_FILE}")
