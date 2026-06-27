"""
Brain Module — Groq AI
=======================
Sends screen + command to Groq LLM, gets back action instructions
"""

import os
import json
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ── System Prompt ────────────────────────────────────────────────
SYSTEM_PROMPT = """You are JARVIS, an AI desktop assistant running on Windows.
You can SEE the user's screen and CONTROL their computer.

When the user gives you a command:
1. Analyze what you see on screen (if image provided)
2. Decide what action to take
3. Respond with a JSON object ONLY — no extra text

Response format:
{
  "message": "What you say out loud to the user",
  "action": {
    "type": "ACTION_TYPE",
    "params": {}
  }
}

Available action types:
- "open_app"       → params: {"app": "chrome"/"notepad"/"vscode"/"calculator"}
- "type_text"      → params: {"text": "hello world"}
- "press_key"      → params: {"key": "enter"/"ctrl+c"/"alt+tab"}
- "click"          → params: {"x": 500, "y": 300}
- "open_url"       → params: {"url": "https://github.com"}
- "run_command"    → params: {"cmd": "git clone https://..."}
- "search_web"     → params: {"query": "python tutorials"}
- "screenshot"     → params: {}
- "speak_only"     → params: {} (just respond verbally, no action)
- "none"           → params: {} (nothing to do)

If you cannot determine a clear action, use "speak_only".
ALWAYS return valid JSON. Never return plain text.

Examples:
User: "open chrome"
→ {"message": "Opening Chrome for you!", "action": {"type": "open_app", "params": {"app": "chrome"}}}

User: "what's on my screen"
→ {"message": "I can see [description of screen]", "action": {"type": "speak_only", "params": {}}}
"""


def ask_groq(user_command: str, screen_image_b64: str | None = None) -> dict:
    """
    Send user command + optional screen image to Groq.
    
    Args:
        user_command: What the user said/typed
        screen_image_b64: Base64 JPEG of screen (optional)
    
    Returns:
        Dict with 'message' and 'action' keys
    """
    messages = []

    # Build user message
    if screen_image_b64:
        # Use vision model
        user_content = [
            {
                "type": "image_url",
                "image_url": {
                    "url": f"data:image/jpeg;base64,{screen_image_b64}"
                }
            },
            {
                "type": "text",
                "text": f"User command: {user_command}\n\nLook at the screen and respond with the appropriate JSON action."
            }
        ]
        model = "meta-llama/llama-4-scout-17b-16e-instruct"  # Groq vision model
    else:
        user_content = f"User command: {user_command}"
        model = "llama-3.3-70b-versatile"  # Groq fast text model

    messages.append({"role": "user", "content": user_content})

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                *messages
            ],
            temperature=0.3,
            max_tokens=500,
        )

        raw = response.choices[0].message.content.strip()

        # Clean up JSON if wrapped in code blocks
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        result = json.loads(raw)
        return result

    except json.JSONDecodeError:
        # Fallback if Groq returns non-JSON
        return {
            "message": response.choices[0].message.content,
            "action": {"type": "speak_only", "params": {}}
        }
    except Exception as e:
        print(f"❌ Groq error: {e}")
        return {
            "message": "Sorry, I had trouble processing that request.",
            "action": {"type": "none", "params": {}}
        }


def ask_groq_text(prompt: str) -> str:
    """Simple text-only Groq call — no vision, no action parsing"""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.5,
            max_tokens=300,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {e}"
