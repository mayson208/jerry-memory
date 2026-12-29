# Vault Rules

> How anything new gets into JERRY's memory. For every agent, in every project, from 2026-12-26 on.
> `python scripts/check_vault.py` checks the rules marked ✔, and Git refuses a commit that breaks them.

## 1. Decide if it is worth keeping
- Save what would otherwise be looked up, measured or decided twice: findings, numbers, decisions and why, Mason's verdicts.
- Do not save what a project's own repo already says, or what only matters today.
- **It gets in** only with something Claude does not already know: exact numbers, something tested on this PC, Mason's decision, or a
  checked finding that is hard to look up. General advice, ready-made prompts and "how to" lists stay out.
- **It needs proof:** a link, a file, or a test on Mason's PC ✔. Read the page itself. Mark a guess as a guess, an untried idea as "not built".
- **It goes** when its project or subject is dropped, another note says the same, its facts are out of date and nobody checks them, or it
  turns out to be general advice. Save its useful facts in the note that stays, delete it, fix the links. No archive: Git keeps it.
  Ask Mason first when it holds their own decisions or plans.
- Search first (`jerry-brain` skill). If a note covers the subject, **update that note**. A second note on it is a mistake.

## 2. Put it in one place

| It is... | It goes in |
|---|---|
| Something looked up, measured or tested | `02-Research/`, one subject per note |
| A project starting, stopping or changing status | its line in `01-Projects/_INDEX.md` |
| Something to maybe build later | `04-Ideas/`, plus its line in `_INDEX.md` |
| A person | `03-People/` |
| How Mason wants things done | `05-Preferences/` |
| What happened on a day | `06-Sessions/YYYY-MM-DD.md` |
| Tools, accounts, standards | `07-Reference/` |
| A form to copy | `08-Templates/` |
| How the search engine works | `docs/` |

- Each fact lives in one note. Everywhere else links to it.
- No new top-level folder and no loose note in the root ✔. A new folder needs Mason's OK.
- Never move or rename a note without fixing every link to it. Tests and other projects point at these paths.

## 3. Write it the same way every time
- File name: `Words-With-Hyphens.md`, no spaces ✔. Name it by what someone would search for.
- The first line is one `# Title`, with no date in it ✔.
- Research notes then start with these lines ✔ (copy `08-Templates/Research-Template.md`):
  - `**Topic:**` a heading of `02-Research/_INDEX.md`, word for word
  - `**Researched:** YYYY-MM-DD`
  - `**Related:**` links to at least one other note
  - `**Asked as:**` three to six everyday ways to ask for it, split by ` · `. The automatic suggestions match on these, when the words
    of one stand close together in a message. Two words or more, or one name that means only this (`F40`). No phrase may stand in two notes ✔
- Then `## Answer first` ✔: the answer in two or three sentences, about 500 characters. **Other chats are handed exactly this text**, so it
  must be useful without the rest of the note. Over 650 characters is refused ✔.
- Say what a problem **looks like** ("letters crawl while the model spins"), not only its technical name: that is how it is asked, and the
  search reads the whole note. A small table of symptom and fix works well.
- At most 2,500 words ✔, better under 700. Longer means two subjects.
- Details after. Give units and versions. Say what was measured and what is a guess.
- End with `## Sources` ✔: links, or "Measured on Mason's PC". If a source is missing, say so. Never make one up.

## 4. Connect it
- Every note has a line in its folder's `_INDEX.md`, or in `00-HOME.md` if the folder has none ✔.
- That line says what the note answers. It is for people and for adding notes: lookups use the search, not the index.
- The counts in the table at the top of the research index are right ✔.
- Links are `[[Note-Name]]` and lead somewhere ✔. Never `file:///` links ✔: they only work on one PC. Write a path outside the vault as `code`.

## 5. Keep it true
- After changing notes that others look up, run `.venv/Scripts/python scripts/score_brain.py --test`. A shorter note that is no longer found is worse.
- Once a month, run `python scripts/brain_report.py`: it shows which notes help, which never do, and what was not found.
- When something changes, fix the old line. Do not add a second one that disagrees.
- A project's status is written in `01-Projects/_INDEX.md` only. The details are in that repo's `docs/STATE.md`.
- When Mason decides something, remove it from "Waiting for a decision" in `00-HOME.md`.
- A dropped idea keeps one line with the date and the reason.

## 6. Log the day
- One file per day. Add a `## Project: what` heading with a few bullets: what changed, what was decided, what is open.
- A separate `YYYY-MM-DD-Topic.md` is only for a long session, and the day's file links to it.
- Replace "Not summarized yet" in `06-Sessions/_INDEX.md` before the next day starts ✔.

## 7. Keep it safe
- **This repo is public.** No keys, passwords, email addresses, phone numbers ✔, private details about people, or anything a connected account returned.

## 8. Finish
1. Run `python scripts/check_vault.py` and fix what it lists.
2. Commit only your own files, by path, and push.

## 9. When a topic becomes a skill
A note stores what we know. A skill says what to do with it. Skills are few and short, because every description loads in every chat.
- When Mason says a result is wrong, save the lesson with `lesson.py` (`jerry-brain` skill). It enters [[05-Preferences/Corrections|Corrections]] after
  Mason's yes, and is then handed to every chat it fits.
- A topic becomes a skill when **two or more** are true: it was used in two tasks or projects; Mason corrected the same thing twice; getting
  it wrong costs a long render or a rebuild; a script or a short list can check it.
- First look for a skill that exists and fits. Adding five lines to it beats a new one.
- `python scripts/skill_maker.py gather "TOPIC"` collects the notes and corrections. Write `skills/NAME/SKILL.md` (100 lines at most, facts stay
  in the notes), then `check NAME` ✔.
- Try the same real task with and without it. Keep it only if the result is better, or as good for fewer tokens.
- Mason reads the draft and says yes. Then `install NAME`. If it stops helping, `remove NAME` and write down why.

New PC or fresh copy: run `git config core.hooksPath .githooks` once to switch the commit check on.
