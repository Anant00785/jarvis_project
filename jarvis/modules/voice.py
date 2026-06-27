import numpy as np
import sounddevice as sd
import pyttsx3
import speech_recognition as sr

_tts_engine = None

def _get_tts():
    global _tts_engine
    if _tts_engine is None:
        _tts_engine = pyttsx3.init()
        _tts_engine.setProperty('rate', 175)
        _tts_engine.setProperty('volume', 0.95)
    return _tts_engine

def speak(text):
    print(f'Speaking: {text}')
    engine = _get_tts()
    engine.say(text)
    engine.runAndWait()

_recognizer = sr.Recognizer()
SAMPLE_RATE = 16000

def listen(wake_word='jarvis', timeout=5):
    try:
        audio = sd.rec(int(timeout * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='int16')
        sd.wait()
        audio_data = sr.AudioData(audio.tobytes(), SAMPLE_RATE, 2)
        text = _recognizer.recognize_google(audio_data).lower().strip()
        print(f'Heard: {text}')
        if wake_word and wake_word not in text:
            return None
        return text.replace(wake_word, '').strip() if wake_word else text
    except:
        return None

def listen_once():
    return listen(wake_word=None)
