# JERRY

**Repo:** https://github.com/mayson208/JERRYBOT
**Local:** `C:\Users\Rachel\Desktop\Coding\jerry`

---

## What JERRY Is Now (since 2026-12-23)

JERRY is a toon-shaded 3D cat in a penthouse room. He is **not a talking assistant**: no replies, no microphone, no
voice. He shows what is going on by moving and acting, for example when Claude Code is researching.

- **Room:** React, three.js and TypeScript in `companion/`, shown in a small desktop window (`desktop/room.py`, pywebview)
- **Decorating:** furniture moves on a grid; a wardrobe, a wallet and a shop. The goal is that everything in the room
  can be moved or removed, down to the bare floor
- **Models:** built in Blender, at most three jobs at a time on this PC
- **His brain:** this vault. Research is saved once in `02-Research/`, and the `jerry-brain` skill points any project to
  it, so it isn't looked up and paid for again
- **Current task and next step:** `docs/STATE.md` in the repo · plan: `docs/companion/PLAN.md`

---

# Paused: the original voice assistant

Everything below describes the first version. The code is still in the repo, but it is not being developed. The plan to
clone a friend's voice was dropped on 2026-12-21.

## What It Was
A voice-controlled desktop assistant with an orb window. It opened apps and games, set timers and volume, and answered out
loud. It was never tested end to end: the keys and a voice were still missing.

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

## Architecture

| File | Role |
|------|------|
| `main.py` | PyQt5 UI, orb animation, HUD overlay, pipeline orchestration |
| `brain.py` | Claude API, persistent conversation memory (memory.json) |
| `voice.py` | ElevenLabs TTS + Windows SAPI fallback |
| `listener.py` | Porcupine wake word + Whisper STT |
| `controller.py` | PC actions: apps, games, volume, timer, screenshots, history |
| `config.py` | All settings loaded from `.env` with sensible defaults |

## What It Can Do (Current Features)

- Open apps, launch games (Steam, Ubisoft, Epic, EA), search the web, tell the time
- Set, raise, lower or mute the volume of single apps, and set timers
- Take screenshots, recall the last 20 commands, and save the conversation as a .txt on the desktop
- Shorten old messages to save tokens; speak with the Windows voice when ElevenLabs is not set up

## UI Design

- A glowing orb whose color shows the state: blue (idle), cyan (listening), orange (thinking), green (speaking)
- An always-on-top pill in the bottom-right corner, the conversation as text, and a "Clear Memory" button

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

## Related

- [[04-Ideas/Jerry-Voice-Clone]] — Voice selection options
- [[07-Reference/API-Key-Locations]] — Where to find/store all keys
