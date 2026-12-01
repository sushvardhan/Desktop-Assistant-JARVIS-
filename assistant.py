"""A beginner-friendly desktop assistant with voice and text modes."""
from datetime import datetime
from pathlib import Path
from urllib.parse import quote_plus
import argparse
import webbrowser

NOTES_FILE = Path(__file__).with_name("notes.txt")
WEBSITES = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "wikipedia": "https://www.wikipedia.org",
    "github": "https://github.com",
}

def speak(message: str, engine=None) -> None:
    print("JARVIS:", message)
    if engine is not None:
        try:
            engine.say(message)
            engine.runAndWait()
        except Exception:
            pass

def get_command(text_mode: bool, recognizer=None, microphone=None) -> str:
    if text_mode:
        return input("You: ").strip().lower()

    import speech_recognition as sr
    with microphone as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.4)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
    try:
        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        return ""

def handle_command(command: str, engine=None) -> bool:
    """Run one supported command. Return False when the user wants to quit."""
    if not command:
        speak("Sorry, I did not understand that.", engine)
    elif command in {"exit", "quit", "stop"}:
        speak("Goodbye!", engine)
        return False
    elif "time" in command:
        speak("The time is " + datetime.now().strftime("%I:%M %p"), engine)
    elif "date" in command or "today" in command:
        speak("Today's date is " + datetime.now().strftime("%d %B %Y"), engine)
    elif command.startswith("open "):
        site = command.replace("open ", "", 1).strip()
        if site in WEBSITES:
            webbrowser.open(WEBSITES[site])
            speak(f"Opening {site}.", engine)
        else:
            speak("I can open Google, YouTube, Wikipedia, or GitHub.", engine)
    elif command.startswith("search "):
        query = command.replace("search ", "", 1).strip()
        if query:
            webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
            speak("Here are the search results.", engine)
        else:
            speak("Please say what you want to search for.", engine)
    elif command.startswith("take a note "):
        note = command.replace("take a note ", "", 1).strip()
        if note:
            with NOTES_FILE.open("a", encoding="utf-8") as file:
                file.write(f"{datetime.now():%Y-%m-%d %H:%M} - {note}\n")
            speak("Your note has been saved.", engine)
        else:
            speak("Please include the note after the words take a note.", engine)
    elif command in {"help", "commands"}:
        speak("Try time, date, open YouTube, search Python, take a note, or exit.", engine)
    else:
        speak("I do not have that feature yet. Type help to see commands.", engine)
    return True

def main():
    parser = argparse.ArgumentParser(description="Simple voice and text desktop assistant")
    parser.add_argument("--text", action="store_true", help="Use typed commands instead of voice")
    args = parser.parse_args()

    engine = recognizer = microphone = None
    if not args.text:
        try:
            import speech_recognition as sr
            import pyttsx3
            recognizer = sr.Recognizer()
            microphone = sr.Microphone()
            engine = pyttsx3.init()
        except Exception as error:
            print("Voice setup unavailable:", error)
            print("Starting in text mode. Use --text to choose this directly.")

    speak("Hello! I am your desktop assistant. Type or say help for commands.", engine)
    while True:
        try:
            command = get_command(args.text or microphone is None, recognizer, microphone)
            if not handle_command(command, engine):
                break
        except KeyboardInterrupt:
            speak("Goodbye!", engine)
            break
        except Exception as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
