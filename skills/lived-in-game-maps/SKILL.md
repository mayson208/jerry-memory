---
name: lived-in-game-maps
description: Dress and light a game map so everything in it looks like it belongs there, without getting in the way of a fight. Use when Mason wants a map, street, room or corner to feel real, less plain or empty, or wants props, small details, lamps or a border added.
---

# Game maps that feel lived in

Every object has a cause: someone put it there, or water, wind or gravity did. Work on one spot at a time, and finish it before the next. Making the models themselves, and light settings in the engine, belong to other skills.

## Steps
1. **Check the layout is settled.** Mason has played it in gray and moves on. Dressing a layout that still changes is thrown away. *Done when* Mason's yes is written in the project.
2. **Name the owner of each stretch of wall,** one line each: a bar's back door, a closed shop, an apartment, nobody. Look at two or three real photos of such a place. *Done when* every wall of the spot has an owner.
3. **Write the prop sheet** before building (`--example` below shows one). For each prop: its cause, real size, place, and what it is connected to. No cause means no prop. *Done when* the check script passes.
4. **Place the systems first:** drains, pipes, meter boxes, cables, AC units, lamps. They explain where everything else goes.
5. **Then one big prop, 2 to 4 medium, 5 to 10 small,** touching or leaning on each other. Leave an empty stretch beside them at least as wide. *Done when* it reads from far, from close and while standing in it.
6. **Marks last:** streaks under a source, dirt at the foot of a wall, litter where wind or water would leave it.
7. **Light it.** Each pool of light has a lamp you can see, in the same color. One base (cold or warm), its opposite where people are, and one rare accent. *Done when* you can point at the source of every light, and the darkest-dressed fighter shows in the darkest spot while moving.
8. **Close the edges.** The world goes on past the border: a skyline, streets that lead away, and a reason nobody can go there.
9. **Take away about a fifth,** then show Mason a picture from the player's camera, with a fighter in it.

## Mistakes already made
- **Props looked sprinkled in.** Mason asked three times for details that belong there. A list of causes fixed it; more props did not.
- **The map ended in a low wall.** Mason wanted a skyline and alleys going on behind a black mist, with no way around it.
- **A black fighter vanished** against a dark wall. Fighters now have a pale rim. Test this before dressing the next wall.
- **Puddles turned lavender** because reflections still showed the engine's daytime sky. Give reflections a dark one.
- **Reference photos were too dark to fight in.** Take their mood and raise the brightness.
- **Size changes that were too big.** When Mason says "a tiny bit too small", 12.5% was right.

## Check before showing it
```powershell
python "C:/Users/Rachel/Desktop/JERRY-MEMORY/skills/lived-in-game-maps/scripts/check_props.py" sheet.json
```

It fails on a prop without a cause, a cable or pipe with a loose end, a stain or light with no source, a wrong real size, detail that sticks out between 0.3 and 2.7 m, and twins side by side at the same angle. `--example` prints a sheet to fill in. Then, by eye, from the player's camera:
- Nothing floats or sinks at floor level.
- Blur the picture: the big shapes and the fighters still read.
- Run and wall-run a full lap. Nothing snags, and what looks solid is solid.
- Both players get equal light and equal cover.
- Brands are invented, and foreign signs are checked by someone who reads them.

## Notes
- `02-Research/Map-Small-Details-and-Prop-Placement.md`: what each kind of owner has, real sizes, scatter and physics settings.
- `02-Research/Map-Light-Fixtures-and-Night-Lighting.md`: lamp types, colors, heights, and the values already tried in the game.
- `02-Research/Deadlock-New-York-Map-Art-and-Layout.md`: only when choosing the style or layout of a new map.

All in `C:/Users/Rachel/Desktop/JERRY-MEMORY/`.
