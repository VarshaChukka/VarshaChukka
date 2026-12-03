"""Draws text as vector outlines, so the typography renders identically on GitHub."""
import html, json, pathlib

G = json.loads((pathlib.Path(__file__).resolve().parent / "data" / "glyphs.json").read_text(encoding="utf-8"))

def width(s, size, cls="b", spacing=0):
    return sum(G[cls].get(c, [550])[0] for c in s) * size / 1000 + spacing * len(s)

def text(x, y, s, size, cls="b", fill="#4A3F4B", anchor="start", spacing=0):
    s, x = str(s), float(x)
    if any(c not in G[cls] for c in s):  # characters outside the Latin set use a system font
        return f'<text x="{x}" y="{y}" font-family="Georgia,serif" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{html.escape(s)}</text>'
    x -= width(s, size, cls, spacing) * {"start": 0, "middle": .5, "end": 1}[anchor]
    k, pen, out = size / 1000, 0.0, []
    for c in s:
        adv, d = G[cls][c]
        if d:
            out.append(f'<path transform="translate({pen:.0f})" d="{d}"/>')
        pen += adv + spacing / k
    return f'<g fill="{fill}" transform="translate({x:.2f} {y}) scale({k:.5f})">{"".join(out)}</g>'

def wrap(s, size, maxw, cls="b"):
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if cur and width(trial, size, cls) > maxw:
            lines.append(cur); cur = word
        else:
            cur = trial
    return lines + [cur]
