"""Original pixel sprites drawn for the PROCONS README banners.

The small full-body operator wears a dark hood trimmed in a PROCONS VECTOR
program colour, with glowing eyes. Scut is a pixel take on the Scutul Digital
shield mascot. Each sprite is a grid of characters; the palette maps
characters to colours, '.' is empty.
"""
from svglib import ACCENT, ALERT, MUTED, OK, SAND, TEXT

OUT = "#050505"

# PROCONS VECTOR programs: code, name, colour, light, course code (None = coming soon)
PROGRAMS = [
    ("PCCF", "Cybersecurity Foundations", "#ffb627", "#ffd36b", "CYB-100"),
    ("PCSA", "SOC Analyst", "#22d3ee", "#a5f3fc", "DEF-200"),
    ("PCPT", "Penetration Tester", "#ff2d2d", "#ff6a4d", "ATK-200"),
    ("PCNG", "NIS2 & GRC Practitioner", "#a855f7", "#d8b4fe", "GRC-200"),
    ("PCAO", "AI Officer", "#22e58b", "#a7f3d0", "AIC-200"),
    ("PCAC", "AI Compliance Specialist", "#ff3d9a", "#fbcfe8", "AIC-201"),
    ("PCAS", "AI Security Specialist", "#ff7a1a", "#fdba74", None),
    ("PCQS", "Quantum-Safe Cryptography Specialist", "#e2e8f0", "#f8fafc", None),
    ("PCAE", "AI Engineer", "#a3e635", "#d9f99d", None),
    ("PCSC", "Smart Contract Auditor", "#6366f1", "#a5b4fc", None),
    ("PCAF", "AI Foundations", "#3b82f6", "#93c5fd", None),
]


def program(code):
    return next(p for p in PROGRAMS if p[0] == code)


# --- hooded operator: 12 x 17 ---------------------------------------------
OP_TOP = [
    "....kkkk....",
    "...kooook...",
    "..kohhhhok..",
    ".kohkkkkhok.",
    ".kohekkehok.",
    ".kohkkkkhok.",
    "..kohkkhok..",
    ".kSoohhooSk.",
    "kSshhhhhhsSk",
    "kSshhoohhsSk",
    "kSshhhhhhsSk",
    "kgkoooooookg",
    ".kksssssskk.",
]
OP_LEGS_A = [
    "..kssk.kssk.",
    ".kssk...kssk",
    ".kbbk...kbbk",
    "kbbbk...kbbk",
]
OP_LEGS_B = [
    "...kssssk...",
    "...ksskssk..",
    "...kbbkbbk..",
    "..kbbbkbbbk.",
]
OP_LEGS_STAND = [
    "..ksskksk...",
    "..kssk.kssk.",
    "..kbbk.kbbk.",
    ".kbbbk.kbbbk",
]


def hood_palette(color=ACCENT, eyes=None):
    return {
        "k": OUT, "o": color, "h": "#1c1c1f", "e": eyes or color,
        "S": "#2a2a2e", "s": "#141416", "g": "#202024", "b": "#0c0c0e",
    }


def program_palette(code):
    _, _, color, light, _ = program(code)
    return hood_palette(color, light)


def operator(frame="stand"):
    legs = {"a": OP_LEGS_A, "b": OP_LEGS_B, "stand": OP_LEGS_STAND}[frame]
    return OP_TOP + legs


# --- icons ----------------------------------------------------------------
SERVER = [
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
    "kddddddddddk",
    "kdLdddddmmdk",
    "kddddddddddk",
    "kkkkkkkkkkkk",
]


def server_palette(led):
    return {"k": "#2a2a2e", "d": "#121214", "L": led, "m": "#38383e"}


DOC = [
    "kkkkkkkk....",
    "kwwwwwwkk...",
    "kwwwwwwkwk..",
    "kwggggwkkkk.",
    "kwwwwwwwwwk.",
    "kwgggggggwk.",
    "kwwwwwwwwwk.",
    "kwgggggggwk.",
    "kwwwwwwwwwk.",
    "kwggggwwwwk.",
    "kwwwwwwwwwk.",
    "kkkkkkkkkkk.",
]
DOC_PAL = {"k": "#2a2a2e", "w": TEXT, "g": MUTED}

ENVELOPE = [
    "kkkkkkkkkkkkkk",
    "kwwwwwwwwwwwwk",
    "kowwwwwwwwwwok",
    "kwoowwwwwwoowk",
    "kwwwoowwoowwwk",
    "kwwwwwoowwwwwk",
    "kwwwwwwwwwwwwk",
    "kwwwwwwwwwwwwk",
    "kkkkkkkkkkkkkk",
]
ENVELOPE_PAL = {"k": "#2a2a2e", "w": TEXT, "o": ACCENT}
PHISH_PAL = {"k": "#5a1414", "w": "#ffd6d6", "o": ALERT}
SAFE_PAL = {"k": "#0e3a28", "w": "#d9fbe9", "o": OK}

HOOK = [
    "..kk.",
    ".k..k",
    ".k..k",
    "....k",
    "...k.",
    "..k..",
    "..k..",
    "k.k..",
    ".k...",
]

INBOX = [
    "kkkkkkkkkkkkkk",
    "kddddddddddddk",
    "kddddddddddddk",
    "kddddddddddddk",
    "kddddddddddddk",
    "kkkkdddddddkkk",
    "kooookkkkkoook",
    "kooooooooooook",
    "kkkkkkkkkkkkkk",
]
INBOX_PAL = {"k": "#38383e", "d": "#121214", "o": "#26262b"}

LOOKING_GLASS = [
    "...kkkkk....",
    "..koooook...",
    ".kowwwwwok..",
    ".kowwwwwok..",
    ".kowwwwwok..",
    ".kowwwwwok..",
    "..koooook...",
    "...kkkkkkk..",
    "........kkk.",
    ".........kkk",
    "..........kk",
]
LOOKING_GLASS_PAL = {"k": "#38383e", "o": ACCENT, "w": "#1a1a1e"}

STAR = [
    ".....k.....",
    "....kok....",
    "....kok....",
    "kkkkoookkkk",
    ".koooooook.",
    "..koooook..",
    "..koooook..",
    ".kookkkook.",
    ".kok...kok.",
    ".kk.....kk.",
]
STAR_PAL = {"k": "#7a2a10", "o": "#ffb627"}

SHIELD = [
    "kkkkkkkkkk",
    "kooooooook",
    "kowwwwwwok",
    "kowwwwwwok",
    "kowwwwwwok",
    "kowwwwwwok",
    ".kowwwwok.",
    ".kowwwwok.",
    "..kowwok..",
    "...kook...",
    "....kk....",
]
SHIELD_PAL = {"k": "#0e3a28", "o": OK, "w": "#0f2a20"}

CHECK = [
    "......kk",
    ".....kk.",
    "kk..kk..",
    ".kkkk...",
    "..kk....",
]

CROSS = [
    "kk...kk",
    ".kk.kk.",
    "..kkk..",
    ".kk.kk.",
    "kk...kk",
]

CHIP = [
    "..k.k.k.k.k..",
    "..k.k.k.k.k..",
    "kkkkkkkkkkkkk",
    ".kdddddddddk.",
    "kkdooooooodkk",
    ".kdodddddodk.",
    "kkdodLLLdodkk",
    ".kdodddddodk.",
    "kkdooooooodkk",
    ".kdddddddddk.",
    "kkkkkkkkkkkkk",
    "..k.k.k.k.k..",
    "..k.k.k.k.k..",
]
CHIP_PAL = {"k": "#2a2a2e", "d": "#121214", "o": ACCENT, "L": "#ffc2c2"}

FLAG = [
    "kk.......",
    "kooooooo.",
    "koooooo..",
    "kooooooo.",
    "kk.......",
    "kk.......",
    "kk.......",
    "kk.......",
]
FLAG_PAL = {"k": SAND, "o": ACCENT}

BUG = [
    "..k.....k..",
    "...k...k...",
    "...ooooo...",
    "o.ooooooo.o",
    ".ooooooooo.",
    "oooookooooo",
    ".ooookoooo.",
    "o.oookooo.o",
    "...ooooo...",
]
BUG_PAL = {"k": "#7a1a1a", "o": ALERT}

CUBE = [
    "...kkkk...",
    ".kkttttkk.",
    "kttttttttk",
    "kllttttrrk",
    "kllllrrrrk",
    "kllllrrrrk",
    "kllllrrrrk",
    "kllllrrrrk",
    ".kkllrrkk.",
    "...kkkk...",
]


def cube_palette(color):
    return {"k": "#2a2a2e", "t": color, "l": "#1c1c1f", "r": "#121214"}


LOCK = [
    "...kkkk...",
    "..k....k..",
    ".k......k.",
    ".k......k.",
    "kkkkkkkkkk",
    "kooooooook",
    "kooookoook",
    "kooookoook",
    "kooooooook",
    "kkkkkkkkkk",
]
LOCK_PAL = {"k": "#38383e", "o": ACCENT}

TERMINAL = [
    "kkkkkkkkkkkkkk",
    "kRkYkGkkkkkkkk",
    "kddddddddddddk",
    "kdoddddddddddk",
    "kddodddddddddk",
    "kdoddwwwwddddk",
    "kddddddddddddk",
    "kddddddddddddk",
    "kkkkkkkkkkkkkk",
]
TERMINAL_PAL = {"k": "#38383e", "d": "#121214", "o": ACCENT, "w": TEXT,
                "R": ALERT, "Y": "#ffb627", "G": OK}

ARROW = ["k...", "kk..", "kkk.", "kkkk", "kkk.", "kk..", "k..."]
ARROW_DOWN = ["kkkkkkk", ".kkkkk.", "..kkk..", "...k..."]

# --- Scut, the Scutul Digital shield mascot: 15 x 17 ----------------------
SCUT_MOODS = {
    # mood: (shield colour, label)
    "neutru": ("#5B8A9A", "NEUTRAL"),
    "atent": ("#C4A35A", "WATCHING"),
    "suspicios": ("#C45C4A", "SUSPICIOUS"),
    "bucuros": ("#3D9B7A", "HAPPY"),
    "ingrijorat": ("#8A6B9A", "WORRIED"),
}

_SCUT_TOP = [
    "......kkk......",
    "....kkmmmkk....",
    "..kkmmmmmmmkk..",
    ".kmmmmmmmmmmmk.",
    ".kmmmwwwwwmmmk.",
    ".kmmwwwwwwwmmk.",
    ".kmmwwwwwwwmmk.",
]
_SCUT_BOTTOM = [
    ".kmmwwwwwwwmmk.",
    "..kmmwwwwwmmk..",
    "...kmmwwwmmk...",
    "....kmmwmmk....",
    ".....kmmmk.....",
    "......kkk......",
]


def _face(eyes_a, eyes_b, mouth_a, mouth_b):
    return [f".kmm{eyes_a}mmk.", f".kmm{eyes_b}mmk.", ".kmmwwwwwwwmmk.",
            f".kmm{mouth_a}mmk.", f".kmm{mouth_b}mmk."]


_FACES = {
    "neutru": _face("weeweew", "weeweew", "wwMMMww", "wwwwwww"),
    "atent": _face("weeweew", "weeweew", "wwwMwww", "wwwwwww"),
    "suspicios": _face("wkkwkkw", "weeweew", "wwMMMww", "wwwwwww"),
    "bucuros": _face("weeweew", "weeweew", "wMwwwMw", "wwMMMww"),
    "ingrijorat": _face("weeweew", "weeweew", "wwMMMww", "wMwwwMw"),
}


def scut(mood="neutru"):
    return _SCUT_TOP + _FACES[mood] + _SCUT_BOTTOM


def scut_palette(mood="neutru"):
    return {"k": "#0d1218", "m": SCUT_MOODS[mood][0], "w": "#F4F1EA", "e": "#1A2330",
            "M": "#1A2330"}
