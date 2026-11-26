#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page.

Builds a 1024x1024 newsprint-style image: a navy masthead naming the day,
then six story cards in a two-by-three grid, each with a kicker, a headline,
a one-sentence summary and a small geometric pictogram. Deterministic: no
randomness, no clock, no network. Run it directly to write entry.png next
to this file.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
MARGIN = 28
INK = (26, 26, 26)
PAPER = (246, 241, 231)
CARD = (255, 253, 248)
CARD_EDGE = (216, 210, 196)
MASTHEAD = (20, 33, 61)
GOLD = (232, 180, 74)
MUTED = (90, 86, 76)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


TITLE_FONT = lambda s: _font("DejaVuSerif-Bold.ttf", s)
BOLD = lambda s: _font("DejaVuSans-Bold.ttf", s)
PLAIN = lambda s: _font("DejaVuSans.ttf", s)

STORIES = [
    {
        "kicker": "TRADE · WASHINGTON",
        "headline": "US proposes tariffs on 14 partners",
        "summary": "Washington unveils country-specific tariffs on 14 economies "
                   "— China, the EU, Japan and India among them.",
        "colour": (29, 78, 137),
        "glyph": "bars",
        "source": "Reuters",
    },
    {
        "kicker": "DISASTER · CAIRO",
        "headline": "Tanker fire kills at least 31 in Cairo",
        "summary": "A fuel tanker overturned and burst into flames on Cairo's "
                   "ring road; 31 dead and 21 hurt, Egypt says.",
        "colour": (193, 68, 14),
        "glyph": "flame",
        "source": "Reuters",
    },
    {
        "kicker": "CONFLICT · SAUDI ARABIA",
        "headline": "Houthis strike Saudi oil refinery",
        "summary": "Yemen's Houthis claim attacks on Saudi ports and the Ras "
                   "Tanura refinery; oil prices jump.",
        "colour": (139, 30, 30),
        "glyph": "works",
        "source": "Reuters",
    },
    {
        "kicker": "WAR · UKRAINE",
        "headline": "Ukraine damages five jets at Russian airbase",
        "summary": "Kyiv says five jets were damaged at Savasleyka; Russia "
                   "answers with ballistic missiles on Kyiv.",
        "colour": (15, 118, 110),
        "glyph": "jet",
        "source": "Al Jazeera",
    },
    {
        "kicker": "SPACE · ORBIT",
        "headline": "SpaceX cleared for a million satellites",
        "summary": "The US regulator approves up to one million SpaceX "
                   "satellites to run data centres in orbit.",
        "colour": (76, 53, 140),
        "glyph": "orbit",
        "source": "FCC · Times of India",
    },
    {
        "kicker": "ASIA · PYONGYANG",
        "headline": "Kim orders wider nuclear deployment",
        "summary": "North Korea's leader calls for tactical nuclear weapons "
                   "to be deployed across more domains.",
        "colour": (46, 110, 58),
        "glyph": "atom",
        "source": "NDTV",
    },
]


def wrap(draw, text, font, width):
    """Greedy word wrap measured with the real font, capped at the width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_glyph(draw, kind, box, colour):
    """Small geometric pictogram inside box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "bars":
        base = y1 - 8
        widths = [10, 10, 10]
        tops = [cy - 6, cy - 18, cy - 30]
        for i, top in enumerate(tops):
            bx = x0 + 8 + i * 18
            draw.rectangle([bx, top, bx + widths[i], base], fill=colour)
        draw.line([x0 + 4, base + 2, x1 - 4, base + 2], fill=colour, width=3)
    elif kind == "flame":
        draw.polygon(
            [(cx, y0 + 4), (cx + 20, cy + 2), (cx + 14, cy + 16),
             (cx + 24, y1 - 8), (cx, y1 - 4), (cx - 24, y1 - 8),
             (cx - 14, cy + 16), (cx - 20, cy + 2)],
            fill=colour,
        )
        draw.polygon(
            [(cx, cy + 2), (cx + 8, cy + 14), (cx, y1 - 10),
             (cx - 8, cy + 14)],
            fill=(255, 214, 120),
        )
    elif kind == "works":
        draw.rectangle([x0 + 6, cy - 2, x1 - 4, y1 - 8], fill=colour)
        draw.rectangle([x0 + 10, y0 + 6, x0 + 19, cy], fill=colour)
        draw.rectangle([x0 + 24, y0 + 14, x0 + 33, cy], fill=colour)
        draw.rectangle([x0 + 12, y0 + 2, x0 + 17, y0 + 6], fill=colour)
        draw.rectangle([x0 + 26, y0 + 10, x0 + 31, y0 + 14], fill=colour)
        for wx in (x0 + 40, x0 + 50):
            draw.rectangle([wx, cy + 8, wx + 6, cy + 16], fill=PAPER)
    elif kind == "jet":
        draw.polygon(
            [(x0 + 4, cy + 2), (cx + 10, cy - 16), (x1 - 4, cy - 2),
             (cx - 2, cy + 2), (cx - 12, cy + 16), (cx - 2, cy + 8)],
            fill=colour,
        )
        draw.polygon(
            [(cx - 6, cy - 2), (cx + 6, cy - 12), (cx + 2, cy + 4)],
            fill=PAPER,
        )
    elif kind == "orbit":
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=colour)
        draw.ellipse([x0 + 2, y0 + 12, x1 - 2, y1 - 12], outline=colour, width=3)
        draw.rectangle([x1 - 12, y0 + 8, x1 - 2, y0 + 18], fill=colour)
        draw.rectangle([x0 + 2, y1 - 18, x0 + 12, y1 - 8], fill=colour)
    elif kind == "atom":
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=colour)
        draw.ellipse([x0 + 4, cy - 12, x1 - 4, cy + 12], outline=colour, width=3)
        draw.ellipse([cx - 24, y0 + 8, cx + 24, y1 - 8], outline=colour, width=3)
        draw.ellipse([x1 - 10, cy - 12, x1 - 2, cy - 4], fill=colour)
        draw.ellipse([x0 + 2, cy + 4, x0 + 10, cy + 12], fill=colour)


def draw_masthead(draw):
    draw.rectangle([0, 0, CANVAS, 168], fill=MASTHEAD)
    title = "THE WORLD IN ONE IMAGE"
    font = TITLE_FONT(56)
    tw = draw.textlength(title, font=font)
    draw.text(((CANVAS - tw) / 2, 22), title, font=font, fill=(255, 255, 255))
    date = "THURSDAY, 26 NOVEMBER 2026"
    dfont = BOLD(30)
    dw = draw.textlength(date, font=dfont)
    draw.text(((CANVAS - dw) / 2, 92), date, font=dfont, fill=GOLD)
    sub = "Six stories from around the globe — the day's world news"
    sfont = PLAIN(20)
    sw = draw.textlength(sub, font=sfont)
    draw.text(((CANVAS - sw) / 2, 132), sub, font=sfont, fill=(205, 210, 220))
    draw.rectangle([0, 168, CANVAS, 174], fill=GOLD)


def draw_card(draw, story, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_EDGE, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + 12], fill=story["colour"])
    pad = 18
    tx = x + pad
    ty = y + 26
    text_w = w - pad * 2 - 78
    kicker_font = BOLD(16)
    draw.text((tx, ty), story["kicker"], font=kicker_font, fill=story["colour"])
    draw_glyph(draw, story["glyph"],
               (x + w - pad - 62, ty - 4, x + w - pad, ty + 58),
               story["colour"])
    head_font = BOLD(28)
    lines = wrap(draw, story["headline"], head_font, text_w)[:2]
    hy = ty + 28
    for line in lines:
        draw.text((tx, hy), line, font=head_font, fill=INK)
        hy += 35
    body_font = PLAIN(19)
    blines = wrap(draw, story["summary"], body_font, w - pad * 2)[:3]
    by = hy + 10
    for line in blines:
        draw.text((tx, by), line, font=body_font, fill=(51, 51, 51))
        by += 24
    src_font = BOLD(15)
    sy = y + h - 32
    draw.line([tx, sy - 8, x + w - pad, sy - 8], fill=CARD_EDGE, width=1)
    draw.text((tx, sy), "SOURCE: " + story["source"], font=src_font,
              fill=MUTED)


def draw_footer(draw):
    note = ("Reported on 26 November 2026  ·  Sources: Reuters · Al Jazeera · "
            "Associated Press · Dawn")
    font = PLAIN(16)
    tw = draw.textlength(note, font=font)
    draw.text(((CANVAS - tw) / 2, 986), note, font=font, fill=MUTED)


def build_image():
    img = Image.new("RGB", (CANVAS, CANVAS), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    grid_top, grid_bottom = 196, 972
    gap = 18
    col_w = (CANVAS - MARGIN * 2 - gap) // 2
    row_h = (grid_bottom - grid_top - gap * 2) // 3
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 2)
        x = MARGIN + col * (col_w + gap)
        y = grid_top + row * (row_h + gap)
        draw_card(draw, story, x, y, col_w, row_h)
    draw_footer(draw)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    build_image().save(out, format="PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out} ({size} bytes)")
    assert size <= 1048576, "entry.png exceeds 1 MiB"


if __name__ == "__main__":
    main()
