"""
JARVIS — Text Mode (for testing without microphone)
====================================================
Type commands instead of speaking them
Run: python jarvis_text.py
"""

from dotenv import load_dotenv
load_dotenv()

from modules.screen import capture_screen
from modules.brain import ask_groq
from modules.actions import execute_action


def main():
    print("\n" + "="*50)
    print("  🤖 JARVIS — Text Mode")
    print("  Type your commands. 'quit' to exit.")
    print("="*50 + "\n")

    while True:
        try:
            user_input = input("You → ").strip()

            if not user_input:
                continue
            if user_input.lower() in ["quit", "exit", "q"]:
                print("👋 Jarvis offline.")
                break

            # Capture screen
            print("📸 Capturing screen...")
            screen_b64 = capture_screen()

            # Ask AI
            print("🧠 Thinking...")
            response = ask_groq(user_command=user_input, screen_image_b64=screen_b64)

            print(f"\n🤖 Jarvis: {response.get('message', '')}")

            action = response.get("action")
            if action and action.get("type") not in ["none", "speak_only"]:
                confirm = input(f"   Execute '{action['type']}'? (y/n): ").strip().lower()
                if confirm == "y":
                    execute_action(action)

            print()

        except KeyboardInterrupt:
            print("\n👋 Jarvis offline.")
            break


if __name__ == "__main__":
    main()
