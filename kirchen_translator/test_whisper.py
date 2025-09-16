import whisper
from googletrans import Translator

model = whisper.load_model("small")

audio_file = "Farsi.m4a"

result = model.transcribe(audio_file, language="fa")
persian_text = result["text"]

print("Persisch erkannt:")
print(persian_text)

translator = Translator()

# Übersetzen ins Deutsche
translation_de = translator.translate(persian_text, src="fa", dest="de")
print("\n🇩🇪 Deutsch:")
print(translation_de.text)

# Übersetzen ins Englische
translation_en = translator.translate(persian_text, src="fa", dest="en")
print("\n🇬🇧 Englisch:")
print(translation_en.text)
