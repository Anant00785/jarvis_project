"""
Actions Module
==============
Executes computer actions — mouse, keyboard, apps, browser, terminal
"""

import os
import time
import subprocess
import webbrowser
import pyautogui

# Safety: pause between actions
pyautogui.PAUSE = 0.3
pyautogui.FAILSAFE = True  # Move mouse to top-left corner to abort


# ── App paths on Windows ─────────────────────────────────────────
APP_MAP = {
    "chrome":      r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox":     r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "notepad":     "notepad.exe",
    "vscode":      "code",
    "calculator":  "calc.exe",
    "explorer":    "explorer.exe",
    "terminal":    "wt.exe",       # Windows Terminal
    "cmd":         "cmd.exe",
    "powershell":  "powershell.exe",
    "word":        "winword.exe",
    "excel":       "excel.exe",
    "paint":       "mspaint.exe",
    "task_manager":"taskmgr.exe",
    "spotify":     r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
}


def execute_action(action: dict):
    """
    Execute an action returned by the AI brain.
    
    Args:
        action: dict with 'type' and 'params' keys
    """
    action_type = action.get("type", "none")
    params = action.get("params", {})

    print(f"⚡ Action: {action_type} | Params: {params}")

    handlers = {
        "open_app":     _open_app,
        "type_text":    _type_text,
        "press_key":    _press_key,
        "click":        _click,
        "open_url":     _open_url,
        "run_command":  _run_command,
        "search_web":   _search_web,
        "screenshot":   _take_screenshot,
        "speak_only":   _noop,
        "none":         _noop,
    }

    handler = handlers.get(action_type, _unknown_action)
    handler(params)


# ── Individual Action Handlers ───────────────────────────────────

def _open_app(params: dict):
    app_name = params.get("app", "").lower()
    app_path = APP_MAP.get(app_name, app_name)  # fallback to raw name
    try:
        os.startfile(app_path) if app_path.endswith(".exe") else subprocess.Popen(app_path, shell=True)
        print(f"✅ Opened: {app_name}")
        time.sleep(1.5)  # Let app load
    except Exception as e:
        print(f"❌ Could not open {app_name}: {e}")


def _type_text(params: dict):
    text = params.get("text", "")
    time.sleep(0.3)
    pyautogui.write(text, interval=0.04)
    print(f"⌨️  Typed: {text}")


def _press_key(params: dict):
    key = params.get("key", "")
    if not key:
        return
    # Handle combos like "ctrl+c"
    if "+" in key:
        keys = [k.strip() for k in key.split("+")]
        pyautogui.hotkey(*keys)
    else:
        pyautogui.press(key)
    print(f"🔑 Pressed: {key}")


def _click(params: dict):
    x = params.get("x")
    y = params.get("y")
    if x is not None and y is not None:
        pyautogui.click(x, y)
        print(f"🖱️  Clicked: ({x}, {y})")
    else:
        print("⚠️ Click action missing x/y coordinates")


def _open_url(params: dict):
    url = params.get("url", "https://google.com")
    webbrowser.open(url)
    print(f"🌐 Opened URL: {url}")
    time.sleep(1.5)


def _run_command(params: dict):
    cmd = params.get("cmd", "")
    if not cmd:
        return
    print(f"💻 Running: {cmd}")
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=30
        )
        output = result.stdout or result.stderr
        print(f"📤 Output: {output[:300]}")
    except subprocess.TimeoutExpired:
        print("⚠️ Command timed out")
    except Exception as e:
        print(f"❌ Command error: {e}")


def _search_web(params: dict):
    query = params.get("query", "")
    url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
    webbrowser.open(url)
    print(f"🔍 Searching: {query}")


def _take_screenshot(params: dict):
    from modules.screen import save_screenshot
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    path = f"screenshot_{timestamp}.jpg"
    save_screenshot(path)
    print(f"📸 Screenshot saved: {path}")


def _noop(params: dict):
    pass  # No action needed


def _unknown_action(params: dict):
    print(f"⚠️ Unknown action type")
