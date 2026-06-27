"""
Screen Capture Module
=====================
Takes screenshot and converts to base64 for AI vision
"""

import mss
import base64
from PIL import Image
from io import BytesIO


def capture_screen(monitor_index: int = 1, quality: int = 60) -> str:
    """
    Capture the screen and return as base64 JPEG string.
    
    Args:
        monitor_index: Which monitor (1 = primary)
        quality: JPEG quality 1-95 (lower = smaller = faster API call)
    
    Returns:
        Base64-encoded JPEG string
    """
    with mss.mss() as sct:
        monitor = sct.monitors[monitor_index]
        screenshot = sct.grab(monitor)

        # Convert to PIL Image
        img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")

        # Resize to reduce token usage (1280px wide max)
        max_width = 1280
        if img.width > max_width:
            ratio = max_width / img.width
            new_size = (max_width, int(img.height * ratio))
            img = img.resize(new_size, Image.LANCZOS)

        # Convert to base64
        buffer = BytesIO()
        img.save(buffer, format="JPEG", quality=quality)
        buffer.seek(0)
        b64 = base64.b64encode(buffer.read()).decode("utf-8")

    return b64


def save_screenshot(path: str = "last_screen.jpg"):
    """Save a screenshot to disk (for debugging)"""
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        screenshot = sct.grab(monitor)
        img = Image.frombytes("RGB", screenshot.size, screenshot.bgra, "raw", "BGRX")
        img.save(path, "JPEG", quality=70)
    print(f"📸 Screenshot saved to {path}")
