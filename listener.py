import queue
import sounddevice as sd
import json
import os
from vosk import Model, KaldiRecognizer

q = queue.Queue()

model_path = os.path.join(os.path.dirname(__file__), "model")
model = Model(model_path)
recognizer = KaldiRecognizer(model, 16000)

def callback(indata, frames, time, status):
    q.put(bytes(indata))

def listen():
    with sd.RawInputStream(samplerate=16000, blocksize=8000,
                           dtype='int16', channels=1, callback=callback):
        print("Listening...")
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                return result.get("text", "")