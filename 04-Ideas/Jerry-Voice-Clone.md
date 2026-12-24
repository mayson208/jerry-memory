# JERRY Voice Selection

> **Status:** Open — original plan dropped 2026-12-21
> Cloning the real Jerry's voice one-to-one via ElevenLabs is **no longer the plan**. The name was an
> offhand early choice, not a concept worth building the voice around. A different voice model will
> be used instead, and the project itself may be renamed eventually.

---

## What JERRY needs

Just a `ELEVENLABS_VOICE_ID` that `voice.py` can pass to the ElevenLabs TTS call. Nothing in the
codebase assumes a *cloned* voice — any valid voice ID works, and `voice.py` already falls back to
Windows SAPI when ElevenLabs isn't configured. So this is a pure preference decision, not a blocker.

## Options

| Option | Cost | Notes |
| :--- | :--- | :--- |
| **ElevenLabs Voice Library** | Free / included | Hundreds of pre-made and community voices, already licensed for use through the platform. Lowest-friction path — browse, copy the ID, done. |
| **ElevenLabs Voice Design** | Included | Generate a synthetic voice from a text prompt (age, accent, tone). Gives JERRY a voice that's distinctly *its own* rather than borrowed. Good fit if the project gets renamed. |
| **Instant Voice Clone (own voice)** | Free tier | Clone Mason's own voice from 1–3 min of audio. No consent or licensing question since it's their own. |
| **Professional Voice Clone** | Paid subscription | Higher fidelity; only worth it once a voice choice is locked in. |

## One caution worth noting

If the voice is meant to imitate a specific **celebrity, actor, or other public figure**, that's a
real problem rather than a technical one: ElevenLabs' terms prohibit cloning identifiable voices
without consent, accounts get terminated for it, and because JERRYBOT is a **public repo** with a
demo GIF planned, it would be visible. Voice Design sidesteps this entirely — a generated voice can
sound exactly as characterful without borrowing anyone's identity.

## Recommendation

Start with **Voice Design**. It gives JERRY an original voice, costs nothing extra, carries no
licensing question, and if the project gets renamed later the voice won't be tied to the old name
either. Swap in a Professional Clone later only if the synthetic voice doesn't hold up.

## Next step

Browse ElevenLabs → Voice Lab → Voice Design, generate 2–3 candidates, paste the chosen ID into
`ELEVENLABS_VOICE_ID` in the JERRY repo's `.env` (see `.env.example`), and run the pipeline test.

## Related

- [[../01-Projects/JERRY]] — project brief and setup checklist
- [[../03-People/Jerry]] — the person the project was named after
