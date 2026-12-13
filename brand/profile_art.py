#!/usr/bin/env python3
"""Draw the banners and the ecosystem map used on every Kokeb Labs organization page.

Every organization page (`profile/README.md` in each organization's `.github` repository) opens with a banner and
shows the same map of the six organizations, with its own organization marked "You are here". Both are drawn here
from the organization list below and the mark in `brand/mark/`, in a light and a dark version, so the pages look
alike and a new organization or a new tagline is one edit and a re-run.

    python3 brand/profile_art.py            write brand/profile/*.svg
    python3 brand/profile_art.py --check    exit 1 if a file in brand/profile/ differs from what would be written

Standard library only. The pages load the files from this repository's main branch.
"""

from __future__ import annotations

import argparse
import random
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
OUT = HERE / "profile"
FONT = "Inter, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

# Colour tokens from brand/README.md.
NIGHT, INK, STAR, COPPER, TEAL, PAPER, MIST = (
    "#0E1726", "#1B2A41", "#F4B942", "#D9773B", "#2BB3A3", "#FAF7F0", "#C9D3E0")

THEMES = {
    "light": {"bg": PAPER, "edge": "#E7DFD0", "title": NIGHT, "text": INK, "muted": "#5B6678",
              "accent": "#9A4A17", "line": "#B9C2CF", "dot": "#8C97A8", "node": NIGHT, "mark": "mark.svg",
              "here": COPPER, "glow": "#F3E3D3"},
    "dark": {"bg": NIGHT, "edge": INK, "title": PAPER, "text": MIST, "muted": "#8E9BB0",
             "accent": STAR, "line": "#33445E", "dot": "#56677F", "node": STAR, "mark": "mark-dark.svg",
             "here": COPPER, "glow": "#1F2D44"},
}

# The organizations, in the order the map draws them round the centre. `title` is the banner's big word.
ORGS = {
    "kokeb-labs": {"short": "Kokeb Labs", "title": "Kokeb Labs",
                   "tagline": "An open ecosystem for connected hardware, from the chip to the cloud.",
                   "caption": ["Home, standards", "and shared tools"]},
    "kokeb-labs-drivers": {"short": "Drivers", "title": "Drivers",
                           "tagline": "Open C++ drivers for the chips on embedded boards.",
                           "caption": ["Open chip drivers", "for any MCU"]},
    "kokeb-labs-boards": {"short": "Boards", "title": "Boards",
                          "tagline": "Open development boards, documented from need to test.",
                          "caption": ["Open hardware", "you can build on"]},
    "kokeb-labs-hil": {"short": "HIL", "title": "HIL",
                       "tagline": "Real hardware that people and agents can share safely.",
                       "caption": ["Real boards,", "shared safely"]},
    "kokeb-labs-robotics": {"short": "Robotics", "title": "Robotics",
                            "tagline": "Tools to design, simulate and run robots.",
                            "caption": ["Design, simulate", "and run robots"]},
    "kokeb-labs-platform": {"short": "Platform", "title": "Platform",
                            "tagline": "The software connected devices run on and talk to.",
                            "caption": ["Device software,", "fleet and apps"]},
}
RING = ["kokeb-labs-platform", "kokeb-labs-drivers", "kokeb-labs-boards", "kokeb-labs-hil", "kokeb-labs-robotics"]


def star_path(cx: float, cy: float, r: float, pinch: float = 0.16) -> str:
    """A four-point star like the mark's, with curved sides."""
    k = r * pinch
    return (f"M{cx:.1f},{cy - r:.1f} Q{cx + k:.1f},{cy - k:.1f} {cx + r:.1f},{cy:.1f} "
            f"Q{cx + k:.1f},{cy + k:.1f} {cx:.1f},{cy + r:.1f} Q{cx - k:.1f},{cy + k:.1f} {cx - r:.1f},{cy:.1f} "
            f"Q{cx - k:.1f},{cy - k:.1f} {cx:.1f},{cy - r:.1f} Z")


def mark(theme: dict, x: float, y: float, size: float) -> str:
    """The real mark from brand/mark/, placed at (x, y) and scaled to `size` pixels."""
    svg = (HERE / "mark" / theme["mark"]).read_text(encoding="utf-8")
    inner = re.search(r"<g[^>]*>(.*)</g>", svg, re.S).group(1)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({size / 512:.4f})">{inner}</g>'


def starfield(t: dict, w: int, h: int, seed: int, count: int, keep_out: tuple[float, float, float, float]) -> str:
    """A quiet field of small stars, the same every run, kept clear of the text area."""
    rnd = random.Random(seed)
    parts = []
    x0, y0, x1, y1 = keep_out
    placed = 0
    while placed < count:
        x, y = rnd.uniform(20, w - 20), rnd.uniform(16, h - 16)
        if x0 <= x <= x1 and y0 <= y <= y1:
            continue
        placed += 1
        r = rnd.choice([1.2, 1.6, 2.0, 2.4])
        op = rnd.choice([0.35, 0.5, 0.65])
        if rnd.random() < 0.18:
            parts.append(f'<path d="{star_path(x, y, r * 3.2)}" fill="{t["accent"]}" opacity="{op}"/>')
        else:
            parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["dot"]}" opacity="{op}"/>')
    return "".join(parts)


def svg_open(w: int, h: int, label: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>')


def banner(org: str, theme_name: str) -> str:
    t, o = THEMES[theme_name], ORGS[org]
    w, h = 1280, 320
    main = org == "kokeb-labs"
    label = f"Kokeb Labs {o['short']}" if not main else "Kokeb Labs"
    out = [svg_open(w, h, f"{label}: {o['tagline']}")]
    out.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t["bg"]}" stroke="{t["edge"]}" '
               'stroke-width="2"/>')
    out.append(starfield(t, w, h, seed=sum(map(ord, org)), count=46, keep_out=(40, 40, 1010, 290)))
    # A large, faint copy of the star on the right, cut by the card's edge.
    out.append(f'<path d="{star_path(1182, 168, 176, 0.14)}" fill="none" stroke="{t["accent"]}" stroke-width="2" '
               'opacity="0.24"/>')
    out.append(f'<path d="{star_path(1182, 168, 106, 0.14)}" fill="none" stroke="{t["here"]}" stroke-width="2" '
               'opacity="0.3"/>')
    out.append(mark(t, 64, 70, 180))
    tx = 278
    if main:
        out.append(f'<text x="{tx}" y="150" font-family="{FONT}" font-size="76" font-weight="700" '
                   f'fill="{t["title"]}" letter-spacing="-1">Kokeb <tspan fill="{t["accent"]}">Labs</tspan></text>')
        out.append(f'<text x="{tx + 2}" y="196" font-family="{FONT}" font-size="25" fill="{t["text"]}">'
                   f'{escape(o["tagline"])}</text>')
        out.append(f'<text x="{tx + 2}" y="238" font-family="{FONT}" font-size="19" fill="{t["muted"]}" '
                   'letter-spacing="3">PLATFORM · DRIVERS · BOARDS · HIL · ROBOTICS</text>')
    else:
        out.append(f'<text x="{tx + 2}" y="112" font-family="{FONT}" font-size="20" font-weight="600" '
                   f'fill="{t["accent"]}" letter-spacing="5">KOKEB LABS</text>')
        out.append(f'<text x="{tx}" y="186" font-family="{FONT}" font-size="78" font-weight="700" '
                   f'fill="{t["title"]}" letter-spacing="-1">{escape(o["title"])}</text>')
        out.append(f'<text x="{tx + 2}" y="232" font-family="{FONT}" font-size="25" fill="{t["text"]}">'
                   f'{escape(o["tagline"])}</text>')
    out.append("</svg>")
    return "".join(out) + "\n"


def ecosystem_map(here: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 1280, 680
    cx, cy, rx, ry = 640, 330, 470, 220
    import math

    pos = {}
    for i, org in enumerate(RING):
        a = math.radians(-90 + i * 72)
        pos[org] = (cx + rx * math.cos(a), cy + ry * math.sin(a))
    pos["kokeb-labs"] = (cx, cy + 6)
    names = ", ".join(ORGS[o]["short"] for o in RING)
    label = (f"Map of the Kokeb Labs ecosystem: Kokeb Labs at the centre with its standards and shared tools, "
             f"surrounded by {names}. You are here: {ORGS[here]['short']}.")
    out = [svg_open(w, h, label)]
    out.append(f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="22" fill="{t["bg"]}" stroke="{t["edge"]}" '
               'stroke-width="2"/>')
    out.append(starfield(t, w, h, seed=7 + sum(map(ord, here)), count=34, keep_out=(470, 220, 810, 500)))
    # The orbit and the spokes.
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{t["line"]}" '
               'stroke-width="2" stroke-dasharray="2 10" stroke-linecap="round"/>')
    out.append(f'<circle cx="{cx}" cy="{cy + 6}" r="92" fill="{t["glow"]}" opacity="0.6"/>')
    # Clear the orbit behind each label first, so the nodes drawn next sit on top.
    for org in RING:
        x, y = pos[org]
        o = ORGS[org]
        r = 30
        ty = y + r + (52 if org == here else 42)
        cw = max(len(o["short"]) * 19, max(len(c) for c in o["caption"]) * 11) + 28
        out.append(f'<rect x="{x - cw / 2:.1f}" y="{ty - 32:.1f}" width="{cw:.1f}" height="92" rx="14" '
                   f'fill="{t["bg"]}"/>')
    for org, (x, y) in pos.items():
        o = ORGS[org]
        centre = org == "kokeb-labs"
        is_here = org == here
        r = 44 if centre else 30
        if is_here:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 26}" fill="{t["glow"]}"/>')
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 26}" fill="none" stroke="{t["here"]}" '
                       'stroke-width="3"/>')
        elif not centre:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 16}" fill="{t["bg"]}"/>')
        if centre:
            out.append(mark(t, x - 56, y - 60, 112))
        else:
            out.append(f'<path d="{star_path(x, y, r)}" fill="{t["here"] if is_here else t["node"]}"/>')
        ty = y + r + (52 if is_here else 42)
        weight = "700"
        out.append(f'<text x="{x:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="{FONT}" font-size="30" '
                   f'font-weight="{weight}" fill="{t["title"]}">{escape(o["short"])}</text>')
        for j, line in enumerate(o["caption"]):
            out.append(f'<text x="{x:.1f}" y="{ty + 30 + j * 24:.1f}" text-anchor="middle" font-family="{FONT}" '
                       f'font-size="20" fill="{t["muted"]}">{escape(line)}</text>')
        if is_here:
            ly = ty + 92 if centre else y - r - 40
            out.append(f'<rect x="{x - 74:.1f}" y="{ly - 24:.1f}" width="148" height="34" rx="17" '
                       f'fill="{t["here"]}"/>')
            out.append(f'<text x="{x:.1f}" y="{ly:.1f}" text-anchor="middle" font-family="{FONT}" font-size="17" '
                       f'font-weight="700" fill="{NIGHT}" letter-spacing="1">YOU ARE HERE</text>')
    out.append("</svg>")
    return "".join(out) + "\n"


def files() -> dict[str, str]:
    result = {}
    for org in ORGS:
        for theme in THEMES:
            suffix = "" if theme == "light" else ".dark"
            result[f"banner-{org}{suffix}.svg"] = banner(org, theme)
            result[f"map-{org}{suffix}.svg"] = ecosystem_map(org, theme)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="fail if brand/profile/ is not up to date")
    args = parser.parse_args()
    wanted = files()
    if args.check:
        stale = [n for n, text in wanted.items()
                 if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != text]
        extra = sorted(p.name for p in OUT.glob("*.svg") if p.name not in wanted) if OUT.exists() else []
        for name in stale + extra:
            print(f"brand/profile/{name} is out of date; run python3 brand/profile_art.py", file=sys.stderr)
        return 1 if stale or extra else 0
    OUT.mkdir(exist_ok=True)
    for name, text in wanted.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(wanted)} files to brand/profile/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
