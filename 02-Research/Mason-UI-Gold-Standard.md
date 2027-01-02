# Mason's gold standard for app screens

**Topic:** Windows & desktop apps
**Researched:** 2027-01-02
**Related:** [[Windows-11-Bubble-and-Mac-Style-UI]], [[Desktop-Window-for-a-Web-App]]
**Asked as:** gold standard UI · dashboard UI · overhaul the UI · app looks bad · structurally sound UI · front end UI

## Answer first
A strict grid that feels alive. The frame: a fixed menu on the left, title and search on top, one slim line for messages, equal panels. The feeling (Mason,
2027-01-02: "more addicting", "immersed"): pure black, white points and hairlines, small monospaced readouts, and one big live 3D landscape made of real
data that reacts to the mouse. Color only when something needs the user. Nothing floats over the page. Build it with the `dashboard-ui` skill.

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

## The mood picture of 2027-01-02
"Not exactly what I want to see, but it is the aesthetic": a tall black poster. A mountain of thousands of white points fills the upper half, a lower ridge
below it, and two dotted charts at the foot. Around it columns of tiny numbers, thin rules, a few small boxes and two or three large numbers. No color at all.

What turned it into a working screen in Game Ready Toolkit (Mason, 2027-01-02: "much better", "very happy with how they turned out"):
- The mountain is data: one peak per processor thread, busiest in the middle, depth is the last minute. Live load is lively even on a resting PC.
- 560 x 150 points, each shared over four pixels so that it moves without flicker. Steep sides need points *between* two columns, or a peak looks empty.
  More columns in the middle, and about one point in nine floats loose above the surface.
- 31 pictures a second in plain Java used 3 to 10% of one processor thread, and nothing while the window is not in front.
- Black `#000000`, ink `#F4F6F8`, quiet text `#9EA5AB`, hairline `#2B2F32`, amber `#FFB020`, red `#FF7A6E`. Parts of a whole differ in brightness and outline.
- JetBrains Mono for names and numbers, Segoe UI for sentences. Sizes 11, 12, 13, 20, 24 and 44. No round corners. The chosen thing is inverted.
- It pulls in by reacting: drag turns it, pointing names a peak, a change sends light through it, pages make it fly. No streaks or fake urgency.

## Numbers of the first version (navy)
Mason: "it doesn't look bad", but it did not pull them in.
- Dark: menu `#0C0B18`, page and insets `#121120`, panels `#1A1930`, text `#F4F5FB`, quiet text `#A6A9C4`, blue `#4FA6FF`, button `#1B5FDB` to `#0A78AE`.
- Data on dark: `#3B8EEA`, `#199E70`, `#C98500`, `#D55181`, `#9085E9`, in that order, and gray `#565875` for "nothing to say".
- Font Montserrat (500, 600, 700). Sizes 11, 12, 13, 14, 16, 20, 22. Distances 4, 8, 12, 16, 24. Corners 12 for panels, 8 inside.
- Menu 216 wide, icons only (68) under a window of 1080. Details beside a list are 270 to 340 wide, and open under the line when there is less than 860.

## How Mason's taste got here
1. A plain window: "needs a complete overhaul", wants it bubbly, fun, clean, and clear about what every setting does.
2. Loose round cards over floating bubbles, with a talking face in the corner. Mason answered with the gold standard picture.
3. The dashboard. The face became the logo, and every message got a fixed place in the strip.

4. "Needs to look more addicting", with the point mountain as the mood. The frame stayed, the navy, the rings and the face went.

The wish for plain words stayed the whole way.

## Sources
- Mason's messages and pictures of 2026-12-29, 2026-12-30 and 2027-01-02, in the Game Ready Toolkit chat.
- Measured on Mason's PC: pictures of all pages at three window sizes in both themes, and `check_look.py` for contrast.
