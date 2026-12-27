# Tech Stack Preferences

## Primary Language
**Python 3.12** — the default for all projects. A game or a web page uses what fits it: see the end of this note

## UI / Desktop
**PyQt5** — dark futuristic aesthetic, always

## AI
- **Claude API (Anthropic)** — brain/reasoning for all AI projects
- Always use the latest capable model. Look its name up each time (this note used to say `claude-sonnet-4-20250514`, now old)

## Voice
- **ElevenLabs** — TTS for JERRY and future projects (JERRY is silent for now)
- **OpenAI Whisper** — speech-to-text
- **Porcupine (Picovoice)** — wake word detection

## Browser Automation
**playwright-cli** — Claude uses this for browser tasks

## Media Processing
**FFmpeg v8.1** — video/audio processing (full build with NVENC/CUDA GPU support)

## Version Control
- **Git + GitHub** — every project has its own repo
- Always push after meaningful changes

## Payments
**Stripe** — for SaaS projects (Stripe CLI installed)

## Used in current projects
- **JERRY's room:** TypeScript, React, three.js, with Blender models and a small Python window ([[01-Projects/JERRY|JERRY]])
- **Movement shooter:** C# in Unity with Photon Fusion ([[Game-Engine-for-a-1v1-Movement-Shooter]])

## OS & Environment
- **Windows 11**
- Shell: bash (via Claude Code / Git Bash)
