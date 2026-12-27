# Showing a web app in a Windows desktop window

**Topic:** Windows & desktop apps
**Researched:** 2026-12-23
**Related:** [[Windows-11-Bubble-and-Mac-Style-UI]]
**Asked as:** web app as a desktop app · open it as an application instead of a website · website in its own window · pywebview · Edge app mode · page as its own window · window not a browser tab · application rather than a website

## Answer first
**Use pywebview with WebView2.** It uses the up-to-date browser already in Windows 11 and adds 6 MB.
Source of the numbers: JERRYBOT `docs/decisions/0040-room-window-pywebview.md`, which has the full tables.
Tested with JERRY's three.js room, production build, Windows 11, RTX 4070, 240 Hz screen.

## Comparison

| | pywebview (WebView2) | Edge app window | PyQt6 WebEngine | PyQt5 WebEngine |
|---|---|---|---|---|
| Browser | Chromium 159, updated by Windows | same | Chromium 140, fixed by the package | Chromium 83 |
| Result | works | works | works | blank page: too old for modern JavaScript |
| Frames a second | up to 240 | up to 240 | capped at 60 on any screen | none |
| Added to disk | 6 MB | 0 | 567 MB | 280 MB |

An Edge app window needs no install, but it is Edge's window, not your own.

## Traps

- A page opened from disk (`file://`) does not work: Chromium blocks module scripts. Serve it from a small local server.
- Keep one fixed port. Saved browser data belongs to the address, so a new port looks like lost data.
- The window has its own saved data; nothing carries over from the normal browser.
- The page wakes at every screen refresh, so limit the frame rate yourself. 240 to 60 at rest cut graphics card use from 8–9% to 1–4%.
- WebView2 ships with Windows 11 and most Windows 10 PCs
  ([Microsoft](https://learn.microsoft.com/microsoft-edge/webview2/concepts/distribution)). Windows updates it, so behavior can change.

## Versions
`pywebview` 6.2.1, `pythonnet` 3.2.1. Check for newer ones before reusing this.

## Sources
Measured on Mason's PC, 2026-12-23. Microsoft's page is linked above.
