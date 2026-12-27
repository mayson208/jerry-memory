# Restyling Windows 11 to look bubbly or Mac-like

**Topic:** Windows & desktop apps
**Researched:** 2026-12-24
**Why:** Asked what it would take to turn the taskbar into a floating bubble and restyle the rest of the UI.
**Related:** [[Desktop-Window-for-a-Web-App]]
**Asked as:** change the Windows taskbar · Windows 11 look like Mac · Mac style dock · bubble taskbar · Windows 11 UI

## Answer first
The taskbar, Start menu, quick settings and notification center can be restyled with Windhawk themes. The Settings app mostly can't, beyond colors and dark mode (own judgment, not sourced). Pick: Windhawk with its "DockLike" taskbar theme, because it restyles the real taskbar, so tray and notifications keep working. Update Windows first, since a feature update can break the look.

## Options
| Tool | What it is | Trade-off |
|---|---|---|
| Windhawk | Free, open source; mods injected into Explorer and other processes | Can break after updates; injection is a concern with anti-cheat |
| MyDockFinder | About $5 on Steam; most Mac-like | Separate layer over the desktop, one developer |
| Seelen UI | Free, open source; replaces much of the desktop, needs WebView2 | More powerful, more fragile; don't run with another dock |
| Own dock | Drawn over a hidden taskbar | Tray, previews, badges and multi-monitor must be rebuilt |

## Games and anti-cheat
- Windhawk skips many game folders by default, by path, including `Riot Games`. More can be added under "Process exclusion list".
- No confirmed bans found, and no official all-clear either. Cautious route: exclude game folders and close it before anti-cheat games.

## Windows versions
- 23H2 (build 22631) Home and Pro: updates ended 2025-11-11. Enterprise and Education: 2026-11-10.
- 24H2 Home and Pro are also out of support. 25H2 Home and Pro end October 2027. 26H2 has been out since September 2026.

## Not found
RAM figures for any of these tools, and a source stating which builds the Windhawk styler mods support. Measure and check before installing.

## Sources
Read as search summaries, not full pages.
- https://windhawk.net/mods/windows-11-taskbar-styler
- https://github.com/ramensoftware/windhawk/wiki/Injection-targets-and-critical-system-processes
- https://www.techspot.com/article/3187-windows-taskbar-customization/
- https://github.com/eythaann/seelen-ui
- https://bleepingcomputer.com/news/microsoft/microsoft-windows-11-23h2-reaches-end-of-support-in-30-days
- https://www.bleepingcomputer.com/news/microsoft/microsoft-windows-11-24h2-home-and-pro-reached-end-of-support/
