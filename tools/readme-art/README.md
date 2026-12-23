# readme-art

Generator for the animated pixel-art banners in `assets/readme/`, used by `profile/README.md`.

Each banner is a single SVG with CSS `@keyframes`: no JavaScript, no external requests. Fonts (Archivo, Geist Mono, Silkscreen, OFL) and sprites are embedded as data URIs, every file has `role="img"`, a `<title>` and an `aria-label`, and `prefers-reduced-motion` shows a still frame.

## Build

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py
```

The output is written to `../../assets/readme/`. Each file must stay under 1 MB.

## Files

- `build.py`: the banners (hero, services, vector, certify, scutul, research, credits) and the three buttons.
- `svglib.py`: the `Banner` helper, colour tokens, font subsetting and glyph checks.
- `sprites.py`: the 11 PROCONS VECTOR programs, operator sprites, icons and Scut.
- `extract_sprites.py`: cuts `data/characters.png` into character tiles.
- `fonts/`: the three fonts and their licence (`OFL.txt`).

## Checks before publishing

```bash
grep -lE 'href="https?:|url\(https?:' ../../assets/readme/*.svg   # must print nothing
grep -rn '199[0]' ../.. --exclude-dir=.venv --exclude-dir=.git      # must print nothing
```
