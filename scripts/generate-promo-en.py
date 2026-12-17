"""Generate pure-English FolderMark promo tiles.

Outputs into store-assets-real-en/:
- promo-marquee-1400x560-en.png
- promo-small-440x280-en.png

Same visual system as the bilingual promos, English copy only.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "store-assets-real-en"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ICON = Image.open(ROOT / "icons" / "icon128.png").convert("RGBA")

COLORS = {
    "bg": "#FFF9E6",
    "bg_right": "#FDEEB8",
    "orange": "#E07700",
    "brown": "#743112",
    "brown_soft": "#A0521D",
    "amber": "#F6CF5B",
    "green": "#109A60",
    "blue": "#3B82F6",
    "gray": "#9CA3AF",
    "white": "#FFFFFF",
    "border": "#E6CFA0",
    "stat_bg": "#FFF4C8",
    "card": "#FFFDF2",
    "card_border": "#EFC983",
    "shadow": "#EAD9A8",
}


def font(size, bold=False):
    candidates = []
    if bold:
        candidates += [
            Path("C:/Windows/Fonts/msyhbd.ttc"),
            Path("C:/Windows/Fonts/simhei.ttf"),
        ]
    candidates += [
        Path("C:/Windows/Fonts/msyh.ttc"),
        Path("C:/Windows/Fonts/simhei.ttf"),
        Path("C:/Windows/Fonts/simsun.ttc"),
    ]
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def tw(draw, value, f):
    return draw.textbbox((0, 0), value, font=f)[2]


def fit_font(draw, value, max_size, max_w, bold=False, min_size=7):
    for size in range(max_size, min_size - 1, -1):
        f = font(size, bold=bold)
        if tw(draw, value, f) <= max_w:
            return f
    return font(min_size, bold=bold)


def wrap(draw, value, f, max_w):
    lines, cur = [], ""
    for word in value.split():
        candidate = (cur + " " + word).strip()
        if tw(draw, candidate, f) <= max_w:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def paste_icon(img, x, y, size):
    ic = ICON.resize((size, size), Image.LANCZOS)
    img.paste(ic, (int(x), int(y)), ic)


def text_center(draw, cx, y, value, f, fill):
    draw.text((cx - tw(draw, value, f) / 2, y), value, fill=fill, font=f)


# ── Large promo (1400 x 560) ───────────────────────────────────
def popup_card(img, draw, x, y, w, h, rows):
    draw.rounded_rectangle((x + 6, y + 6, x + w + 6, y + h + 6), radius=14, fill=COLORS["shadow"])
    draw.rounded_rectangle((x, y, x + w, y + h), radius=14,
                           fill=COLORS["card"], outline=COLORS["card_border"], width=3)

    pad = 18
    paste_icon(img, x + pad, y + pad, 40)
    draw.text((x + pad + 50, y + pad - 2), "FolderMark", fill=COLORS["orange"], font=font(24, bold=True))
    draw.text((x + pad + 50, y + pad + 30), "Organize faster", fill=COLORS["orange"], font=font(14))

    sy = y + pad + 60
    draw.rounded_rectangle((x + pad, sy, x + w - pad, sy + 40), radius=8,
                           fill=COLORS["white"], outline=COLORS["border"], width=2)
    draw.text((x + pad + 16, sy + 10), "Search folders...", fill=COLORS["brown_soft"], font=font(15))

    st_y = sy + 54
    gap = 10
    card_w = (w - pad * 2 - gap) // 2
    card_h = 70
    stats = [("13", "Folders"), ("90", "Bookmarks"), ("0", "Empty"), ("0", "Duplicates")]
    for i, (num, label) in enumerate(stats):
        cx = x + pad + (i % 2) * (card_w + gap)
        cy = st_y + (i // 2) * (card_h + gap)
        draw.rounded_rectangle((cx, cy, cx + card_w, cy + card_h), radius=9,
                               fill=COLORS["stat_bg"], outline=COLORS["border"], width=2)
        nf = font(26, bold=True)
        draw.text((cx + card_w / 2 - tw(draw, num, nf) / 2, cy + 8), num,
                  fill=COLORS["orange"], font=nf)
        lf = font(14)
        draw.text((cx + card_w / 2 - tw(draw, label, lf) / 2, cy + 42), label,
                  fill=COLORS["brown_soft"], font=lf)

    ry = st_y + 2 * card_h + gap + 16
    for name, count, dot in rows:
        draw.rounded_rectangle((x + pad, ry, x + w - pad, ry + 36), radius=8,
                               fill=COLORS["white"], outline=COLORS["border"], width=2)
        draw.ellipse((x + pad + 12, ry + 12, x + pad + 24, ry + 24), fill=dot)
        paste_icon(img, x + pad + 32, ry + 8, 20)
        draw.text((x + pad + 60, ry + 9), name, fill=COLORS["brown"], font=font(16))
        cf = font(16, bold=True)
        draw.text((x + w - pad - 14 - tw(draw, count, cf), ry + 9), count,
                  fill=COLORS["orange"], font=cf)
        ry += 42


def stats_card(draw, x, y, w, h):
    draw.rounded_rectangle((x + 6, y + 6, x + w + 6, y + h + 6), radius=14, fill=COLORS["shadow"])
    draw.rounded_rectangle((x, y, x + w, y + h), radius=14,
                           fill=COLORS["white"], outline=COLORS["card_border"], width=3)
    draw.text((x + 26, y + 22), "Statistics", fill=COLORS["brown"], font=font(28, bold=True))

    box_x, box_w, box_h, gap = x + 26, w - 52, 68, 14
    by = y + 80
    for num, label, color in [("13", "Folders", COLORS["orange"]),
                              ("90", "Bookmarks", COLORS["orange"]),
                              ("77%", "Colored", COLORS["green"])]:
        draw.rounded_rectangle((box_x, by, box_x + box_w, by + box_h), radius=10,
                               fill=COLORS["stat_bg"], outline=COLORS["border"], width=2)
        draw.text((box_x + 26, by + box_h / 2), num, fill=color,
                  font=font(24, bold=True), anchor="lm")
        draw.text((box_x + box_w * 0.45, by + box_h / 2), label, fill=COLORS["brown"],
                  font=font(16), anchor="lm")
        by += box_h + gap


def large_promo():
    W, H = 1400, 560
    img = Image.new("RGB", (W, H), COLORS["bg"])
    draw = ImageDraw.Draw(img)
    draw.rectangle((600, 0, W, H), fill=COLORS["bg_right"])
    draw.rectangle((0, 0, W, 8), fill=COLORS["orange"])

    lx = 64
    paste_icon(img, lx, 26, 60)
    draw.text((lx + 76, 30), "FolderMark", fill=COLORS["orange"], font=font(48, bold=True))

    draw.text((lx, 118), "Organize your bookmarks", fill=COLORS["brown"], font=font(30, bold=True))
    draw.text((lx, 162), "Faster, cleaner, and easier", fill=COLORS["orange"], font=font(22, bold=True))

    feat = "Color labels · statistics · duplicate cleanup · broken-link checks"
    draw.text((lx, 212), feat, fill=COLORS["brown"], font=fit_font(draw, feat, 18, 520, bold=True))

    sub = "One focused popup to tidy your library, clean up duplicates, and keep every folder easy to find."
    ef = font(16)
    ey = 246
    for line in wrap(draw, sub, ef, 440):
        draw.text((lx, ey), line, fill=COLORS["brown_soft"], font=ef)
        ey += 24

    pills = [("One popup", "All in one view"), ("Backup first", "Safe delete + undo"), ("Local-first", "Stays on device")]
    px = lx
    for title, sub_text in pills:
        t_f, s_f = font(16, bold=True), font(11)
        pw = max(tw(draw, title, t_f), tw(draw, sub_text, s_f)) + 36
        draw.rounded_rectangle((px, 322, px + pw, 396), radius=12,
                               fill=COLORS["white"], outline=COLORS["brown"], width=2)
        draw.text((px + 18, 334), title, fill=COLORS["brown"], font=t_f)
        draw.text((px + 18, 360), sub_text, fill=COLORS["brown_soft"], font=s_f)
        px += pw + 16

    rows = [("Navigation", "3", COLORS["blue"]), ("Tools", "12", COLORS["orange"]),
            ("Temp", "8", COLORS["gray"]), ("AI", "15", COLORS["amber"])]
    popup_card(img, draw, 932, 44, 306, 488, rows)
    popup_card(img, draw, 636, 36, 306, 496, rows)
    stats_card(draw, 1020, 116, 304, 330)

    out = OUT_DIR / "promo-marquee-1400x560-en.png"
    img.save(out)
    print("Saved", out)


# ── Small promo (440 x 280) ────────────────────────────────────
def small_promo():
    W, H = 440, 280
    img = Image.new("RGB", (W, H), COLORS["bg"])
    draw = ImageDraw.Draw(img)
    draw.rectangle((210, 0, W, H), fill=COLORS["bg_right"])
    draw.rectangle((0, 0, W, 10), fill=COLORS["orange"])

    lx = 18
    paste_icon(img, lx, 32, 36)
    draw.text((lx + 46, 38), "FolderMark", fill=COLORS["orange"], font=font(24, bold=True))

    heading = "Organize bookmarks"
    draw.text((lx, 82), heading, fill=COLORS["brown"], font=fit_font(draw, heading, 17, 198, bold=True))
    draw.text((lx, 108), "Faster, cleaner, easier", fill=COLORS["orange"], font=font(10, bold=True))

    feat = "Color labels · stats · cleanup"
    draw.text((lx, 128), feat, fill=COLORS["brown"], font=fit_font(draw, feat, 10, 198, bold=True))
    draw.text((lx, 145), "Duplicate & broken-link checks", fill=COLORS["brown_soft"], font=font(8))

    px = lx
    for label in ["One popup", "Backup", "Local-first"]:
        pf = fit_font(draw, label, 10, 52, bold=True)
        pw = tw(draw, label, pf) + 14
        draw.rounded_rectangle((px, 176, px + pw, 202), radius=7,
                               fill=COLORS["white"], outline=COLORS["brown"], width=1)
        draw.text((px + 7, 182), label, fill=COLORS["brown"], font=pf)
        px += pw + 5

    mx, my, mw, mh = 222, 30, 198, 232
    draw.rounded_rectangle((mx + 4, my + 4, mx + mw + 4, my + mh + 4), radius=10, fill=COLORS["shadow"])
    draw.rounded_rectangle((mx, my, mx + mw, my + mh), radius=10,
                           fill="#FFFDF2", outline="#EFC983", width=2)

    paste_icon(img, mx + 13, my + 7, 24)
    draw.text((mx + 44, my + 8), "FolderMark", fill=COLORS["orange"], font=font(13, bold=True))
    draw.text((mx + 44, my + 26), "Organize faster", fill=COLORS["orange"], font=font(8))

    sy = my + 46
    draw.rounded_rectangle((mx + 12, sy, mx + mw - 12, sy + 17), radius=5,
                           fill=COLORS["white"], outline=COLORS["border"], width=1)
    draw.text((mx + 20, sy + 4), "Search folders...", fill=COLORS["brown_soft"], font=font(8))

    st_y = sy + 25
    card_w = (mw - 24 - 8) // 2
    card_h = 29
    stats = [("13", "Folders"), ("90", "Bookmarks"), ("0", "Empty"), ("0", "Duplicates")]
    for i, (num, label) in enumerate(stats):
        cx = mx + 12 + (i % 2) * (card_w + 8)
        cy = st_y + (i // 2) * (card_h + 5)
        draw.rounded_rectangle((cx, cy, cx + card_w, cy + card_h), radius=6,
                               fill=COLORS["stat_bg"], outline=COLORS["border"], width=1)
        text_center(draw, cx + card_w / 2, cy + 3, num, font(13, bold=True), COLORS["orange"])
        text_center(draw, cx + card_w / 2, cy + 17, label, font(8), COLORS["brown_soft"])

    rows = [("Navigation", "3", COLORS["blue"]), ("Tools", "12", COLORS["orange"]),
            ("Temp", "8", COLORS["gray"]), ("AI", "15", COLORS["amber"])]
    ry = st_y + 2 * card_h + 5 + 6
    for name, count, dot in rows:
        draw.rounded_rectangle((mx + 12, ry, mx + mw - 12, ry + 17), radius=4,
                               fill=COLORS["white"], outline=COLORS["border"], width=1)
        draw.ellipse((mx + 17, ry + 6, mx + 24, ry + 13), fill=dot)
        paste_icon(img, mx + 28, ry + 3, 11)
        draw.text((mx + 43, ry + 3), name, fill=COLORS["brown"], font=font(9))
        cf = font(9, bold=True)
        draw.text((mx + mw - 17 - tw(draw, count, cf), ry + 3), count, fill=COLORS["orange"], font=cf)
        ry += 20

    bx, by, bw, bh = 306, 244, 92, 26
    draw.rounded_rectangle((bx + 3, by + 3, bx + bw + 3, by + bh + 3), radius=7, fill=COLORS["shadow"])
    draw.rounded_rectangle((bx, by, bx + bw, by + bh), radius=7,
                           fill=COLORS["white"], outline=COLORS["border"], width=2)
    draw.text((bx + 10, by + bh / 2), "77%", fill=COLORS["green"], font=font(13, bold=True), anchor="lm")
    draw.text((bx + 48, by + bh / 2), "Colored", fill=COLORS["brown"], font=font(9), anchor="lm")

    out = OUT_DIR / "promo-small-440x280-en.png"
    img.save(out)
    print("Saved", out)


if __name__ == "__main__":
    large_promo()
    small_promo()
