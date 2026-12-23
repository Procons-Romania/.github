"""Build the raster inputs for the README banners.

    python extract_sprites.py <characters dir> <navbar logo png>

<characters dir> is apps/vector/public/certificates/characters in the
PROCONS monorepo (one 224x300 pixel-art PNG per program and variant).
<navbar logo png> is apps/web/public/Procons_NavBar_Logo.png.

Writes:
  data/characters.png   one character per program, 11 tiles of 224x300
                        side by side, in PROGRAMS order (palette PNG)
  data/logo-wordmark.png  the red PROCONS wordmark, cropped, 600 px wide
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

# Same order as build.PROGRAMS. The variant mix (neutral, woman, man)
# shows the range of characters the certificates use.
SHEET = [
    ("PCCF", "neutral"), ("PCSA", "woman"), ("PCPT", "man"), ("PCNG", "neutral"),
    ("PCAO", "woman"), ("PCAC", "man"), ("PCAS", "neutral"), ("PCQS", "woman"),
    ("PCAE", "man"), ("PCSC", "neutral"), ("PCAF", "woman"),
]
TILE_W, TILE_H = 224, 300


def characters(src: Path):
    sheet = Image.new("RGB", (TILE_W * len(SHEET), TILE_H))
    for i, (code, variant) in enumerate(SHEET):
        im = Image.open(src / f"{code}-{variant}.png").convert("RGB")
        assert im.size == (TILE_W, TILE_H), (code, im.size)
        sheet.paste(im, (i * TILE_W, 0))
    q = sheet.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(DATA / "characters.png", optimize=True)


def wordmark(src: Path):
    im = Image.open(src).convert("RGBA")
    px = im.load()
    w, h = im.size
    # keep only the red strokes (drops the white backing and faint guide line)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    po = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a > 0 and r > 120 and r > g + 60 and r > b + 60:
                po[x, y] = (r, g, b, a)
    out = out.crop(out.getbbox())
    nw = 600
    out = out.resize((nw, round(out.height * nw / out.width)), Image.Resampling.LANCZOS)
    out.save(DATA / "logo-wordmark.png", optimize=True)


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    characters(Path(sys.argv[1]))
    wordmark(Path(sys.argv[2]))
    for p in sorted(DATA.iterdir()):
        print(p.name, p.stat().st_size, Image.open(p).size)
