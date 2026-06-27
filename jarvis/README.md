# 🤖 JARVIS AI Desktop Assistant

> Voice-controlled AI agent that sees your screen and controls your PC  
> Built with Groq (LLaMA 4) + Python | By INFOSVENTRA

---

## ✨ Features

| Feature | What it does |
|---|---|
| 🎤 Voice Control | Say "Jarvis open Chrome" |
| 👀 Screen Vision | AI sees your screen in real-time |
| 🖱️ Mouse Control | Clicks anywhere on screen |
| ⌨️ Keyboard Control | Types text, presses shortcuts |
| 🌐 Browser Control | Opens URLs, searches Google |
| 💻 Terminal Control | Runs commands (git, npm, etc.) |
| 📸 Screenshots | Saves screen captures |
| 🚀 App Launcher | Opens any Windows app |

---

## 🚀 Quick Start (Windows)

### Step 1: Get Groq API Key (FREE)
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up → Create API Key
3. Copy the key

### Step 2: Setup
```bash
# Double-click setup.bat OR run in terminal:
setup.bat
```
This will:
- Create virtual environment
- Install all dependencies
- Open .env file for you to paste the key

### Step 3: Run
```bash
# Double-click run.bat OR:
python jarvis.py

# For text-only mode (no microphone needed):
python jarvis_text.py
```

### Step 4: Talk to Jarvis
```
You: "Jarvis open Chrome"
You: "Jarvis search for Python tutorials"
You: "Jarvis what's on my screen?"
You: "Jarvis open VS Code"
You: "Jarvis type hello world"
You: "Jarvis run git status"
You: "Jarvis open youtube dot com"
```

---

## 📁 Project Structure

```
jarvis/
├── jarvis.py          ← Main agent (voice mode)
├── jarvis_text.py     ← Text mode (for testing)
├── setup.bat          ← One-click setup
├── run.bat            ← One-click launch
├── requirements.txt   ← Python dependencies
├── .env.example       ← Config template
├── .env               ← Your config (don't share!)
└── modules/
    ├── screen.py      ← Screenshot & screen capture
    ├── voice.py       ← Listen (STT) + Speak (TTS)
    ├── brain.py       ← Groq AI integration
    └── actions.py     ← Execute computer actions
```

---

## 🧠 How It Works

```
You speak → Microphone → Speech Recognition
                              ↓
                     "Jarvis open Chrome"
                              ↓
                    Screenshot captured
                              ↓
                   Groq AI (LLaMA 4 Vision)
                   "I see desktop, will open Chrome"
                              ↓
                     Action: open_app(chrome)
                              ↓
                    Chrome opens on your PC
                              ↓
                  Jarvis speaks: "Opening Chrome!"
```

---

## ⚙️ Configuration (.env)

```env
GROQ_API_KEY=gsk_your_key_here      # Required
WAKE_WORD=jarvis                     # Change if you want
ELEVENLABS_API_KEY=                  # Optional (better voice)
```

---

## 🎯 Example Commands

```
"Jarvis open notepad"
"Jarvis search machine learning tutorials"
"Jarvis go to github.com"
"Jarvis type hello world in the editor"
"Jarvis press ctrl c"
"Jarvis take a screenshot"
"Jarvis run npm install"
"Jarvis what can you see on my screen?"
"Jarvis open calculator"
"Jarvis press alt tab"
```

---

## 🛠️ Troubleshooting

**Microphone not working?**
```bash
# Test microphone
python -c "import speech_recognition as sr; r = sr.Recognizer(); print(sr.Microphone.list_microphone_names())"
```

**pyaudio install fails?**
```bash
# Download wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
pip install PyAudio‑0.2.11‑cp311‑cp311‑win_amd64.whl
```

**Groq API error?**
- Check your API key in .env
- Make sure you have internet connection

---

## 🔮 Upcoming Features

- [ ] Browser automation with Playwright
- [ ] WhatsApp Web control
- [ ] VS Code integration
- [ ] Memory (remembers previous conversations)
- [ ] Custom wake words

---

## 👨‍💻 Built by INFOSVENTRA

> Anant — AI Engineer & Full Stack Developer
