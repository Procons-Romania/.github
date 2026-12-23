"""Small helpers for hand-built animated SVG banners.

Everything here produces plain SVG + CSS: no JavaScript, no external
resources. Fonts are subset to the glyphs each banner uses and embedded as
WOFF2 data URIs; raster art is embedded as PNG data URIs.
"""
import base64
import io
from html import escape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE / "fonts"
DATA_DIR = HERE / "data"

# Brand tokens (from the PROCONS web design tokens and the VECTOR program colours)
BG = "#080808"
SURFACE = "#111111"
RAISED = "#161616"
LINE = "#222222"
TEXT = "#f5f5f5"
MUTED = "#a3a3a3"
FAINT = "#6b6b6b"
ACCENT = "#ff2d2d"
ACCENT_DEEP = "#8a0f14"
ACCENT_SOFT = "#ff6b6b"
ALERT = "#ff4d4d"
OK = "#22e58b"
WARN = "#ffb627"
SAND = "#f5f5f5"

FONTS = {
    # key: (file, css family, fallback stack, copyright line)
    "display": ("Archivo-CondensedExtraBold.ttf", "PxDisplay", "'Arial Narrow',Arial,sans-serif",
                "Archivo: Copyright 2020 The Archivo Project Authors (https://github.com/Omnibus-Type/Archivo), SIL OFL 1.1"),
    "mono": ("GeistMono-Regular.ttf", "PxMono", "ui-monospace,Menlo,monospace",
             "Geist Mono: Copyright 2024 The Geist Project Authors (https://github.com/vercel/geist-font), SIL OFL 1.1"),
    "pixel": ("Silkscreen-Regular.ttf", "PxPixel", "ui-monospace,monospace",
              "Silkscreen: Copyright 2001 The Silkscreen Project Authors (https://github.com/googlefonts/silkscreen), SIL OFL 1.1"),
}


def b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def png_uri(name: str) -> str:
    return "data:image/png;base64," + b64((DATA_DIR / name).read_bytes())


def woff2_uri(font_key: str, chars: set) -> str:
    path = FONT_DIR / FONTS[font_key][0]
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern"]
    opts.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]  # keep copyright + licence
    opts.hinting = False
    opts.notdef_outline = True
    font = TTFont(path)
    sub = subset.Subsetter(opts)
    sub.populate(text="".join(sorted(chars)) + " ")
    sub.subset(font)
    font.flavor = "woff2"
    buf = io.BytesIO()
    font.save(buf)
    return "data:font/woff2;base64," + b64(buf.getvalue())


def f(v):
    """Compact number formatting."""
    if isinstance(v, float):
        s = f"{v:.2f}".rstrip("0").rstrip(".")
        return s if s not in ("-0", "") else "0"
    return str(v)


class Banner:
    def __init__(self, name, w, h, title, label, dur):
        self.name, self.w, self.h = name, w, h
        self.title, self.label, self.dur = title, label, dur
        self.body = []
        self.defs = []
        self.css = []
        self.still_css = []
        self.used = {k: set() for k in FONTS}
        self._n = 0

    # ---- ids / css -------------------------------------------------
    def uid(self, prefix="a"):
        self._n += 1
        return f"{prefix}{self._n}"

    def add(self, *parts):
        self.body.extend(parts)

    def keyframes(self, stops, dur=None, timing="linear", count="infinite", extra=""):
        """stops: [(seconds, 'css decls'), ...]. Returns a class name that runs them."""
        dur = dur or self.dur
        name = self.uid("k")
        stops = sorted(stops, key=lambda s: s[0])
        if stops[0][0] > 0:
            stops.insert(0, (0, stops[0][1]))
        if stops[-1][0] < dur:
            stops.append((dur, stops[-1][1]))
        body = "".join(f"{f(round(t / dur * 100, 3))}%{{{d}}}" for t, d in stops)
        self.css.append(f"@keyframes {name}{{{body}}}")
        self.css.append(f".{name}{{animation:{name} {f(dur)}s {timing} {count}{extra}}}")
        return name

    def window(self, t_on, t_off, fade=0.3, base=1, dur=None, lo=0, hi=1):
        """Opacity window: lo -> hi at t_on, hi -> lo at t_off."""
        dur = dur or self.dur
        st = [(0, f"opacity:{lo}"), (max(0, t_on - fade), f"opacity:{lo}"), (t_on, f"opacity:{hi}")]
        if t_off is not None and t_off < dur:
            st += [(t_off, f"opacity:{hi}"), (min(dur, t_off + fade), f"opacity:{lo}")]
        return self.keyframes(st, dur)

    # ---- text -----------------------------------------------------
    def text(self, s, x, y, font="mono", size=14, fill=TEXT, anchor="start", ls=None,
             cls="", attrs="", weight=None):
        self.used[font].update(s)
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        l = f' letter-spacing="{f(ls)}"' if ls else ""
        c = f' class="f{font[0]} {cls}"'.replace(" \"", "\"")
        return (f'<text x="{f(x)}" y="{f(y)}"{c} font-size="{f(size)}" fill="{fill}"{a}{l}'
                f'{" " + attrs if attrs else ""}>{escape(s)}</text>')

    # ---- pixel art --------------------------------------------------
    @staticmethod
    def pixels(rows, palette, x=0, y=0, s=1, attrs=""):
        """Draw a character grid as one crisp <path> per colour."""
        runs = {}
        for yy, row in enumerate(rows):
            xx = 0
            while xx < len(row):
                ch = row[xx]
                if ch in palette:
                    x0 = xx
                    while xx < len(row) and row[xx] == ch:
                        xx += 1
                    runs.setdefault(ch, []).append(f"M{x0} {yy}h{xx - x0}v1h-{xx - x0}z")
                else:
                    xx += 1
        paths = "".join(f'<path fill="{palette[ch]}" d="{"".join(d)}"/>' for ch, d in runs.items())
        t = f"translate({f(x)} {f(y)})" + (f" scale({f(s)})" if s != 1 else "")
        return f'<g class="px" transform="{t}"{" " + attrs if attrs else ""}>{paths}</g>'

    # ---- output -----------------------------------------------------
    def render(self):
        faces = []
        for key, chars in self.used.items():
            if not chars:
                continue
            check_glyphs(key, chars)
            fam = FONTS[key][1]
            faces.append(f"@font-face{{font-family:{fam};src:url({woff2_uri(key, chars)}) format('woff2')}}")
        fam_css = "".join(
            f".f{k[0]}{{font-family:{v[1]},{v[2]}}}" for k, v in FONTS.items() if self.used[k])
        credits = " | ".join(FONTS[k][3] for k in FONTS if self.used[k])
        css = "".join(faces) + (
            ".px{shape-rendering:crispEdges}"
            "text{font-kerning:normal}"
        ) + fam_css + "".join(self.css) + (
            "@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important}"
            + "".join(self.still_css) + "}"
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img" '
            f'aria-label="{escape(self.label)}">'
            f"<title>{escape(self.title)}</title>"
            f"<!-- Generated by tools/readme-art/build.py. Fonts embedded as subsets under the "
            f"SIL Open Font License 1.1: {escape(credits)}. -->"
            f"<style>{css}</style>"
            f"<defs>{''.join(self.defs)}</defs>"
            f"{''.join(self.body)}</svg>"
        )


_METRICS = {}


def _metrics(font_key):
    if font_key not in _METRICS:
        t = TTFont(FONT_DIR / FONTS[font_key][0])
        _METRICS[font_key] = (t.getBestCmap(), t["hmtx"].metrics, t["head"].unitsPerEm)
    return _METRICS[font_key]


def measure(s, font="mono", size=14, ls=0):
    """Advance width of s in px (no kerning), including letter-spacing."""
    cmap, hmtx, upm = _metrics(font)
    w = 0
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None:
            raise ValueError(f"glyph {ch!r} missing from {font}")
        w += hmtx[g][0]
    return w * size / upm + ls * len(s)


def check_glyphs(font, chars):
    cmap = _metrics(font)[0]
    missing = sorted(c for c in chars if ord(c) not in cmap and c != " ")
    if missing:
        raise ValueError(f"{font} lacks glyphs: {missing}")
