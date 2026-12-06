#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Sunday, 6 December 2026.

Rebuilds entry.png (1024x1024) from the verified headlines/summaries and
five real news photos in photos/. Run: python3 draw_page.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
BG = (248, 244, 236)
INK = (25, 25, 25)
RED = (158, 27, 27)
GREY = (90, 90, 90)
BORDER = (185, 178, 164)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def draw_at(d, x, y_top, text, fnt, fill):
    """Draw text so the ink bounding box top lands exactly at y_top."""
    bb = d.textbbox((0, 0), text, font=fnt)
    d.text((x - bb[0], y_top - bb[1]), text, font=fnt, fill=fill)


def draw_centered(d, cx, y_top, text, fnt, fill):
    bb = d.textbbox((0, 0), text, font=fnt)
    w = bb[2] - bb[0]
    d.text((cx - w / 2 - bb[0], y_top - bb[1]), text, font=fnt, fill=fill)


def place_photo(img, path, box, focus=(0.5, 0.5), trim_bottom=0):
    """Center-crop (with focus bias) a photo into box, then paste it."""
    ph = Image.open(path).convert("RGB")
    if trim_bottom:
        ph = ph.crop((0, 0, ph.size[0], ph.size[1] - trim_bottom))
    bw, bh = box[2] - box[0], box[3] - box[1]
    target = bw / bh
    w, h = ph.size
    if w / h > target:
        nw = int(h * target)
        x0 = int((w - nw) * focus[0])
        ph = ph.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / target)
        y0 = int((h - nh) * focus[1])
        ph = ph.crop((0, y0, w, y0 + nh))
    ph = ph.resize((bw, bh), Image.LANCZOS)
    img.paste(ph, (box[0], box[1]))


def rule(d, y0, y1, x0=28, x1=996):
    d.rectangle([x0, y0, x1, y1], fill=INK)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Masthead
    draw_centered(d, 512, 41, "THE WORLD TODAY",
                  font(SERIF_B, 74), INK)
    rule(d, 111, 113)
    rule(d, 118, 118)

    # Dateline
    dl = font(SANS_B, 21)
    draw_at(d, 28, 130, "SUNDAY, 6 DECEMBER 2026", dl, INK)
    bb = d.textbbox((0, 0), "WORLD NEWS • ONE PAGE, ONE DAY", font=dl)
    draw_at(d, 996 - (bb[2] - bb[0]), 130,
            "WORLD NEWS • ONE PAGE, ONE DAY", dl, INK)
    rule(d, 152, 152)

    # Lead story
    draw_at(d, 28, 160, "LEAD STORY — MIDDLE EAST",
            font(SANS_B, 19), RED)
    hl = font(SANS_B, 42)
    draw_at(d, 28, 195, "F-16 DOWN OVER HORMUZ; DRONE", hl, INK)
    draw_at(d, 28, 243, "BOAT RESCUES PILOT", hl, INK)
    body = font(SANS, 20)
    lead_lines = [
        "A US F-16 went down over the Strait of Hormuz; the pilot",
        "ejected and was picked up by an unmanned Saronic Corsair",
        "drone boat. US Central Command says he is in good",
        "condition; the cause is under investigation.",
    ]
    for i, line in enumerate(lead_lines):
        draw_at(d, 28, 296 + i * 27, line, body, INK)
    draw_at(d, 28, 406, "Source: AP / Wall Street Journal — 6 Dec 2026",
            font(SANS, 16), GREY)
    place_photo(img, os.path.join(HERE, "photos", "lead_corsair.jpg"),
                (660, 292, 996, 422), focus=(0.5, 0.25))
    rule(d, 430, 431)

    # Card frames
    d.rectangle([28, 444, 502, 984], outline=BORDER, width=1)
    d.rectangle([522, 444, 996, 984], outline=BORDER, width=1)
    d.line([(28, 720), (996, 720)], fill=BORDER, width=1)

    cards = [
        dict(x=44, kicker="SOUTH ASIA",
             head=["GUNMEN STORM PAKISTAN", "MINE; HOSTAGES SEIZED"],
             body=["Gunmen stormed Barrick's Reko",
                   "Diq mine in Balochistan, killing",
                   "several people and seizing",
                   "dozens of hostages, including",
                   "foreign workers. Forces secured",
                   "950+ people."],
             source="Source: CNN / Al Jazeera — 6 Dec 2026",
             photo="mine_rekodiq.png", box=(338, 550, 488, 680),
             focus=(0.5, 0.5), trim=58,
             yk=461, yh=488, yb=553, ys=682),
        dict(x=538, kicker="ASIA • DISASTER",
             head=["26 KILLED IN TUNNEL FIRE"],
             body=["A fire in a road tunnel in China",
                   "killed 26 people, the world's",
                   "deadliest tunnel blaze, after",
                   "a truck tyre caught fire",
                   "inside the tunnel."],
             source="Source: AFP — 6 Dec 2026",
             photo="tunnel_fire.jpg", box=(832, 519, 982, 649),
             focus=(0.55, 0.5), trim=0,
             yk=461, yh=488, yb=522, ys=684),
        dict(x=44, kicker="UNITED STATES",
             head=["TRUMP NAMES WALTZ PRESS", "SECRETARY"],
             body=["President Trump named UN",
                   "Ambassador Mike Waltz as",
                   "White House press secretary,",
                   "starting 1 January 2027."],
             source="Source: AP — 6 Dec 2026",
             photo="waltz.jpg", box=(338, 826, 488, 956),
             focus=(0.54, 0.5), trim=0,
             yk=737, yh=764, yb=829, ys=960),
        dict(x=538, kicker="MIDDLE EAST",
             head=["GAZA FLOODS RAISE HEALTH", "RISKS"],
             body=["Flooding in Gaza is raising",
                   "health risks for families",
                   "living in tents."],
             source="Source: AP — 6 Dec 2026",
             photo="gaza_floods.jpg", box=(832, 826, 982, 956),
             focus=(0.5, 0.5), trim=0,
             yk=737, yh=764, yb=829, ys=960),
    ]
    kf = font(SANS_B, 16)
    hf = font(SANS_B, 26)
    bf = font(SANS, 18)
    sf = font(SANS, 16)
    for c in cards:
        draw_at(d, c["x"], c["yk"], c["kicker"], kf, RED)
        for i, line in enumerate(c["head"]):
            draw_at(d, c["x"], c["yh"] + i * 31, line, hf, INK)
        for i, line in enumerate(c["body"]):
            draw_at(d, c["x"], c["yb"] + i * 21, line, bf, INK)
        draw_at(d, c["x"], c["ys"], c["source"], sf, GREY)
        place_photo(img, os.path.join(HERE, "photos", c["photo"]),
                    c["box"], focus=c["focus"], trim_bottom=c["trim"])

    # Footer
    draw_centered(d, 512, 996,
                  "Sources: AP, AFP, Reuters, CNN, Al Jazeera, "
                  "The Wall Street Journal — All stories reported "
                  "6 December 2026",
                  font(SANS, 16), GREY)

    img.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
