# Task 2 — Desktop Assistant (JARVIS)

## Objective
Build a simple assistant that accepts voice commands (or typed commands) and performs useful desktop tasks.

## Features
- Voice input and spoken responses when optional packages are installed.
- Text mode works without microphone or speech packages.
- Tells the current time and date.
- Opens a small allowlist of websites.
- Searches the web using the default browser.
- Saves quick notes to `notes.txt`.
- Exits safely with `exit` or `quit`.

## Setup
```bash
python -m pip install -r requirements.txt
```
For voice input, a working microphone and audio dependencies are required. On some Windows systems, installing PyAudio may need an appropriate wheel. If voice setup fails, run in text mode.

## Run
Voice mode:
```bash
python assistant.py
```
Text mode:
```bash
python assistant.py --text
```

## Example commands
- "What time is it?"
- "What is today's date?"
- "Open YouTube"
- "Search Python file handling"
- "Take a note buy a notebook"
- "Exit"

## Privacy and safety
Speech is processed by the installed speech-recognition library using its configured recognition service. Do not speak passwords or private information. The assistant does not execute arbitrary terminal commands.
