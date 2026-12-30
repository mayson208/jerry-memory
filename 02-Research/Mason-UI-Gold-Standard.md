# Mason's gold standard for app screens

**Topic:** Windows & desktop apps
**Researched:** 2026-12-30
**Related:** [[Windows-11-Bubble-and-Mac-Style-UI]], [[Desktop-Window-for-a-Web-App]]
**Asked as:** gold standard UI · dashboard UI · overhaul the UI · app looks bad · structurally sound UI · front end UI

## Answer first
A dark, near-black navy dashboard on a strict grid: a fixed menu on the left, the page title with search on top, one slim line below it, a row of equal
panels (a summary list and thin rings with a number inside), then one wide chart. Three darkness steps make the depth, not shadows. Color is only for
meaning and data. Nothing floats over the page. Build it with the `dashboard-ui` skill.

## Where it comes from
On 2026-12-30 Mason sent a picture of a crypto dashboard on a laptop and called it the gold standard, asking for a "much more structurally sound UI".
The picture is a stock image, so it is described here and not copied. Colors were read from its pixels, which carry a purple cast from the photo.

## What makes it work
| Part | In the picture | What it does |
|---|---|---|
| Menu | About a fifth of the width, darker than the page, icons with words, two groups, the open page in blue with a bar at the edge | You always know where you are |
| Foot of the menu | Light and dark switch, one bright blue-to-cyan button | The only loud button |
| Top | Title left, search right, then one slim strip | Same place on every page |
| First row | One summary list and three rings, all equally high | The answer in two seconds |
| Rings | Thin, round ends, small gaps, the main number inside, all parts named below with their value | Can be read without guessing colors |
| Wide chart | Tabs left, time range right, scale on the right side, green above and red below, a small reading at the pointer | The detail for who wants it |
| Depth | Menu `#0E0D1F`, panel `#161527`, inset list `#0F0E20` | Calm: no lines or shadows needed |

## Numbers that worked in Game Ready Toolkit
Mason has not judged them yet.
- Dark: menu `#0C0B18`, page and insets `#121120`, panels `#1A1930`, text `#F4F5FB`, quiet text `#A6A9C4`, blue `#4FA6FF`, button `#1B5FDB` to `#0A78AE`.
- Data on dark: `#3B8EEA`, `#199E70`, `#C98500`, `#D55181`, `#9085E9`, in that order, and gray `#565875` for "nothing to say".
- Font Montserrat (500, 600, 700). Sizes 11, 12, 13, 14, 16, 20, 22. Distances 4, 8, 12, 16, 24. Corners 12 for panels, 8 inside.
- Menu 216 wide, icons only (68) under a window of 1080. Details beside a list are 270 to 340 wide, and open under the line when there is less than 860.

## How Mason's taste got here
1. A plain window: "needs a complete overhaul", wants it bubbly, fun, clean, and clear about what every setting does.
2. Loose round cards over floating bubbles, with a talking face in the corner. Mason answered with the gold standard picture.
3. The dashboard. The face became the logo, and every message got a fixed place in the strip.

The wish for plain words stayed the whole way.

## Sources
- Mason's messages and picture of 2026-12-29 and 2026-12-30, in the Game Ready Toolkit chat.
- Measured on Mason's PC: pictures of all pages at three window sizes in both themes, and `check_look.py` for contrast.
