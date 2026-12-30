"""Checks a stylesheet by number: can every text be read, and does it keep to few sizes?

python check_look.py app.css        works on CSS (--name) and JavaFX CSS (-name)
Names it looks for: ink, soft, sky, side, card, well, main, on-main, from, to,
good, warn, bad, violet and their -soft tints.
"""

import re
import sys
from pathlib import Path

TEXT, SIZES, CORNERS = 4.5, 7, 6
ON = ["sky", "side", "card", "well"]


def color(value):
    value = value.strip()
    if m := re.fullmatch(r"#([0-9a-fA-F]{6})", value):
        return [int(m[1][i : i + 2], 16) for i in (0, 2, 4)] + [1.0]
    if m := re.fullmatch(r"rgba?\(([^)]*)\)", value):
        parts = [float(x) for x in m[1].split(",")]
        return parts if len(parts) == 4 else parts + [1.0]
    return None


def over(top, below):
    return [top[i] * top[3] + below[i] * (1 - top[3]) for i in range(3)] + [1.0]


def light(c):
    line = [x / 255 for x in c[:3]]
    line = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in line]
    return 0.2126 * line[0] + 0.7152 * line[1] + 0.0722 * line[2]


def contrast(a, b):
    high, low = sorted((light(a), light(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def themes(css):
    """Every block that sets colors. A later theme keeps what it does not change."""
    known, out = {}, []
    for name, body in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        said = re.findall(r"(?<![\w-])--?([a-z0-9-]+)\s*:\s*([^;]+);", body)
        found = {k: c for k, v in said if (c := color(v))}
        if "ink" in found:
            known = known | found
            out.append((name.strip(), known))
    return out


def check(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    problems, blocks = [], themes(css)
    if not blocks:
        return ["no block of color names with 'ink' in it: put all colors in one place first"]
    for name, c in blocks:
        pairs = [(t, b, c[b]) for t in ("ink", "soft", "main") for b in ON if t in c and b in c]
        for t in ("main", "good", "warn", "bad", "violet"):
            if t in c and f"{t}-soft" in c and "card" in c:
                pairs.append((t, "its tint on card", over(c[f"{t}-soft"], c["card"])))
        pairs += [("on-main", b, c[b]) for b in ("from", "to") if b in c and "on-main" in c]
        for text, where, back in pairs:
            if (k := contrast(c[text], back)) < TEXT:
                problems.append(f"{name}: '{text}' on {where} is {k:.1f}, needs {TEXT}")
    rest = re.sub(r"[^{}]*\{[^{}]*(?<![\w-])--?ink\s*:[^{}]*\}", "", css)
    if loose := set(re.findall(r"#[0-9a-fA-F]{3,8}\b", rest)):
        problems.append(f"colors outside the color block: {', '.join(sorted(loose))}")
    for what, most in (("font-size", SIZES), ("background-radius|border-radius", CORNERS)):
        found = set(re.findall(rf"(?:{what})\s*:\s*([\d.]+)", css))
        if len(found) > most:
            values = ", ".join(sorted(found, key=float))
            problems.append(f"{what.split('|')[0]}: {len(found)} values ({values}), at most {most}")
    return problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    wrong = check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    print("\n".join(wrong) if wrong else "look: colors can be read, and sizes are few")
    sys.exit(bool(wrong))
