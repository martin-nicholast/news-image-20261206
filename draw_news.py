#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Drawn from scratch with Pillow: no photos, no network, no external assets.
Every headline was first reported on Sunday 6 December 2026 (see SOURCES
in the README). Run: python3 draw_news.py  -> writes assets/entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 38, 74)
NAVY_LIGHT = (36, 58, 102)
RED = (178, 34, 34)
ORANGE = (214, 96, 20)
GOLD = (232, 179, 60)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
TEAL = (14, 110, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 38)
F_KICK = font("DejaVuSans-Bold.ttf", 25)
F_HEAD = font("DejaVuSans-Bold.ttf", 46)
F_HEAD2 = font("DejaVuSans-Bold.ttf", 40)
F_HEAD3 = font("DejaVuSans-Bold.ttf", 26)
F_BODY = font("DejaVuSans.ttf", 29)
F_BODY2 = font("DejaVuSans.ttf", 26)
F_BODY3 = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 21)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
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


def para(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def card(draw, x0, y0, x1, y1, accent):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                           outline=(200, 192, 175), width=2)
    draw.rectangle([x0, y0 + 10, x0 + 8, y1 - 10], fill=accent)


def draw_tanker(draw, x0, y0, x1, y1):
    """Oil tanker on dark water with flames on its deck.

    Box is (x0, y0)-(x1, y1); sea occupies the bottom, flames stay
    inside the box, and no label is drawn over the hull.
    """
    sea_y = y1 - 70
    # flames on the deck: three triangles, tips inside the box
    for fx, fh, col in ((x0 + 90, 56, ORANGE), (x0 + 150, 78, RED),
                        (x0 + 215, 50, ORANGE)):
        draw.polygon([(fx, sea_y - 118), (fx + 24, sea_y - 118 - fh),
                      (fx + 48, sea_y - 118)], fill=col)
    # sea
    draw.rectangle([x0, sea_y, x1, y1], fill=(28, 68, 110))
    for wx in range(x0 + 12, x1 - 12, 54):
        draw.arc([wx, sea_y + 8, wx + 44, sea_y + 34], 180, 360,
                 fill=(150, 190, 220), width=3)
    # hull
    draw.polygon([(x0 + 10, sea_y), (x1 - 10, sea_y),
                  (x1 - 34, sea_y + 34), (x0 + 34, sea_y + 34)],
                 fill=(120, 30, 30))
    draw.rectangle([x0 + 10, sea_y - 34, x1 - 10, sea_y], fill=(178, 34, 34))
    # bridge and funnel on the deck
    draw.rectangle([x0 + 24, sea_y - 66, x0 + 130, sea_y - 34],
                   fill=(240, 240, 240))
    draw.rectangle([x0 + 34, sea_y - 58, x0 + 120, sea_y - 42],
                   fill=(20, 38, 74))
    draw.rectangle([x1 - 150, sea_y - 76, x1 - 110, sea_y - 34],
                   fill=(232, 179, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((40, 14), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((40, 82), "SUNDAY, 6 DECEMBER 2026", font=F_DATE, fill=GOLD)
    d.rectangle([0, 132, W, 138], fill=GOLD)

    # --- lead story: Hormuz ---
    card(d, 28, 156, 996, 470, RED)
    d.text((56, 176), "LEAD STORY  ·  GULF", font=F_KICK, fill=RED)
    y = para(d, 56, 212, "HORMUZ IN FLAMES", F_HEAD, 560, NAVY)
    para(d, 56, y + 14,
         "Five oil tankers catch fire in the Strait of Hormuz, "
         "Iran says. A US F-16 goes down nearby; its pilot is "
         "rescued. At the Doha Forum, the UN chief floats a deal.",
         F_BODY, 560, INK)
    draw_tanker(d, 648, 190, 968, 440)

    # --- middle row ---
    card(d, 28, 486, 502, 742, TEAL)
    d.text((56, 504), "DIPLOMACY  ·  DOHA", font=F_KICK, fill=TEAL)
    para(d, 56, 540, "DOHA FORUM OPENS", F_HEAD2, 420, NAVY)
    para(d, 56, 648, "World leaders gather in Qatar for the 24th Doha "
         "Forum.", F_BODY2, 420, INK)

    card(d, 522, 486, 996, 742, NAVY)
    d.text((550, 504), "WAR  ·  UKRAINE", font=F_KICK, fill=NAVY_LIGHT)
    para(d, 550, 540, "KYIV UNDER FIRE", F_HEAD2, 420, NAVY)
    para(d, 550, 648, "Russian strikes hit Kyiv; at least 15 killed in "
         "two days.", F_BODY2, 420, INK)

    # --- bottom row: three stories ---
    cols = [
        (28, 268, RED, "USA",
         "FORT HOOD",
         "First US military execution in 65 years."),
        (362, 602, TEAL, "PAKISTAN",
         "REKO DIQ",
         "Militants storm a mine camp; eight killed."),
        (646, 996, NAVY, "AFRICA",
         "GAMBIA",
         "Barrow seeks a third term as Gambians vote."),
    ]
    for x0, x1, accent, kick, head, body in cols:
        card(d, x0, 758, x1, 960, accent)
        d.text((x0 + 24, 774), kick, font=F_KICK, fill=accent)
        para(d, x0 + 24, 804, head, F_HEAD3, x1 - x0 - 48, NAVY)
        para(d, x0 + 24, 876, body, F_BODY3, x1 - x0 - 48, INK)

    # --- footer strip ---
    d.text((40, 980),
           "ALSO: China tunnel fire kills 26  ·  "
           "US jobs fall 6,000  ·  "
           "Houthis claim Red Sea port attack",
           font=F_FOOT, fill=GREY)

    os.makedirs("assets", exist_ok=True)
    img.save("assets/entry.png", optimize=True)
    print("wrote assets/entry.png",
          os.path.getsize("assets/entry.png"), "bytes")


if __name__ == "__main__":
    main()
