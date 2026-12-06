#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Written from scratch in this session. All facts were verified against at
least two sources each (Reuters, AP, NYT, WSJ, CNN, Xinhua, The Times).
Deterministic: fixed fonts, fixed geometry, no timestamps, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
RULE = (60, 60, 60)
MUTED = (90, 84, 72)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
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


def text_block(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


# ---------------------------------------------------------------- illustrations
def draw_gaza(d, x, y, w, h):
    """Night skyline over Gaza with a smoke plume and a red marker star."""
    d.rectangle([x, y, x + w, y + h], fill=(46, 64, 87))
    # stars
    for sx, sy in [(30, 24), (90, 50), (150, 18), (220, 42), (300, 26),
                   (360, 60), (60, 90), (260, 80), (390, 20), (180, 70)]:
        d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(240, 235, 210))
    # moon
    d.ellipse([x + w - 70, y + 22, x + w - 30, y + 62], fill=(245, 240, 214))
    # smoke plume (orange/red circles rising)
    for cx, cy, r, col in [(150, 210, 46, (214, 96, 44)), (185, 165, 38, (226, 122, 54)),
                           (215, 125, 30, (236, 150, 70)), (240, 92, 22, (240, 176, 96)),
                           (128, 245, 34, (198, 74, 32))]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=col)
    # building silhouettes
    d.rectangle([x, y + h - 120, x + 90, y + h], fill=(24, 36, 50))
    d.rectangle([x + 100, y + h - 165, x + 190, y + h], fill=(20, 30, 42))
    d.rectangle([x + 200, y + h - 105, x + 300, y + h], fill=(24, 36, 50))
    d.rectangle([x + 310, y + h - 150, x + w, y + h], fill=(20, 30, 42))
    # lit windows
    for wx, wy in [(20, 200), (55, 230), (120, 150), (150, 190), (230, 215),
                   (260, 240), (330, 170), (370, 210), (140, 240)]:
        d.rectangle([x + wx, y + wy, x + wx + 10, y + wy + 14], fill=(246, 205, 92))
    # minaret + dome
    d.rectangle([x + 322, y + h - 210, x + 334, y + h - 150], fill=(20, 30, 42))
    d.polygon([(x + 318, y + h - 210), (x + 338, y + h - 210), (x + 328, y + h - 232)],
              fill=(20, 30, 42))
    # red marker star top-right
    cx, cy = x + w - 52, y + 96
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=RED)
    d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], outline=(255, 255, 255), width=3)
    d.text((cx - 7, cy - 13), "!", font=font(SANS_B, 26), fill=(255, 255, 255))


def draw_mine(d, x, y, w, h):
    """Rocky mountains with a mine entrance and a flag."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    d.polygon([(x, y + h), (x + 55, y + 30), (x + 110, y + h)], fill=(150, 110, 66))
    d.polygon([(x + 70, y + h), (x + 140, y + 12), (x + w, y + h)], fill=(120, 86, 50))
    d.polygon([(x + 120, y + 55), (x + 140, y + 12), (x + 160, y + 55)], fill=(250, 246, 238))
    # mine entrance
    d.rectangle([x + 52, y + h - 52, x + 108, y + h], fill=(52, 40, 28))
    d.pieslice([x + 52, y + h - 80, x + 108, y + h - 24], 180, 360, fill=(52, 40, 28))
    d.rectangle([x + 60, y + h - 40, x + 100, y + h], fill=(24, 18, 12))
    # flag pole + flag
    d.rectangle([x + w - 34, y + 22, x + w - 30, y + 78], fill=(60, 50, 40))
    d.polygon([(x + w - 30, y + 22), (x + w - 4, y + 32), (x + w - 30, y + 44)],
              fill=(0, 102, 51))
    d.ellipse([x + w - 19, y + 29, x + w - 13, y + 35], fill=(255, 255, 255))
    # rocks
    for rx, ry, rr in [(12, 128, 7), (128, 132, 6), (30, 140, 5)]:
        d.ellipse([x + rx - rr, y + ry - rr, x + rx + rr, y + ry + rr], fill=(110, 88, 62))


def draw_fort(d, x, y, w, h):
    """A fort building with a US flag."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    # flag pole
    d.rectangle([x + 18, y + 14, x + 22, y + 62], fill=(70, 60, 48))
    # US flag: stripes + blue canton
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (248, 248, 248)
        d.rectangle([x + 22, y + 14 + i * 5, x + 62, y + 19 + i * 5], fill=col)
    d.rectangle([x + 22, y + 14, x + 40, y + 32], fill=(36, 54, 96))
    for sx, sy in [(26, 18), (33, 24), (27, 28), (35, 19)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # fort block with battlements
    d.rectangle([x + 20, y + 78, x + w - 20, y + h - 14], fill=(146, 116, 78))
    for bx in range(20, w - 20, 26):
        d.rectangle([x + bx, y + 64, x + bx + 14, y + 78], fill=(146, 116, 78))
    # door + windows
    d.rectangle([x + w // 2 - 14, y + h - 52, x + w // 2 + 14, y + h - 14], fill=(58, 44, 30))
    for wx in (38, w - 58):
        d.rectangle([x + wx, y + 96, x + wx + 16, y + 116], fill=(246, 220, 140))
    # gavel resting at base
    d.rectangle([x + w - 52, y + h - 26, x + w - 16, y + h - 18], fill=(90, 60, 30))
    d.rectangle([x + w - 46, y + h - 40, x + w - 30, y + h - 24], fill=(120, 82, 42))


def draw_ukraine(d, x, y, w, h):
    """Winter sky over a blue-and-yellow field, with falling snow."""
    d.rectangle([x, y, x + w, y + h], fill=(176, 205, 230))
    # simplified map shape, blue over yellow
    pts = [(18, 46), (52, 28), (96, 34), (128, 52), (122, 84), (86, 104),
           (48, 96), (22, 78)]
    d.polygon([(x + px, y + py) for px, py in pts], fill=(36, 84, 160))
    d.polygon([(x + 22, y + 78), (x + 48, y + 96), (x + 86, y + 104),
               (x + 122, y + 84), (x + 118, y + 98), (x + 60, y + 118),
               (x + 30, y + 96)], fill=(240, 200, 40))
    # ground snow
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(245, 248, 250))
    # snowflakes
    for sx, sy, r in [(14, 20, 4), (70, 12, 3), (120, 26, 4), (138, 66, 3),
                      (8, 90, 3), (100, 118, 4), (140, 116, 3), (40, 128, 3)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r], fill=(255, 255, 255))
        d.line([(x + sx - r - 2, y + sy), (x + sx + r + 2, y + sy)], fill=(255, 255, 255), width=1)
        d.line([(x + sx, y + sy - r - 2), (x + sx, y + sy + r + 2)], fill=(255, 255, 255), width=1)


def draw_capitol(d, x, y, w, h):
    """A white capitol dome on navy."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 48, 84))
    # flag
    d.rectangle([x + w // 2 - 1, y + 12, x + w // 2 + 1, y + 26], fill=(220, 220, 220))
    d.rectangle([x + w // 2 + 1, y + 12, x + w // 2 + 18, y + 21], fill=(178, 34, 34))
    # dome
    d.pieslice([x + w // 2 - 34, y + 22, x + w // 2 + 34, y + 90], 180, 360,
               fill=(240, 238, 230))
    d.rectangle([x + w // 2 - 34, y + 56, x + w // 2 + 34, y + 66], fill=(240, 238, 230))
    # drum + columns
    d.rectangle([x + w // 2 - 40, y + 66, x + w // 2 + 40, y + 72], fill=(226, 222, 210))
    for cx in range(w // 2 - 38, w // 2 + 40, 13):
        d.rectangle([x + cx, y + 72, x + cx + 6, y + 104], fill=(240, 238, 230))
    # base + steps
    d.rectangle([x + w // 2 - 52, y + 104, x + w // 2 + 52, y + 112], fill=(226, 222, 210))
    d.rectangle([x + w // 2 - 62, y + 112, x + w // 2 + 62, y + 120], fill=(210, 206, 194))
    d.rectangle([x + w // 2 - 70, y + 120, x + w // 2 + 70, y + 128], fill=(196, 192, 180))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # masthead
    f_mast = font(SERIF, 58)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 26), title, font=f_mast, fill=INK)
    rule(d, M, 104, W - M, 3)
    f_date = font(SANS_B, 30)
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 116), date, font=f_date, fill=RED)
    f_tag = font(SANS, 17)
    tag = "THE DAY'S WORLD NEWS  •  IN ONE PICTURE"
    gw = d.textlength(tag, font=f_tag)
    d.text(((W - gw) / 2, 156), tag, font=f_tag, fill=MUTED)
    rule(d, M, 184, W - M, 2)

    # ---- lead story: Gaza
    ly = 198
    draw_gaza(d, M, ly, 420, 268)
    tx = M + 440
    f_kick = font(SANS_B, 17)
    d.text((tx, ly), "GAZA  •  MIDDLE EAST", font=f_kick, fill=RED)
    f_h1 = font(SERIF, 33)
    y = text_block(d, tx, ly + 28, "Israel says it killed Hamas military chief in Gaza strike",
                   f_h1, W - M - tx, 40)
    f_b1 = font(SANS, 19)
    text_block(d, tx, y + 8,
               "The Israeli military said on Sunday it had killed Nafez Sbeih, head of "
               "Hamas's military wing, in an overnight strike on Gaza. Hamas has not "
               "confirmed the death.",
               f_b1, W - M - tx, 26)
    rule(d, M, 486, W - M, 2)

    # ---- 2x2 grid of stories
    grid_y = 502
    cell_w = (W - 2 * M - 24) // 2
    cell_h = 180
    gap = 24
    stories = [
        ("PAKISTAN", "Eight hostages killed in attack on Pakistan mine",
         "Militants stormed Barrick's Reko Diq mine in Balochistan, killing eight "
         "hostages — an Australian, two South Africans, five Pakistanis. All seven "
         "attackers were killed; operations suspended.",
         draw_mine),
        ("UNITED STATES", "First U.S. military execution in 65 years",
         "Former Maj. Nidal Hasan, the 2009 Fort Hood gunman, was executed by firing "
         "squad in Texas on Saturday. He was pronounced dead at 1:17 p.m.",
         draw_fort),
        ("UKRAINE", "CIA: no Ukraine peace deal before spring",
         "CIA Director John Ratcliffe said President Putin is unlikely to consider a "
         "diplomatic end to the war until at least spring 2027, after a winter campaign.",
         draw_ukraine),
        ("WASHINGTON", "Schumer to retire in 2028",
         "Senate Democratic leader Chuck Schumer, 76, says he will not seek re-election "
         "in 2028, days after winning another term as his party's leader. “It's time to "
         "pass the torch.”",
         draw_capitol),
    ]
    f_k2 = font(SANS_B, 14)
    f_h2 = font(SERIF, 22)
    f_b2 = font(SANS, 14)
    for i, (kick, head, body, art) in enumerate(stories):
        cx = M + (i % 2) * (cell_w + gap)
        cy = grid_y + (i // 2) * (cell_h + 14)
        art(d, cx, cy, 140, 150)
        tx2 = cx + 152
        tw2 = cell_w - 152
        d.text((tx2, cy + 2), kick, font=f_k2, fill=RED)
        y2 = text_block(d, tx2, cy + 24, head, f_h2, tw2, 26)
        text_block(d, tx2, y2 + 4, body, f_b2, tw2, 19)

    rule(d, M, 892, W - M, 2)

    # ---- also today strip
    f_at = font(SANS_B, 16)
    d.text((M, 904), "ALSO TODAY", font=f_at, fill=INK)
    f_ab = font(SANS, 16)
    y = 930
    y = text_block(d, M, y,
                   "AUSTRALIA — Meta says it removed 1.54 million under-16 accounts in the "
                   "first year of the teen social-media ban.",
                   f_ab, W - 2 * M, 22)
    y = text_block(d, M, y + 6,
                   "ISRAEL — Opposition leader Gadi Eisenkot faces a midnight deadline to "
                   "form a government or seek a 14-day extension.",
                   f_ab, W - 2 * M, 22)

    # ---- footer
    rule(d, M, 990, W - M, 1)
    f_f = font(SANS, 13)
    foot = "Reported 6 December 2026  •  Sources: Reuters, Associated Press, The New York Times, The Wall Street Journal, CNN"
    fw = d.textlength(foot, font=f_f)
    d.text(((W - fw) / 2, 996), foot, font=f_f, fill=MUTED)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
