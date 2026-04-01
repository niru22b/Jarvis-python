from listener import listen
from speaker import speak
from commands import execute

def main():
    speak("Jarvis is online")

    while True:
        command = listen()
        print("You said:", command)

        if command:
            execute(command)

if __name__ == "__main__":
    main()
