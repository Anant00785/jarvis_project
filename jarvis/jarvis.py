"""
JARVIS AI Desktop Assistant
============================
Groq-powered AI agent with screen vision, voice, and automation
Author: INFOSVENTRA
"""

import os
import time
import json
import base64
import subprocess
import threading
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

from modules.screen import capture_screen
from modules.voice import listen, speak
from modules.brain import ask_groq
from modules.actions import execute_action

# ─────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────
WAKE_WORD = "jarvis"
LOOP_DELAY = 0.5  # seconds between loops


def jarvis_loop():
    """Main agent loop — listen → see → think → act → repeat"""
    speak("Jarvis online. How can I help you?")
    print("\n🤖 JARVIS ACTIVE — Say 'Jarvis' to wake me up\n")

    while True:
        try:
            # ── Step 1: Listen for wake word + command ──
            print("👂 Listening...")
            user_input = listen(wake_word=WAKE_WORD)

            if not user_input:
                time.sleep(LOOP_DELAY)
                continue

            print(f"🗣️  You said: {user_input}")

            # ── Step 2: Capture screen ──
            print("📸 Capturing screen...")
            screen_b64 = capture_screen()

            # ── Step 3: Ask Groq what to do ──
            print("🧠 Thinking...")
            response = ask_groq(
                user_command=user_input,
                screen_image_b64=screen_b64
            )

            print(f"🤖 Jarvis: {response.get('message', '')}")
            speak(response.get("message", "Done."))

            # ── Step 4: Execute action if any ──
            action = response.get("action")
            if action:
                print(f"⚡ Executing: {action}")
                execute_action(action)

        except KeyboardInterrupt:
            speak("Jarvis shutting down. Goodbye!")
            print("\n👋 Jarvis stopped.")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            time.sleep(1)


if __name__ == "__main__":
    jarvis_loop()
