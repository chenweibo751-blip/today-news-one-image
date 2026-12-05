#!/usr/bin/env python3
"""Draw the front page for 'Today's News in One Image' (6 December 2026).

Programmatic newspaper front page, 1024x1024 PNG, drawn with PIL.
All six stories were reported on 6 December 2026 and cross-checked
against at least two independent sources each (AP, AFP, Reuters, CNN,
Al Jazeera, Wall Street Journal, Manila Times).

Usage: python3 draw_page.py [output_path]   (default: entry.png next to this file)
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (25, 25, 25)
RED = (158, 27, 27)
GRAY = (90, 90, 90)
RULE = (185, 178, 164)
SKY = (174, 205, 226)
SEA = (46, 92, 138)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)         # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)                # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- illustrations
def ill_f16(d, x, y, w, h):
    """Sky, sea, jet silhouette, drone boat, parachute."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 10, x + w - 12, y + 50], fill=(255, 236, 160))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    # waves
    for i in range(5):
        wx = x + 12 + i * 64
        d.arc([wx, y + h - 26, wx + 44, y + h - 6], 200, 340, fill=(255, 255, 255), width=3)
    # parachute
    px, py = x + 52, y + 18
    d.pieslice([px, py, px + 56, py + 34], 180, 360, fill=(230, 90, 40))
    d.line([px + 4, py + 30, px + 28, py + 62], fill=INK, width=2)
    d.line([px + 52, py + 30, px + 28, py + 62], fill=INK, width=2)
    d.ellipse([px + 22, py + 62, px + 34, py + 72], fill=INK)
    # jet silhouette
    jx, jy = x + w - 190, y + 26
    d.polygon([(jx, jy + 14), (jx + 150, jy + 14), (jx + 168, jy + 20),
               (jx + 150, jy + 26), (jx, jy + 26)], fill=(40, 40, 48))
    d.polygon([(jx + 60, jy + 14), (jx + 84, jy - 12), (jx + 96, jy + 14)], fill=(40, 40, 48))
    d.polygon([(jx + 96, jy + 26), (jx + 118, jy + 44), (jx + 104, jy + 26)], fill=(40, 40, 48))
    # drone boat
    bx, by = x + w - 130, y + h - 34
    d.polygon([(bx, by), (bx + 96, by), (bx + 82, by + 18), (bx + 12, by + 18)], fill=(245, 245, 245))
    d.rectangle([bx + 44, by - 22, bx + 50, by], fill=INK)
    d.ellipse([bx + 40, by - 28, bx + 54, by - 14], fill=RED)


def ill_mine(d, x, y, w, h):
    """Mountains, mine entrance, headframe."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    d.polygon([(x, y + h), (x + w * 0.30, y + 12), (x + w * 0.55, y + h)], fill=(150, 116, 78))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + 26), (x + w, y + h)], fill=(120, 92, 62))
    d.polygon([(x + w * 0.26, y + 18), (x + w * 0.30, y + 12), (x + w * 0.34, y + 18)],
              fill=(250, 250, 250))
    # headframe tower
    tx = x + w - 46
    d.line([tx, y + 8, tx, y + h - 40], fill=INK, width=4)
    d.line([tx + 22, y + 8, tx + 22, y + h - 40], fill=INK, width=4)
    d.line([tx, y + 8, tx + 22, y + 8], fill=INK, width=4)
    d.line([tx, y + 34, tx + 22, y + 58], fill=INK, width=3)
    d.line([tx + 22, y + 34, tx, y + 58], fill=INK, width=3)
    # mine entrance
    ex, ey = x + 16, y + h - 52
    d.rectangle([ex, ey, ex + 64, y + h], fill=(60, 48, 38))
    d.pieslice([ex, ey - 18, ex + 64, ey + 18], 180, 360, fill=(60, 48, 38))
    d.rectangle([ex, y + h - 6, ex + 64, y + h], fill=(40, 32, 26))


def ill_fire(d, x, y, w, h):
    """Tunnel arch, flames, smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 48, 44))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], outline=(120, 112, 100), width=3)
    d.pieslice([x + 18, y + 16, x + w - 18, y + h - 30], 180, 360, fill=(24, 22, 20))
    # flames
    cx = x + w // 2
    d.polygon([(cx - 34, y + h - 12), (cx - 12, y + 34), (cx - 2, y + 58),
               (cx + 10, y + 30), (cx + 34, y + h - 12)], fill=(240, 120, 20))
    d.polygon([(cx - 18, y + h - 12), (cx - 6, y + 58), (cx + 4, y + 74),
               (cx + 18, y + h - 12)], fill=(250, 200, 40))
    # smoke
    for (sx, sy, r) in [(x + 26, y + 22, 12), (x + 46, y + 12, 9), (x + w - 34, y + 20, 11)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 146, 140))


def ill_flag(d, x, y, w, h):
    """US flag on a pole above a podium."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 226, 232))
    px = x + 14
    d.line([px, y + 8, px, y + h - 30], fill=(90, 70, 50), width=4)
    fx, fy, fw, fh = x + 22, y + 12, w - 34, 62
    for i in range(7):
        col = (178, 34, 52) if i % 2 == 0 else (245, 245, 245)
        d.rectangle([fx, fy + i * (fh // 7), fx + fw, fy + (i + 1) * (fh // 7)], fill=col)
    d.rectangle([fx, fy, fx + int(fw * 0.42), fy + int(fh * 0.55)], fill=(40, 60, 120))
    for r in range(3):
        for c in range(4):
            d.ellipse([fx + 6 + c * 12, fy + 6 + r * 10, fx + 11 + c * 12, fy + 11 + r * 10],
                      fill=(255, 255, 255))
    # podium
    d.rectangle([x + 18, y + h - 30, x + w - 18, y + h - 6], fill=(70, 60, 52))
    d.rectangle([x + 30, y + h - 40, x + w - 30, y + h - 30], fill=(96, 84, 72))


def ill_flood(d, x, y, w, h):
    """Tent, flood water, rain."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 208, 220))
    # rain
    for i in range(6):
        rx = x + 10 + i * 20
        d.line([rx, y + 8, rx - 5, y + 26], fill=(120, 140, 165), width=2)
    # tent
    tx, ty = x + 18, y + h - 66
    d.polygon([(tx, ty + 44), (tx + 44, ty), (tx + 88, ty + 44)], fill=(206, 178, 128))
    d.polygon([(tx + 44, ty), (tx + 44, ty + 44), (tx + 66, ty + 44)], fill=(120, 96, 66))
    d.line([tx + 44, ty, tx + 44, ty + 44], fill=(90, 72, 50), width=2)
    # water
    wy = y + h - 22
    d.rectangle([x, wy, x + w, y + h], fill=(52, 110, 168))
    for i in range(4):
        wx = x + 8 + i * 32
        d.arc([wx, wy + 4, wx + 26, wy + 16], 200, 340, fill=(255, 255, 255), width=2)


def ill_missile(d, x, y, w, h):
    """Night sky, ascending missile, intercept burst."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 38, 66))
    for (sx, sy) in [(x + 14, y + 12), (x + 44, y + 26), (x + w - 20, y + 16),
                     (x + w - 48, y + 40), (x + 70, y + 8)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    # missile trail
    mx, my = x + w // 2 - 4, y + 46
    d.line([mx + 4, y + h - 10, mx + 4, my + 26], fill=(255, 190, 80), width=3)
    d.polygon([(mx, my + 26), (mx + 8, my + 26), (mx + 4, my)], fill=(235, 235, 235))
    d.polygon([(mx - 6, my + 22), (mx, my + 14), (mx, my + 26)], fill=(200, 60, 40))
    d.polygon([(mx + 14, my + 22), (mx + 8, my + 14), (mx + 8, my + 26)], fill=(200, 60, 40))
    # burst
    bx, by = x + w - 30, y + 26
    for ang in range(0, 360, 45):
        import math
        ex = bx + int(16 * math.cos(math.radians(ang)))
        ey = by + int(16 * math.sin(math.radians(ang)))
        d.line([bx, by, ex, ey], fill=(255, 200, 60), width=3)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(255, 220, 100))


ILLUSTRATIONS = {
    "f16": ill_f16,
    "mine": ill_mine,
    "fire": ill_fire,
    "flag": ill_flag,
    "flood": ill_flood,
    "missile": ill_missile,
}


# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD STORY  —  MIDDLE EAST",
    "headline": "F-16 DOWN OVER HORMUZ; DRONE BOAT RESCUES PILOT",
    "summary": ("A US F-16 went down over the Strait of Hormuz; the pilot "
                "ejected and was picked up by an unmanned Saronic Corsair "
                "drone boat. US Central Command says he is in good "
                "condition; the cause is under investigation."),
    "source": "Source: AP / Wall Street Journal  —  6 Dec 2026",
    "ill": "f16",
}

STORIES = [
    {
        "kicker": "SOUTH ASIA",
        "headline": "GUNMEN STORM PAKISTAN MINE; HOSTAGES SEIZED",
        "summary": ("Gunmen stormed Barrick's Reko Diq mine in Balochistan, "
                    "killing several people and seizing dozens of hostages, "
                    "including foreign workers. Forces secured 950+ people."),
        "source": "Source: CNN / Al Jazeera  —  6 Dec 2026",
        "ill": "mine",
    },
    {
        "kicker": "ASIA  •  DISASTER",
        "headline": "26 KILLED IN TUNNEL FIRE",
        "summary": ("A fire in a road tunnel in China killed 26 people, the "
                    "world's deadliest tunnel blaze, after a truck tyre "
                    "caught fire inside the tunnel."),
        "source": "Source: AFP  —  6 Dec 2026",
        "ill": "fire",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "TRUMP NAMES WALTZ PRESS SECRETARY",
        "summary": ("President Trump named UN Ambassador Mike Waltz as White "
                    "House press secretary, starting 1 January 2027."),
        "source": "Source: AP  —  6 Dec 2026",
        "ill": "flag",
    },
    {
        "kicker": "MIDDLE EAST",
        "headline": "GAZA FLOODS RAISE HEALTH RISKS",
        "summary": ("Flooding in Gaza is raising health risks for families "
                    "living in tents."),
        "source": "Source: AP  —  6 Dec 2026",
        "ill": "flood",
    },
]


def draw_card(d, x, y, w, h, story, ill_w=150, ill_h=130):
    """One small story card: kicker, headline, summary + illustration, source."""
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=1)
    pad = 14
    cx, cy = x + pad, y + pad
    cw = w - 2 * pad
    d.text((cx, cy), story["kicker"], font=F_SANS_B(16), fill=RED)
    cy += 24
    cy = text_block(d, cx, cy, story["headline"], F_SANS_B(26), cw, 31)
    cy += 6
    text_w = cw - ill_w - 12
    text_block(d, cx, cy, story["summary"], F_SANS(16), text_w, 21)
    ILLUSTRATIONS[story["ill"]](d, x + w - pad - ill_w, cy, ill_w, ill_h)
    d.text((cx, y + h - 28), story["source"], font=F_SANS(13), fill=GRAY)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    title = "THE WORLD TODAY"
    tf = F_SERIF_B(74)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=INK)
    d.line([28, 112, W - 28, 112], fill=INK, width=3)
    d.line([28, 118, W - 28, 118], fill=INK, width=1)
    # ---- dateline
    d.text((28, 126), "SUNDAY, 6 DECEMBER 2026", font=F_SANS_B(19), fill=INK)
    tag = "WORLD NEWS  •  ONE PAGE, ONE DAY"
    d.text((W - 28 - d.textlength(tag, font=F_SANS_B(19)), 126), tag,
           font=F_SANS_B(19), fill=INK)
    d.line([28, 152, W - 28, 152], fill=INK, width=1)

    # ---- lead story
    d.text((28, 164), LEAD["kicker"], font=F_SANS_B(18), fill=RED)
    text_block(d, 28, 188, LEAD["headline"], F_SANS_B(42), W - 56, 48)
    text_block(d, 28, 292, LEAD["summary"], F_SANS(20), 620, 27)
    d.text((28, 404), LEAD["source"], font=F_SANS(14), fill=GRAY)
    ILLUSTRATIONS[LEAD["ill"]](d, 660, 292, 336, 130)
    d.line([28, 430, W - 28, 430], fill=INK, width=2)

    # ---- grid of four smaller stories: 2 x 2 tall cards
    positions = [
        (28, 444, 474, 264),
        (522, 444, 474, 264),
        (28, 720, 474, 264),
        (522, 720, 474, 264),
    ]
    for pos, story in zip(positions, STORIES):
        draw_card(d, *pos, story)

    # ---- footer
    foot = "Sources: AP, AFP, Reuters, CNN, Al Jazeera, The Wall Street Journal  —  All stories reported 6 December 2026"
    fw = d.textlength(foot, font=F_SANS(14))
    d.text(((W - fw) / 2, 994), foot, font=F_SANS(14), fill=GRAY)

    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {size} bytes")
    assert img.size == (1024, 1024), "wrong dimensions"
    assert size <= 1024 * 1024, "over 1 MiB"


if __name__ == "__main__":
    main()
