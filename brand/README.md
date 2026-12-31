# Brand

The Kokeb Labs mark is **K1**: a four-point star drawn as three nested stars, with a small companion star. The layers
stand for the stack: driver, core, board. The finished files are in [`mark/`](mark); use those, not anything in `out/`.

![Kokeb Labs mark](mark/mark-1024.png)

The colours, the logo files and the brand guide come from one source, the brand kit of the hardware platform
(`kits/brand` in `board-platform`, version 2.0.1). The files here are copies of its `dist/logo/`. Change them there and
copy them again, never here. [`generate.py`](generate.py) keeps the concepts that led to the mark; it writes only to
`out/`, and its drawing of K1 (`k1-arcs`) is older than the files in `mark/`.

## Using the mark

- Below 64 px (favicons, avatars, the docs header) use the small version, `mark-small.svg`: the solid star and its
  companion, without the inner lines, which blur at that size.
- On dark backgrounds use `mark-dark.svg`. For one colour, `mark-mono.svg` takes `currentColor`.
- The gap round the companion star is empty, so the mark works on every plain background.
- Keep clear space of at least the companion star's width on every side. Don't recolour, stretch, rotate or outline
  it, and don't add effects.
- `wordmark.svg` is the mark with "Kokeb Labs" beside it; `wordmark-dark.svg` is for dark backgrounds.

## Concepts tried

| Key | Idea |
| --- | --- |
| `twinkle` | A four-point star with a pin-1 hole, as printed on a chip package, and a small companion star |
| `die-star` | A chip die whose package pads grow into a starburst |
| `trace-star` | Eight copper traces leave a centre pad, jog 45 degrees and end in vias |
| `phase-star` | Three sine-edged stars 120 degrees apart: the three phases that drive a motor |
| `constellation-k` | The K of Kokeb as a constellation, its brightest star where the arms meet |
| `eight-point` | A filled eight-point star with a ring at its centre, after the eight-pointed stars of Ethiopian textiles |

Later rounds (Twinkle variants, binary, contour, via and pad stars, the finalists) are in `TWINKLE_FAMILY`,
`SHORTLIST`, `FINAL` and `K_FINAL` in `generate.py`. K1 combined the contour layers with the binary star's calm
shape, without vias.

## Files

| File | Use |
| --- | --- |
| `mark.svg`, `mark-1024.png` | On light backgrounds |
| `mark-dark.svg`, `mark-dark-1024.png` | On dark backgrounds |
| `mark-mono.svg` | One colour (`currentColor`): engraving, single-colour print |
| `mark-small.svg` | Below 64 px |
| `avatar.svg`, `avatar-500.png` | Organization avatar; the mark also fits GitHub's circle crop |
| `favicon.svg`, `favicon-16/32/64.png` | Browser tabs and docs sites |
| `social.svg`, `social.png` | Repository social preview, 1280 x 640 |
| `wordmark.svg`, `wordmark-dark.svg` | Mark and name, for headers |
| `name.svg`, `name-dark.svg` | The name alone, as in the banners |

## Organization pages

Every organization page (`profile/README.md` in each organization's `.github` repository) opens with a banner and
shows the same map of the six organizations, with its own one marked "You are here". Both are drawn by
[`profile_art.py`](profile_art.py) from the organization list at its top and the mark above, in a light and a dark
version, into [`profile/`](profile). The pages load them from this repository's `main` branch, so a new organization
or a new tagline is one edit here and a re-run, and every page follows.

```bash
python3 brand/profile_art.py            # -> brand/profile/*.svg
python3 brand/profile_art.py --check    # what CI runs: fails if a file is out of date
```

Each page also carries the same row of links to the six organizations and the same "Travel the ecosystem" table, so
a visitor can move from any organization to any other.

## Colour tokens

| Token | Hex | Use |
| --- | --- | --- |
| `black` | `#0B0B0C` | Dark backgrounds, text on light |
| `gold` | `#E8B84A` | The star and one accent; text and buttons on black |
| `gold-700` | `#7E5C12` | Gold for text and links on light |
| `ivory` | `#F7F6F2` | Light backgrounds, text on dark |
| `gray` | `#4D4C4A`, `#B4B3AF` | Secondary text on light, on dark |

Gold is never a warning, a state or a signal. A warning is black on yellow `#FFD21E` with its sign and a word.

The text is IBM Plex Sans, IBM Plex Mono for code (SIL Open Font License, [`PLEX-LICENSE.txt`](PLEX-LICENSE.txt)). The
logo files and the banners hold their text as outlines, so they need no installed font; `plex-glyphs.json` has the
outlines for the banners.

## Before the mark goes on products

Run a trademark search for the name and a similar-mark check for the mark in the countries you sell in.
