"""Generate pure-English Chrome Web Store screenshots (1280x800).

Outputs 5 screenshots into store-assets-real-en/.
Design mirrors the existing CN+EN screenshots, with English UI copy.
"""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "store-assets-real-en"
OUT.mkdir(parents=True, exist_ok=True)
ICON = Image.open(ROOT / "icons" / "icon128.png").convert("RGBA")

C = {
    "bg_left": "#FFFDF2",
    "bg_right": "#FFF3C8",
    "orange": "#E07700",
    "brown": "#743112",
    "brown_soft": "#8A5A3A",
    "card_border": "#F1DDB0",
    "stat_bg": "#FFF1C2",
    "stat_border": "#EACF92",
    "header_bg": "#FFF6D8",
    "white": "#FFFFFF",
    "border": "#E6D3A8",
    "green": "#109A60",
    "red": "#DC3636",
    "blue": "#3B82F6",
    "purple": "#7A4FA8",
    "gray": "#8A8A8A",
    "light_blue": "#9CC9E8",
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


def draw_sun(draw, cx, cy, r, color):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=2)
    for i in range(8):
        a = math.pi / 4 * i
        draw.line((cx + math.cos(a) * (r + 4), cy + math.sin(a) * (r + 4),
                   cx + math.cos(a) * (r + 8), cy + math.sin(a) * (r + 8)),
                  fill=color, width=2)


def draw_check_badge(draw, cx, cy, size, bg, fg="#FFFFFF"):
    r = size / 2
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=bg)
    draw.line((cx - r * 0.42, cy + r * 0.02, cx - r * 0.1, cy + r * 0.34), fill=fg, width=max(3, int(size * 0.12)))
    draw.line((cx - r * 0.1, cy + r * 0.34, cx + r * 0.45, cy - r * 0.32), fill=fg, width=max(3, int(size * 0.12)))


def draw_chevron(draw, x, y, color, w=7, h=4):
    draw.line((x, y, x + w / 2, y + h), fill=color, width=2)
    draw.line((x + w / 2, y + h, x + w, y), fill=color, width=2)


# ── Left column ────────────────────────────────────────────────
def draw_left(draw, heading, body, cards):
    lx = 76
    draw.text((lx, 66), "FolderMark", fill=C["orange"], font=font(46, bold=True))
    draw.text((lx, 126), "Organize bookmarks faster", fill=C["brown"], font=font(21))
    draw.line((lx, 160, 556, 160), fill=C["brown"], width=3)

    y = 190
    hf = font(34, bold=True)
    for line in wrap(draw, heading, hf, 476):
        draw.text((lx, y), line, fill=C["brown"], font=hf)
        y += 44

    y += 14
    bf = font(20)
    for line in wrap(draw, body, bf, 476):
        draw.text((lx, y), line, fill=C["brown_soft"], font=bf)
        y += 28

    y += 40
    for title, sub, color in cards:
        draw.rounded_rectangle((lx, y, lx + 452, y + 78), radius=12,
                               fill=C["white"], outline=C["card_border"], width=2)
        draw.rounded_rectangle((lx, y, lx + 7, y + 78), radius=3, fill=color)
        draw.text((lx + 26, y + 13), title, fill=C["brown"], font=font(19, bold=True))
        draw.text((lx + 26, y + 44), sub, fill=C["brown_soft"], font=font(14))
        y += 78 + 24


# ── Popup mock (shared chrome) ─────────────────────────────────
def draw_mock_chrome(img, draw, active_tab):
    mx, my, mw, mh = 732, 52, 496, 720

    draw.rounded_rectangle((mx + 5, my + 5, mx + mw + 5, my + mh + 5), radius=22, fill=C["shadow"])
    draw.rounded_rectangle((mx, my, mx + mw, my + mh), radius=22, fill="#FFFDF4", outline="#C98A2A", width=3)
    draw.rounded_rectangle((mx + 5, my + 5, mx + mw - 5, my + mh - 5), radius=18,
                           fill=C["white"], outline=C["border"], width=1)

    # scrollbar
    draw.rounded_rectangle((mx + mw - 11, my + 78, mx + mw - 7, my + mh - 110), radius=2, fill="#BEBEBE")

    x0, x1 = mx + 16, mx + mw - 16

    # header
    hx0, hy0, hx1, hy1 = mx + 12, my + 12, mx + mw - 12, my + 80
    draw.rounded_rectangle((hx0, hy0, hx1, hy1), radius=10, fill=C["header_bg"])
    paste_icon(img, hx0 + 10, hy0 + 12, 34)
    draw.text((hx0 + 52, hy0 + 10), "FolderMark", fill=C["orange"], font=font(20, bold=True))
    draw.text((hx0 + 52, hy0 + 38), "Organize faster", fill=C["brown_soft"], font=font(11))
    draw_sun(draw, hx1 - 30, hy0 + 34, 6, C["orange"])

    # search row
    sy = my + 94
    draw.rounded_rectangle((x0, sy, x0 + 316, sy + 42), radius=8,
                           fill=C["white"], outline=C["border"], width=2)
    draw.ellipse((x0 + 12, sy + 12, x0 + 24, sy + 24), outline=C["brown_soft"], width=2)
    draw.line((x0 + 23, sy + 23, x0 + 29, sy + 29), fill=C["brown_soft"], width=2)
    draw.text((x0 + 38, sy + 11), "Search folders...", fill=C["brown_soft"], font=font(14))

    bx = x0 + 324
    draw.rounded_rectangle((bx, sy, bx + 44, sy + 42), radius=8,
                           fill=C["white"], outline=C["border"], width=2)
    paste_icon(img, bx + 11, sy + 8, 22)

    csel = bx + 52
    draw.rounded_rectangle((csel, sy, csel + 88, sy + 42), radius=8,
                           fill=C["white"], outline=C["border"], width=2)
    draw.text((csel + 9, sy + 12), "All Colors", fill=C["brown"], font=font(12))
    draw_chevron(draw, csel + 71, sy + 18, C["brown"])

    # 2x2 stats
    st = my + 152
    gap = 12
    cw = (x1 - x0 - gap) // 2
    ch = 74
    stats = [("13", "Folders"), ("90", "Bookmarks"), ("0", "Empty"), ("0", "Duplicates")]
    for i, (num, label) in enumerate(stats):
        cx = x0 + (i % 2) * (cw + gap)
        cy = st + (i // 2) * (ch + gap)
        draw.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=10,
                               fill=C["stat_bg"], outline=C["stat_border"], width=2)
        nf = font(26, bold=True)
        draw.text((cx + cw / 2 - tw(draw, num, nf) / 2, cy + 8), num, fill=C["orange"], font=nf)
        lf = font(13)
        draw.text((cx + cw / 2 - tw(draw, label, lf) / 2, cy + 46), label, fill=C["brown_soft"], font=lf)

    # tabs
    ty = my + 326
    tabs = ["Folders", "Duplicates", "Smart", "Stats", "Settings"]
    tab_w = (x1 - x0) / 5
    for i, label in enumerate(tabs):
        tx = x0 + i * tab_w
        active = i == active_tab
        f = font(14, bold=active)
        draw.text((tx + tab_w / 2 - tw(draw, label, f) / 2, ty + 8), label,
                  fill=C["orange"] if active else C["brown"], font=f)
        if active:
            draw.rounded_rectangle((tx + 12, ty + 34, tx + tab_w - 12, ty + 38), radius=2, fill=C["orange"])
    draw.line((x0, ty + 40, x1, ty + 40), fill="#F0E2C0", width=1)

    return (x0, ty + 48, x1, my + mh - 16)


# ── Page contents ──────────────────────────────────────────────
def content_folders(img, draw, box):
    x0, y0, x1, y1 = box

    draw.rounded_rectangle((x0, y0, x0 + 150, y0 + 34), radius=7,
                           fill=C["white"], outline=C["border"], width=2)
    draw.text((x0 + 12, y0 + 8), "Sort: Name", fill=C["brown"], font=font(12))
    draw_chevron(draw, x0 + 130, y0 + 14, C["brown"])

    draw.rounded_rectangle((x1 - 88, y0, x1, y0 + 34), radius=7, fill=C["orange"])
    nf = font(13, bold=True)
    draw.text((x1 - 88 + (88 - tw(draw, "+ New", nf)) / 2, y0 + 8), "+ New", fill=C["white"], font=nf)

    rows = [
        ("Work", "19", "17 hours ago", C["orange"]),
        ("Navigation", "3", "2026/3/13", C["blue"]),
        ("Tools", "12", "23 hours ago", C["orange"]),
        ("Read", "8", "2026/5/24", C["purple"]),
        ("Temp", "8", "22 hours ago", C["gray"]),
        ("AI", "15", "4 days ago", C["orange"]),
        ("Dropshipping", "5", "2026/6/18", C["green"]),
        ("Archive", "2", "2026/6/18", C["light_blue"]),
    ]
    ry = y0 + 46
    rh, step = 31, 35
    for name, count, when, color in rows:
        draw.rounded_rectangle((x0, ry, x1, ry + rh), radius=7,
                               fill=C["white"], outline=C["border"], width=2)
        draw.rounded_rectangle((x0, ry, x0 + 5, ry + rh), radius=2, fill=color)
        draw.rounded_rectangle((x0 + 14, ry + 9, x0 + 26, ry + 21), radius=3,
                               outline=C["brown_soft"], width=1)
        paste_icon(img, x0 + 34, ry + 7, 16)
        draw.text((x0 + 56, ry + 7), name, fill=C["brown"], font=font(12, bold=True))
        right = f"{count}  ·  {when}"
        rf = font(10)
        draw.text((x1 - tw(draw, right, rf) - 10, ry + 10), right, fill=C["gray"], font=rf)
        ry += step


def content_duplicates(img, draw, box):
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2

    draw.text((x0, y0 + 4), "Duplicate Folders", fill=C["brown"], font=font(14, bold=True))
    draw_check_badge(draw, cx, y0 + 68, 46, "#E8F6EE", C["green"])
    draw.ellipse((cx - 23, y0 + 45, cx + 23, y0 + 91), outline=C["green"], width=2)
    t1, f1 = "No duplicate folders!", font(15, bold=True)
    draw.text((cx - tw(draw, t1, f1) / 2, y0 + 102), t1, fill=C["brown"], font=f1)
    t2, f2 = "Your folder structure is very tidy.", font(12)
    draw.text((cx - tw(draw, t2, f2) / 2, y0 + 128), t2, fill=C["gray"], font=f2)

    draw.text((x0, y0 + 176), "Duplicate Bookmarks", fill=C["brown"], font=font(14, bold=True))
    draw.rounded_rectangle((x1 - 136, y0 + 170, x1, y0 + 202), radius=7, fill=C["red"])
    bt, bf = "Clean Duplicates", font(12, bold=True)
    draw.text((x1 - 136 + (136 - tw(draw, bt, bf)) / 2, y0 + 178), bt, fill=C["white"], font=bf)

    draw_check_badge(draw, cx, y0 + 246, 46, "#E8F6EE", C["green"])
    draw.ellipse((cx - 23, y0 + 223, cx + 23, y0 + 269), outline=C["green"], width=2)
    t3 = "No duplicate bookmarks!"
    draw.text((cx - tw(draw, t3, f1) / 2, y0 + 280), t3, fill=C["brown"], font=f1)
    t4 = "All your bookmarks are unique."
    draw.text((cx - tw(draw, t4, f2) / 2, y0 + 306), t4, fill=C["gray"], font=f2)


def content_smart(img, draw, box):
    x0, y0, x1, y1 = box

    draw.text((x0, y0 + 4), "Smart Features", fill=C["brown"], font=font(14, bold=True))

    # health card
    hy = y0 + 32
    draw.rounded_rectangle((x0, hy, x1, hy + 96), radius=10, fill="#FFFBEB", outline=C["border"], width=2)
    cx, cy, r = x0 + 62, hy + 48, 30
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), outline="#E8E0C8", width=7)
    draw.arc((cx - r, cy - r, cx + r, cy + r), -90, 270, fill=C["green"], width=7)
    nf = font(20, bold=True)
    draw.text((cx - tw(draw, "99", nf) / 2, cy - 14), "99", fill=C["orange"], font=nf)
    sf = font(9)
    draw.text((cx - tw(draw, "Score", sf) / 2, cy + 12), "Score", fill=C["gray"], font=sf)

    for i, (label, value) in enumerate([("Folders", "13"), ("Issues", "0")]):
        draw.text((x0 + 150, hy + 24 + i * 28), label, fill=C["brown"], font=font(12))
        draw.text((x1 - 24, hy + 24 + i * 28), value, fill=C["brown"], font=font(12, bold=True))

    # broken card
    by = hy + 110
    draw.rounded_rectangle((x0, by, x1, y1), radius=10, fill="#FFFBEB", outline=C["border"], width=2)
    draw.text((x0 + 12, by + 10), "Broken Bookmarks", fill=C["brown"], font=font(13, bold=True))
    draw.rounded_rectangle((x1 - 70, by + 8, x1 - 10, by + 32), radius=6, fill=C["orange"])
    sf2 = font(11, bold=True)
    draw.text((x1 - 70 + (60 - tw(draw, "Scan", sf2)) / 2, by + 13), "Scan", fill=C["white"], font=sf2)

    draw.rounded_rectangle((x0 + 12, by + 42, x1 - 12, by + 46), radius=2, fill="#F6E6BC")
    draw.text((x0 + 12, by + 52), "Checking...", fill=C["gray"], font=font(10))
    draw.text((x1 - 46, by + 52), "0 / 0", fill=C["gray"], font=font(10))

    cx2 = (x0 + x1) / 2
    draw.rounded_rectangle((cx2 - 20, by + 78, cx2 + 20, by + 118), radius=8, fill=C["green"])
    draw.line((cx2 - 9, by + 98, cx2 - 2, by + 106), fill=C["white"], width=4)
    draw.line((cx2 - 2, by + 106, cx2 + 11, by + 90), fill=C["white"], width=4)

    t1, f1 = "No broken bookmarks!", font(14, bold=True)
    draw.text((cx2 - tw(draw, t1, f1) / 2, by + 128), t1, fill=C["brown"], font=f1)
    t2, f2 = "All your bookmarks are accessible.", font(11)
    draw.text((cx2 - tw(draw, t2, f2) / 2, by + 152), t2, fill=C["gray"], font=f2)


def content_stats(img, draw, box):
    x0, y0, x1, y1 = box
    w = x1 - x0

    draw.text((x0, y0 + 4), "Statistics", fill=C["brown"], font=font(14, bold=True))

    cards = [("13", "Folders"), ("90", "Bookmarks"), ("6.9", "Avg/Folder"), ("77%", "Colored")]
    cw = (w - 12) // 2
    ch = 62
    for i, (num, label) in enumerate(cards):
        cx = x0 + (i % 2) * (cw + 12)
        cy = y0 + 32 + (i // 2) * (ch + 10)
        draw.rounded_rectangle((cx, cy, cx + cw, cy + ch), radius=9,
                               fill=C["stat_bg"], outline=C["stat_border"], width=2)
        draw.text((cx + 16, cy + 9), num, fill=C["orange"], font=font(20, bold=True))
        draw.text((cx + 16, cy + 37), label, fill=C["brown_soft"], font=font(11))

    dy = y0 + 32 + 2 * (ch + 10) + 6
    draw.text((x0, dy), "Color Distribution", fill=C["brown"], font=font(13, bold=True))

    rows = [
        ("None", 3, None),
        ("Orange", 2, C["orange"]),
        ("Purple", 1, C["purple"]),
        ("#c9dd1d", 1, "#C9DD1D"),
        ("Red", 1, C["red"]),
        ("#757575", 1, "#757575"),
        ("#82fe4d", 1, "#82FE4D"),
    ]
    bar_x0, bar_x1 = x0 + 80, x1 - 34
    ry = dy + 24
    for label, val, col in rows:
        draw.text((x0 + 4, ry), label, fill=C["brown_soft"], font=font(10))
        draw.rounded_rectangle((bar_x0, ry + 2, bar_x1, ry + 12), radius=3, fill="#F6EBC8")
        if col:
            fill_w = max(12, int((bar_x1 - bar_x0) * val / 3))
            draw.rounded_rectangle((bar_x0, ry + 2, bar_x0 + fill_w, ry + 12), radius=3, fill=col)
        draw.text((x1 - 24, ry), str(val), fill=C["brown"], font=font(10))
        ry += 18


def _row_setting(draw, x0, y, x1, label, value):
    draw.rounded_rectangle((x0, y, x1, y + 26), radius=6, fill=C["white"], outline=C["border"], width=1)
    draw.text((x0 + 10, y + 6), label, fill=C["brown"], font=font(11))
    sw = 84
    sx = x1 - sw - 6
    draw.rounded_rectangle((sx, y + 3, sx + sw, y + 23), radius=5, fill=C["stat_bg"], outline=C["stat_border"], width=1)
    vf = font(10)
    draw.text((sx + (sw - tw(draw, value, vf) - 12) / 2, y + 7), value, fill=C["brown"], font=vf)
    draw_chevron(draw, sx + sw - 17, y + 12, C["brown"], w=6, h=3)


def _row_check(draw, x0, y, x1, label, checked):
    draw.rounded_rectangle((x0, y, x1, y + 26), radius=6, fill=C["white"], outline=C["border"], width=1)
    draw.text((x0 + 10, y + 6), label, fill=C["brown"], font=font(11))
    box = 14
    bx = x1 - 10 - box
    by = y + 6
    draw.rounded_rectangle((bx, by, bx + box, by + box), radius=3,
                           fill="#2F6FE0" if checked else C["white"],
                           outline="#2F6FE0" if checked else C["border"], width=1)
    if checked:
        draw.line((bx + 3, by + 7, bx + 6, by + 10), fill=C["white"], width=2)
        draw.line((bx + 6, by + 10, bx + 11, by + 4), fill=C["white"], width=2)


def content_settings(img, draw, box):
    x0, y0, x1, y1 = box

    draw.text((x0, y0 + 4), "Settings", fill=C["brown"], font=font(14, bold=True))

    ay = y0 + 30
    draw.rounded_rectangle((x0, ay, x1, ay + 96), radius=10, fill="#FFFBEB", outline=C["border"], width=2)
    draw.text((x0 + 12, ay + 8), "Appearance", fill=C["brown"], font=font(12, bold=True))
    _row_setting(draw, x0 + 12, ay + 30, x1 - 12, "Theme", "Light")
    _row_setting(draw, x0 + 12, ay + 60, x1 - 12, "Language", "English")

    oy = ay + 106
    draw.rounded_rectangle((x0, oy, x1, oy + 116), radius=10, fill="#FFFBEB", outline=C["border"], width=2)
    draw.text((x0 + 12, oy + 8), "Operations", fill=C["brown"], font=font(12, bold=True))
    _row_check(draw, x0 + 12, oy + 26, x1 - 12, "Confirm Delete", True)
    _row_check(draw, x0 + 12, oy + 54, x1 - 12, "Hide root folders", True)
    _row_setting(draw, x0 + 12, oy + 82, x1 - 12, "Action Position", "Right")

    dy = oy + 126
    draw.rounded_rectangle((x0, dy, x1, dy + 64), radius=10, fill="#FFFBEB", outline=C["border"], width=2)
    draw.text((x0 + 12, dy + 8), "Data", fill=C["brown"], font=font(12, bold=True))
    for i, label in enumerate(["Export", "Import"]):
        bx = x0 + 12 + i * 120
        draw.rounded_rectangle((bx, dy + 28, bx + 108, dy + 56), radius=6,
                               fill=C["white"], outline=C["border"], width=2)
        bf = font(11)
        draw.text((bx + (108 - tw(draw, label, bf)) / 2, dy + 34), label, fill=C["brown"], font=bf)


SHOTS = [
    {
        "file": "01-real-folders-en-1280x800.png",
        "heading": "Real UI: manage bookmark folders in one place",
        "body": "Search, sort, filter by color, and manage folders from one focused popup.",
        "cards": [
            ("Color-coded folders", "Tag folders with color and icons", C["orange"]),
            ("Bookmark counts at a glance", "See counts, path and date", C["green"]),
            ("Batch select and organize", "Recolor, merge, or delete in bulk", C["red"]),
        ],
        "tab": 0,
        "content": content_folders,
    },
    {
        "file": "02-real-duplicates-en-1280x800.png",
        "heading": "Find duplicate folders and duplicate bookmarks",
        "body": "Spot duplicates quickly, with confirmation and backup before cleanup.",
        "cards": [
            ("Duplicate folder detection", "Find folders with the same name", C["orange"]),
            ("Duplicate bookmark cleanup", "Remove repeated URLs safely", C["red"]),
            ("Backup before deletion", "Automatic JSON backup prompt", C["green"]),
        ],
        "tab": 1,
        "content": content_duplicates,
    },
    {
        "file": "03-real-smart-en-1280x800.png",
        "heading": "Smart tools: health score and broken-link checks",
        "body": "Check broken links, empty folders, and cleanup suggestions to keep bookmarks tidy.",
        "cards": [
            ("Bookmark health score", "See the overall state of your library", C["green"]),
            ("Broken bookmark scan", "Verify links and remove dead ones", C["red"]),
            ("Cleanup suggestions", "Actionable tips for a tidy library", C["orange"]),
        ],
        "tab": 2,
        "content": content_smart,
    },
    {
        "file": "04-real-stats-en-1280x800.png",
        "heading": "Statistics: understand your bookmark structure",
        "body": "Understand your library through counts, averages, and color distribution.",
        "cards": [
            ("Folder and bookmark totals", "Overview of your whole library", C["orange"]),
            ("Color distribution", "See which colors you use most", C["green"]),
            ("Average bookmarks per folder", "Spot overloaded folders fast", C["red"]),
        ],
        "tab": 3,
        "content": content_stats,
    },
    {
        "file": "05-real-settings-en-1280x800.png",
        "heading": "Settings and backups: local-first",
        "body": "Switch theme and language, import or export settings, with local processing.",
        "cards": [
            ("English UI, 8 languages", "Switch languages anytime", C["orange"]),
            ("Import and export config", "Backup or move your setup", C["green"]),
            ("Local privacy processing", "Bookmarks never leave your browser", C["red"]),
        ],
        "tab": 4,
        "content": content_settings,
    },
]


def render(shot):
    W, H = 1280, 800
    img = Image.new("RGB", (W, H), C["bg_left"])
    draw = ImageDraw.Draw(img)

    # right warm panel + top orange strip
    draw.rectangle((585, 0, W, H), fill=C["bg_right"])
    draw.rectangle((585, 0, W, 8), fill=C["orange"])

    draw_left(draw, shot["heading"], shot["body"], shot["cards"])
    box = draw_mock_chrome(img, draw, shot["tab"])
    shot["content"](img, draw, box)

    out = OUT / shot["file"]
    img.save(out)
    print("Saved", out)


if __name__ == "__main__":
    for shot in SHOTS:
        render(shot)
