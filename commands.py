import os
import webbrowser
from speaker import speak

def execute(command):
    if "hello" in command:
        speak("Hello, how can I help you?")

    elif "open you tube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "open note" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "time" in command:
        from datetime import datetime
        time = datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")

    else:
        speak("I did not understand that")