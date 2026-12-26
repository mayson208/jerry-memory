# Claude Code and JERRY research reuse

**Topic:** Agent skills & Claude Code
**Researched:** 2026-12-22
**Related:** [[Agent-Skills-Shortlist]] · [[Hybrid-Search-BM25-vs-RRF]]

Checked 2026-12-22 on Mason's Windows machine.

## Automatic suggestions

[Claude Code skills](https://code.claude.com/docs/en/skills) in the personal skills folder are available across projects. A description gives Claude a choice about when to use a skill. For an automatic check, pair it with the [UserPromptSubmit hook](https://code.claude.com/docs/en/hooks#userpromptsubmit). The hook passes additional context back to Claude when it finds a relevant note.

The installed skill is `~/.claude/skills/jerry-brain`. Its source is `skills/jerry-brain` in this vault. The hook in `~/.claude/settings.json` runs the following command with a five-second timeout. Keep the other hooks in that file when reinstalling or removing this one.

```text
C:/Users/Rachel/Desktop/JERRY-MEMORY/.venv/Scripts/python.exe -I -X utf8 C:/Users/Rachel/.claude/skills/jerry-brain/scripts/suggest.py
```

## Token budget

The local SQLite search uses the existing vault index and updates changed notes. Prompt input arrives on standard input. The helper does not log prompts or call the network. A match adds up to two research filenames and line ranges to Claude's context. Since 2026-12-23 a direct `/jerry-brain` lookup runs the same script with the keywords as its argument, so it follows the same rules and returns locations only. Long messages are searched sentence by sentence, ignoring code, tags and file paths. Suggestions and the lines read from them still count toward the consuming model's context.

Since 2026-12-23 a suggestion needs a match with what a note is about: its name, its title and its line in `_INDEX.md`. At least two topic words must match, making up a quarter of the sentence, and one of them must be shared by four notes or fewer. Words in the text of a note no longer count, because nearly every message shares a few with some long note. Everyday words and messages written by a program are ignored, and a session hears of each note once. On the same 452 recent messages, the old rule gave suggestions for 321 and the new one for 28. A direct lookup accepts weaker matches.

`scripts/remind.py` is an optional `Stop` hook: after three or more web lookups with no note saved, it asks for one, once a session. Mason switched it on in `~/.claude/settings.json` on 2026-12-23. Before it existed, 4 of 12 sessions with that much web research had saved a note.

Before that change, the short query “Blender dramatic lighting” scored 6.8 locally. A minimum score of 8 missed it, so the suggestion helper also accepts 3 or higher when two keywords match the research title. Results are candidates to review, especially for version-sensitive topics.

## Sources
Tested on Mason's PC, 2026-12-22 and 2026-12-23. Other links are in the text above.
