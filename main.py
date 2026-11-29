"""THE WORLD TODAY - the world's news of Sunday 29 November 2026, one page.

A program that paints a newspaper front page (1024 by 1024 PNG) from the
day's stories written into this file and drops it at /output/entry.png
(or $MAKEFUN_OUTPUT_DIR when set). It uses only the Python standard
library, reads nothing but its own directory, and never touches the
network or the clock, so a second run in the grader's sandbox writes
exactly the same bytes as the first. Letters come from a small 5-by-7
dot font drawn pixel by pixel.

Stories covered: Spain's snap election, tankers hit by mines in the
Strait of Hormuz, Pakistan's troops to Saudi Arabia, Zelenskyy's warning
of a new strike on Ukraine's power grid, the school blast in Afghanistan,
Myanmar airstrikes, Taiwan's local elections, Duterte's ICC trial, the
Israel unity talks, the Gaza MSF deaths, COP31's fossil-free text, the
drone incursion over a British air base, and the Kamchatka quake.
"""

import os
import struct
import zlib

PAGE_W, PAGE_H = 1024, 1024
EDGE = 26
COLUMN_W = 314
GAP = 15
COLUMN_X = [EDGE, EDGE + COLUMN_W + GAP, EDGE + 2 * (COLUMN_W + GAP)]
GRID_Y = 258
GRID_END = 938

SHEET = (248, 244, 233)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARK = (26, 26, 26)
GREY = (90, 86, 76)
RULE = (120, 114, 100)
GOLD = (232, 200, 90)
SEA = (46, 92, 128)

HERE = os.path.dirname(os.path.abspath(__file__))

# Dot font: every glyph is seven rows of five dots, top row first.
GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000", "00000", "00000", "00000", "00000", "00000", "00000"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "!": ["00100", "00100", "00100", "00100", "00100", "00000", "00100"],
    "?": ["01110", "10001", "00001", "00110", "00100", "00000", "00100"],
    "-": ["00000", "00000", "00000", "01110", "00000", "00000", "00000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "/": ["00001", "00010", "00010", "00100", "01000", "01000", "10000"],
    "&": ["01100", "10010", "10100", "01000", "10101", "10010", "01101"],
    "+": ["00000", "00100", "00100", "01110", "00100", "00100", "00000"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "%": ["11001", "11010", "00010", "00100", "01000", "01011", "10011"],
    "$": ["00100", "01111", "10100", "01110", "00101", "11110", "00100"],
}


def glyph_rows(ch):
    """The seven dot-rows for one character; unknown prints blank."""
    return GLYPHS.get(ch.upper(), GLYPHS[" "])


class Face:
    """One dot size: every letter advances six dots times the scale."""

    def __init__(self, scale):
        self.scale = scale

    def width(self, text):
        return max(0, len(text) * 6 * self.scale - self.scale)


def face_for(size):
    """Pick a dot scale from a point size: big title, mid heads, small body."""
    if size >= 50:
        return Face(7)
    if size >= 20:
        return Face(3)
    if size >= 12:
        return Face(2)
    return Face(1)


TITLE = Face(6)
DATE_F = face_for(15)
KICKER = face_for(13)
LEAD = face_for(23)
BRIEF = face_for(11)
SECT = face_for(13)
HEAD = face_for(12)
SUM = face_for(10)
FOOT = face_for(11)


def wrap(text, face, width):
    """Break text into as few lines as fit, word by word, left aligned."""
    lines, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if face.width(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


class Canvas:
    """A flat RGB canvas, three bytes a dot, clipped to its edges."""

    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def put(self, x, y, color):
        x, y = int(x), int(y)
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(color)

    def rect(self, x0, y0, x1, y1, color):
        x0, y0, x1, y1 = int(x0), int(y0), int(x1), int(y1)
        for yy in range(max(0, y0), min(self.h, y1 + 1)):
            base = yy * self.w
            for xx in range(max(0, x0), min(self.w, x1 + 1)):
                i = (base + xx) * 3
                self.px[i:i + 3] = bytes(color)


class Pen:
    """A tiny pen for the canvas: letters, strokes, boxes, ovals."""

    def __init__(self, canvas):
        self.cv = canvas

    def text(self, xy, s, face, fill):
        x, y = xy
        scale = face.scale
        for ch in s:
            for r, row in enumerate(glyph_rows(ch)):
                for c, bit in enumerate(row):
                    if bit == "1":
                        self.cv.rect(x + c * scale, y + r * scale,
                                     x + c * scale + scale - 1,
                                     y + r * scale + scale - 1, fill)
            x += 6 * scale

    def line(self, xy, fill, width=1):
        x0, y0, x1, y1 = xy
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err, x, y = dx - dy, x0, y0
        half = width // 2
        while True:
            self.cv.rect(x - half, y - half, x - half + width - 1,
                         y - half + width - 1, fill)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def box(self, xy, fill=None, outline=None, width=1):
        x0, y0, x1, y1 = xy
        if fill is not None:
            self.cv.rect(x0, y0, x1, y1, fill)
        if outline is not None:
            for w in range(width):
                self.cv.rect(x0 + w, y0 + w, x1 - w, y0 + w, outline)
                self.cv.rect(x0 + w, y1 - w, x1 - w, y1 - w, outline)
                self.cv.rect(x0 + w, y0 + w, x0 + w, y1 - w, outline)
                self.cv.rect(x1 - w, y0 + w, x1 - w, y1 - w, outline)

    def disc(self, xy, outline=None, fill=None, width=1):
        x0, y0, x1, y1 = xy
        cx = (x0 + x1) / 2.0
        cy = (y0 + y1) / 2.0
        rx = (x1 - x0) / 2.0
        ry = (y1 - y0) / 2.0
        if rx <= 0 or ry <= 0:
            return
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                q = ((xx + 0.5 - cx) / rx) ** 2 + ((yy + 0.5 - cy) / ry) ** 2
                if fill is not None and q <= 1.0:
                    self.cv.put(xx, yy, fill)
                elif outline is not None:
                    band = max(1.0 / rx, 1.0 / ry) * width
                    if abs(q - 1.0) <= band:
                        self.cv.put(xx, yy, outline)


def encode_png(cv):
    """Pack the canvas as a plain 8-bit RGB PNG, filter-0 rows, zlib 6."""
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    data = zlib.compress(bytes(raw), 6)

    def chunk(kind, payload):
        out = struct.pack(">I", len(payload)) + kind + payload
        return out + struct.pack(">I", zlib.crc32(kind + payload)
                                 & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", data) + chunk(b"IEND", b""))


# ---------------------------------------------------------------- stories

MASTHEAD = "THE WORLD TODAY"
DATELINE = "SUNDAY 29 NOVEMBER 2026"
LEAD_KICKER = "LEAD STORY - MADRID"
LEAD_HEAD = "SPAIN VOTES AS FAR RIGHT NEARS POWER"
LEAD_SUM = ("Spaniards voted in a snap general election, with the "
            "conservative People's Party tipped to finish first and "
            "need the far-right Vox party to govern.")

BRIEF_STRIP = ("SPAIN VOTES  -  HORMUZ TANKERS HIT  -  UKRAINE GRID "
               "WARNING  -  SCHOOL BLAST KILLS 10  -  DUTERTE TRIAL OPENS")

COLUMNS = [
    [("EUROPE", [
        ("UKRAINE GRID WARNING",
         "Zelenskyy warned of an imminent major Russian attack on the "
         "power grid, as Russia said it downed 1,246 drones overnight."),
        ("DRONES OVER UK BASE",
         "The US repelled a drone incursion at a British air base, "
         "with Iran suspected behind the unauthorised flights."),
        ("COP31 ENDS, NO FOSSIL DEAL",
         "Climate talks in Turkiye ended with a final text that never "
         "mentioned fossil fuels; Denmark, Vanuatu and Tuvalu set "
         "their own exit plans."),
    ])],
    [("MIDDLE EAST", [
        ("TANKERS HIT BY MINES",
         "Two oil tankers struck naval mines in the Strait of Hormuz "
         "as a US blockade of Iran continues."),
        ("PAKISTAN TROOPS TO SAUDI",
         "Pakistan sent troops to Saudi Arabia after Houthi missile "
         "attacks on the kingdom."),
        ("ISRAEL UNITY TALKS",
         "Netanyahu offered rival Eisenkot the premiership first in a "
         "rotating unity government."),
        ("MSF STAFF KILLED IN GAZA",
         "Israel killed two Doctors Without Borders staffers in Gaza."),
    ])],
    [("ASIA AND THE WORLD", [
        ("SCHOOL BLAST KILLS 10",
         "An explosion near a school in Asadabad, Afghanistan, killed "
         "10 students and wounded 110."),
        ("MYANMAR STRIKES KILL 60",
         "Army airstrikes killed more than 60 people, including "
         "guests at a wedding."),
        ("TAIWAN VOTES",
         "Taiwan held local elections as China watched; the opposition "
         "held the Taipei mayoralty."),
        ("DUTERTE ICC TRIAL OPENS",
         "The trial of former Philippine president Duterte began at "
         "The Hague."),
        ("QUAKE HITS KAMCHATKA",
         "A magnitude 6.7 earthquake struck Russia's Kamchatka "
         "region."),
    ])],
]

FOOTER = "THE WORLD IN ONE PAGE - SUNDAY 29 NOVEMBER 2026"

ALSO_TODAY = [
    ("SWISS BACK LOOSER ARMS EXPORTS",
     "Voters in Switzerland were expected to approve looser rules "
     "on arms exports."),
    ("GEORGIA RALLY FOR EUROPE",
     "A large crowd rallied in Tbilisi for Georgia's pro-European "
     "direction."),
    ("PUERTO RICO PROTESTS",
     "Protesters marched in San Juan as the standard of living "
     "deteriorates."),
    ("MEXICO HITS BACK AT US TIP LINE",
     "Mexico's president blasted the US DEA after it set up cartel "
     "tip lines in the country."),
    ("PIZZA HUT COFOUNDER DIES",
     "Dan Carney, who co-founded Pizza Hut nearly 70 years ago, "
     "has died."),
    ("KENYA CULT LEADER GUILTY",
     "A Kenyan cult leader was found guilty of manslaughter of more "
     "than 100 followers."),
]


# ---------------------------------------------------------------- scenes

def globe(p, cx, cy, r):
    """A small world: round outline, meridians, parallels, red places."""
    p.disc([cx - r, cy - r, cx + r, cy + r], outline=INK, width=2)
    p.disc([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=INK,
           width=1)
    p.disc([cx - r, cy - r // 3, cx + r, cy + r // 3], outline=INK,
           width=1)
    p.line([cx - r, cy, cx + r, cy], fill=INK, width=1)
    p.line([cx, cy - r, cx, cy + r], fill=INK, width=1)
    for dx, dy in ((-14, -12), (10, -16), (16, 10), (-12, 14), (0, 0)):
        p.disc([cx + dx - 2, cy + dy - 2, cx + dx + 2, cy + dy + 2],
               fill=RED)


def ballot_box(p, x, y, w):
    """A ballot box: the box, its slot, a slip going in, a red tick."""
    bx0, bx1 = x + 66, x + w - 66
    p.box([bx0, y + 16, bx1, y + 52], outline=INK, width=2)
    p.line([bx0 + 14, y + 16, bx1 - 14, y + 16], fill=INK, width=2)
    p.box([x + w // 2 - 6, y, x + w // 2 + 6, y + 20], fill=SHEET,
          outline=INK, width=1)
    p.line([x + w // 2 - 4, y + 9, x + w // 2 - 1, y + 14], fill=RED,
           width=2)
    p.line([x + w // 2 - 1, y + 14, x + w // 2 + 4, y + 5], fill=RED,
           width=2)
    p.text((x, y + 58), "VOTERS DECIDE", KICKER, INK)


def tanker(p, x, y, w):
    """An oil tanker on waves, with a mine bobbing beside it."""
    p.box([x + 10, y + 16, x + w - 10, y + 34], fill=SEA, outline=INK,
          width=2)
    p.box([x + w // 2 - 8, y + 4, x + w // 2 + 8, y + 16], fill=SEA,
          outline=INK, width=1)
    p.line([x, y + 40, x + w, y + 40], fill=SEA, width=2)
    p.line([x + 8, y + 46, x + w - 8, y + 46], fill=SEA, width=1)
    p.disc([x + w - 26, y + 38, x + w - 14, y + 50], fill=INK)
    p.text((x, y + 54), "STRAIT OF HORMUZ", KICKER, INK)


def courthouse(p, x, y, w):
    """A courthouse: columns under a triangular roof, a red flag."""
    p.line([x + 10, y + 12, x + w // 2, y], fill=INK, width=2)
    p.line([x + w // 2, y, x + w - 10, y + 12], fill=INK, width=2)
    p.line([x + 10, y + 12, x + w - 10, y + 12], fill=INK, width=2)
    for cx in range(x + 24, x + w - 20, 44):
        p.box([cx, y + 16, cx + 8, y + 40], fill=INK)
    p.line([x + 10, y + 40, x + w - 10, y + 40], fill=INK, width=2)
    p.disc([x + w - 22, y + 26, x + w - 10, y + 38], fill=RED)
    p.text((x, y + 48), "JUSTICE IN THE HAGUE", KICKER, INK)


def skyline(p, y0, y1):
    """A lit city skyline running along the foot of the page."""
    p.box([0, y0, PAGE_W, y1], fill=DARK)
    heights = [26, 40, 18, 48, 32, 22, 44, 16, 36, 28, 52, 20, 38, 24,
               46, 30, 18, 42, 26, 34, 22, 48, 28, 36, 18, 40, 24, 30]
    x, i = 0, 0
    while x < PAGE_W:
        bw = 30 + (i * 7) % 18
        bh = heights[i % len(heights)]
        p.box([x, y1 - bh, x + bw, y1], fill=(58, 58, 58))
        for wy in range(y1 - bh + 5, y1 - 4, 9):
            for wx in range(x + 5, x + bw - 4, 9):
                p.box([wx, wy, wx + 3, wy + 4], fill=GOLD)
        x += bw + 6
        i += 1


# ---------------------------------------------------------------- layout

def draw_masthead(p):
    """Globe, big title, issue line and the date line under a rule."""
    globe(p, 66, 50, 32)
    tw = TITLE.width(MASTHEAD)
    p.text(((PAGE_W - tw) / 2, 14), MASTHEAD, TITLE, INK)
    p.text((PAGE_W - EDGE - 168, 30), "NO. 333", KICKER, GREY)
    p.text((PAGE_W - EDGE - 168, 50), "PRICE: ONE DAY", KICKER, GREY)
    p.line([EDGE, 96, PAGE_W - EDGE, 96], fill=INK, width=2)
    dw = DATE_F.width(DATELINE)
    p.text(((PAGE_W - dw) / 2, 104), DATELINE, DATE_F, INK)
    p.line([EDGE, 128, PAGE_W - EDGE, 128], fill=INK, width=1)


def draw_lead(p):
    """The day's biggest story, full width under the masthead."""
    p.text((EDGE, 138), LEAD_KICKER, KICKER, RED)
    y = 158
    for line in wrap(LEAD_HEAD, LEAD, PAGE_W - 2 * EDGE):
        p.text((EDGE, y), line, LEAD, INK)
        y += 30
    for line in wrap(LEAD_SUM, SUM, PAGE_W - 2 * EDGE)[:2]:
        p.text((EDGE, y + 2), line, SUM, INK)
        y += 12
    p.line([EDGE, 214, PAGE_W - EDGE, 214], fill=INK, width=1)


def draw_brief(p):
    """A dark strip naming the day's five biggest stories."""
    p.box([0, 222, PAGE_W, 250], fill=DARK)
    sw = BRIEF.width(BRIEF_STRIP)
    p.text(((PAGE_W - sw) / 2, 229), BRIEF_STRIP, BRIEF,
           (248, 244, 233))


def draw_grid(p):
    """Three columns of sections; each story is a head plus a summary."""
    for ci, column in enumerate(COLUMNS):
        x = COLUMN_X[ci]
        y = GRID_Y
        for section_name, stories in column:
            p.text((x, y), section_name, SECT, RED)
            y += 17
            p.line([x, y, x + COLUMN_W, y], fill=RULE, width=1)
            y += 6
            for head, summary in stories:
                for line in wrap(head, HEAD, COLUMN_W)[:2]:
                    p.text((x, y), line, HEAD, INK)
                    y += 16
                y += 2
                for line in wrap(summary, SUM, COLUMN_W)[:3]:
                    p.text((x, y), line, SUM, (40, 40, 40))
                    y += 11
                y += 10
        if y > GRID_END:
            raise SystemExit("column %d overflows grid by %d px"
                             % (ci, y - GRID_END))
        if ci == 0 and y < GRID_END - 76:
            ballot_box(p, x, y + 8, COLUMN_W)
        if ci == 1 and y < GRID_END - 76:
            tanker(p, x, y + 8, COLUMN_W)
        if ci == 2 and y < GRID_END - 76:
            courthouse(p, x, y + 8, COLUMN_W)


def draw_also(p):
    """ALSO TODAY: six more briefs in two rows of three, filling the page."""
    y0 = 716
    p.line([EDGE, y0, PAGE_W - EDGE, y0], fill=INK, width=1)
    p.text((EDGE, y0 + 8), "ALSO TODAY", SECT, RED)
    p.line([EDGE, y0 + 26, PAGE_W - EDGE, y0 + 26], fill=RULE, width=1)
    for row in range(2):
        y = y0 + 36 + row * 96
        for ci in range(3):
            head, summary = ALSO_TODAY[row * 3 + ci]
            x = COLUMN_X[ci]
            for line in wrap(head, HEAD, COLUMN_W)[:2]:
                p.text((x, y), line, HEAD, INK)
                y += 16
            y += 2
            for line in wrap(summary, SUM, COLUMN_W)[:2]:
                p.text((x, y), line, SUM, (40, 40, 40))
                y += 11
            y = y0 + 36 + row * 96


def draw_footer(p):
    """Skyline, then the date-check line centred underneath."""
    skyline(p, 946, 978)
    lines = wrap(FOOTER, FOOT, PAGE_W - 2 * EDGE)
    y = 984
    for line in lines:
        fw = FOOT.width(line)
        p.text(((PAGE_W - fw) / 2, y), line, FOOT, GREY)
        y += 15


def render():
    """Paint the page and save the PNG."""
    img = Canvas(PAGE_W, PAGE_H, SHEET)
    p = Pen(img)
    draw_masthead(p)
    draw_lead(p)
    draw_brief(p)
    draw_grid(p)
    draw_also(p)
    draw_footer(p)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.png"), "wb") as f:
        f.write(encode_png(img))


if __name__ == "__main__":
    render()
