---
name: dashboard-ui
description: Build or overhaul an app's screens to Mason's gold standard, a strict black and white grid around one living picture made of real data. Use when Mason wants a UI, front end, dashboard, settings page or app window made, redesigned, cleaner or less messy, in any language. Not for game HUDs.
---

# Screens to Mason's gold standard

The skeleton comes first: a fixed frame, a grid, and one place for each kind of thing. Colors and charm go on a skeleton that already works in gray. The gold standard in words and numbers is in `02-Research/Mason-UI-Gold-Standard.md` of the vault (`C:/Users/Rachel/Desktop/JERRY-MEMORY`).

## Steps
1. **Read the note,** and any picture Mason sent: enlarge it and name its regions, their share of the width, and the darkness steps. *Done when* you can draw the frame as boxes from memory.
2. **List the questions the app answers,** one page each, most used first. The first page is the overview: the state of everything at one glance. *Done when* every existing function has a page, and no page has two jobs.
3. **Give every kind of thing one place:** menu, title, search, messages, main button, details. *Done when* you can say where an error, a long text and an empty list appear.
4. **Write the parts once:** panel, inset, list line, small label, button, choice tabs, ring, chart, list with details beside it. Pages only put parts together. *Done when* no page file holds a color, a font size or a distance.
5. **Put colors in one block** per theme, by job (`ink`, `soft`, `card`, `well`, `main`, `good`...). One bright button a page. Data colors have their own names.
6. **Fill it with true numbers.** Each ring, tile and chart shows something the app really read. Choose what the wide chart shows by what changes over time. Nothing real to show means no chart, but an empty state that says what to do.
7. **Write the words short and plain:** a name, one sentence, and the rest (good for, downside, proof) in the details. Labels must fit at the smallest width, so shorten the word, not the font.
8. **Decide the narrow window:** the menu keeps only icons, panels go two by two, details open under their line.
9. **Take pictures** of every page, in both themes and three sizes, plus a problem message, an open question and an empty list, and look at each. *Done when* the checks below pass and you have looked, not only run them.
10. **Show Mason** the running app and ask what feels off. Write the verdict in the note, in Mason's words.

## Make it pull people in
Mason on a correct but still dashboard: "needs to look more addicting", "immersed". So after the skeleton:
- **One hero** made of the app's own live data, big, behind the readouts, and present on every page (small in the header). Ask what the app reads that never stands still.
- **It answers the hand:** drag, point, and a visible reaction to every real change. Text may settle out of noise, in a quarter of a second at most.
- **Say what it shows** in one plain line, and keep decoration out of the data.
- **Pay for it honestly:** cap the frame rate, stop when not in front, stand still for people who switched animations off, and measure the processor time.
- **Pull by being alive and useful,** never by streaks, fake urgency or made-up scores.

## Mistakes already made
- **Correct but lifeless.** Navy panels and rings: "not bad", and Mason asked for an overhaul.
- **Cards on a long scrolling page.** Pretty, but no structure: Mason answered with the gold standard. Pages fill the window, and only lists scroll.
- **A message floating over the page.** It covered buttons. Messages have a fixed strip: good news leaves by itself, problems stay until closed.
- **Recoloring in place of rebuilding.** A picture from Mason is about the layout first.
- **Hidden parts still took room** and pushed a chart out of its panel. Hidden must also mean "not laid out".
- **Menu cut off at its edge,** because the scroller around it chose its own width. Set the width on the outer part.
- **The search box had the cursor at the start,** so it looked busy. Give the first focus to the menu.
- **Values like "+0.0%".** Zero is "0%".
- **Names repeated** in the details that open right under the same name.

## Check before showing it
```powershell
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/dashboard-ui/scripts/check_look.py" app.css
```

It fails on text that is hard to read, colors outside the color block, and too many font sizes or corner sizes. Then:
- A tool in the project takes the pictures (with motion off, then a few more with it on) and names every text that is cut off or leaves its panel. JavaFX example: `Look.java` and `look.ps1` in Game Ready Toolkit. Web: Playwright, comparing `scrollWidth` with `clientWidth`.
- Everything works with Tab, Enter and Escape, and the focus can be seen.
- Every state has a word or an icon next to its color.
- Chart colors pass the `dataviz` skill's check.

## Notes
- `02-Research/Mason-UI-Gold-Standard.md`: the picture in words, sizes and colors that worked, and Mason's verdicts.
- Corrections, line "Interfaces": small, out of the way, always closable.
