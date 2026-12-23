# JERRY

**Status:** 🟢 Active. A cat who lives in his room on Rachel's desktop
**Repo:** https://github.com/mayson208/JERRYBOT
**Local:** `C:\Users\Rachel\Desktop\Coding\jerry`

---

## What JERRY Is Now (since 2026-12-23)

JERRY is a toon-shaded 3D cat in a penthouse room. He is **not a talking assistant**: no replies, no microphone, no
voice. He shows what is going on by moving and acting, for example when Claude Code is researching.

- **Room:** React, three.js and TypeScript in `companion/`, shown in a small desktop window (`desktop/room.py`, pywebview)
- **Decorating:** furniture moves on a grid; a wardrobe, a wallet and a shop. The goal is that everything in the room
  can be moved or removed, down to the bare floor
- **Models:** built in Blender, one job at a time
- **His brain:** this vault. Research is saved once in `02-Research/`, and the `jerry-brain` skill points any project to
  it, so it isn't looked up and paid for again
- **Current task and next step:** `docs/STATE.md` in the repo · plan: `docs/companion/PLAN.md`

---

# Paused: the original voice assistant

Everything below describes the first version. The code is still in the repo, but it is not being developed. The plan to
clone a friend's voice was dropped on 2026-12-21.

## What It Was
JERRY is Rachel's personal AI desktop assistant. Named after her real friend Jerry — an offhand naming choice early on, not a deep tie to the person; a rename is on the table eventually. Voice-controlled, always-on HUD companion.

---

## Tech Stack

| Layer | Tool |
|-------|------|
| Language | Python 3.12 |
| UI | PyQt5 (dark futuristic HUD) |
| Wake Word | Porcupine ("Hey Jerry") — auto-loads `hey_jerry.ppn` if present |
| Speech-to-Text | OpenAI Whisper (runs locally) |
| Brain | Claude API — `claude-sonnet-4-20250514` |
| Text-to-Speech | ElevenLabs (fallback: Windows SAPI via pyttsx3) |
| PC Control | pyautogui, pycaw |

---

## Architecture

| File | Role |
|------|------|
| `main.py` | PyQt5 UI, orb animation, HUD overlay, pipeline orchestration |
| `brain.py` | Claude API, persistent conversation memory (memory.json) |
| `voice.py` | ElevenLabs TTS + Windows SAPI fallback |
| `listener.py` | Porcupine wake word + Whisper STT |
| `controller.py` | PC actions: apps, games, volume, timer, screenshots, history |
| `config.py` | All settings loaded from `.env` with sensible defaults |

---

## What It Can Do (Current Features)

- **Open apps** — Chrome, Spotify, Discord, File Explorer, Notepad, etc.
- **Launch games** — Steam, Ubisoft, Epic, EA — searches by name across all launchers
- **Search the web** — opens Google in default browser
- **Take screenshots** — saves timestamped PNG to Desktop
- **Tell time/date** — natural language response
- **Control volume** — set, raise, lower, mute individual apps (e.g. "lower Spotify")
- **Set timers** — "Set a 10 minute timer" → fires callback when done
- **Command history** — recalls last 20 commands this session
- **Save conversation** — exports full chat to timestamped .txt on Desktop
- **Memory summarization** — compresses old messages to save tokens while preserving context
- **Speak without keys** — falls back to Windows SAPI voice when ElevenLabs isn't configured
- **Custom wake word** — auto-loads `hey_jerry.ppn` if present; falls back to "bumblebee"

---

## Configuration (`.env`)

All tuneable settings are `.env`-overridable — no code changes needed:

```
ANTHROPIC_API_KEY=
ELEVENLABS_API_KEY=
ELEVENLABS_VOICE_ID=
PORCUPINE_ACCESS_KEY=
OPENAI_API_KEY=          # optional — future Whisper API fallback

AI_MODEL=claude-sonnet-4-20250514
WAKE_WORD=hey jerry
WHISPER_MODEL=base
MEMORY_MAX_MSGS=200
SAMPLE_RATE=16000
RECORD_SECONDS=8
SILENCE_THRESHOLD=500
```

---

## UI Design

- Animated glowing orb — state-coded: blue (idle) → cyan (listening) → orange (thinking) → green (speaking)
- Always-on-top HUD pill in bottom-right corner
- Real-time conversation transcript
- "Clear Memory" button

---

## Progress Checklist

- [x] Full scaffold built
- [x] Pushed to GitHub (https://github.com/mayson208/JERRYBOT)
- [x] CLAUDE.md added
- [x] Command history + timer system
- [x] Conversation export + memory summarization
- [x] All settings .env-overridable
- [x] Windows SAPI fallback TTS (works without ElevenLabs keys)
- [x] hey_jerry.ppn auto-load system
- [x] requirements.txt organized with version pins + pyttsx3
- [ ] API keys filled in `.env`
- [ ] TTS voice chosen → `ELEVENLABS_VOICE_ID` updated
- [ ] hey_jerry.ppn downloaded from console.picovoice.ai
- [ ] Full pipeline tested end-to-end

---

## Next Steps

1. Fill in `.env` with real API keys (Anthropic, ElevenLabs, Porcupine)
2. Pick a TTS voice → see [[../04-Ideas/Jerry-Voice-Clone]]
3. Download `hey_jerry.ppn` from console.picovoice.ai → place in project root
4. Run `pip install -r requirements.txt` → `python main.py`
5. Test full pipeline: wake word → STT → Claude → ElevenLabs → UI response

---

## Related

- [[../04-Ideas/Jerry-Voice-Clone]] — Voice selection options
- [[../07-Reference/API-Key-Locations]] — Where to find/store all keys
