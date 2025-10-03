from gtts import gTTS
from pathlib import Path

def text_to_speech_google(text: str, lang="en", output_file="output.mp3"):
    tts = gTTS(text=text, lang=lang)
    output_path = Path(output_file)
    tts.save(output_path)
    return str(output_path)
