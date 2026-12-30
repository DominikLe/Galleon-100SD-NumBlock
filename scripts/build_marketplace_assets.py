import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
IMGS_DIR = REPO_ROOT / "de.galleon.numblock.sdPlugin" / "imgs"
OUT_DIR = REPO_ROOT / "docs" / "marketplace"
OUT_DIR.mkdir(parents=True, exist_ok=True)

W, H = 1920, 960

BG_DARK = (11, 13, 18, 255)
CARD_BG = (22, 26, 35, 255)
CARD_BORDER = (52, 60, 76, 255)
TEXT_MAIN = (244, 246, 250, 255)
TEXT_SUB = (162, 172, 192, 255)
TEXT_MUTED = (120, 130, 150, 255)
ACCENT_AMBER = (245, 166, 35, 255)
ACCENT_CYAN = (76, 175, 255, 255)
ACCENT_GREEN = (74, 222, 128, 255)


def font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_backdrop(glow_positions=None):
    base = Image.new("RGBA", (W, H), BG_DARK)
    draw = ImageDraw.Draw(base)

    # Subtle vertical gradient
    for y in range(H):
        t = y / H
        r = int(10 + 9 * t)
        g = int(12 + 11 * t)
        b = int(17 + 15 * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Subtle dot grid
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grid)
    for x in range(40, W, 48):
        for y in range(40, H, 48):
            gdraw.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(255, 255, 255, 14))
    base = Image.alpha_composite(base, grid)

    # Soft ambient radial glows
    if glow_positions:
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gl_draw = ImageDraw.Draw(glow)
        for cx, cy, rad, col in glow_positions:
            gl_draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=140))
        base = Image.alpha_composite(base, glow)

    return base


def draw_pill(draw, x, y, text, fg, bg, border, fnt, pad_x=22, pad_y=10):
    bb = draw.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    pw, ph = tw + pad_x * 2, th + pad_y * 2
    draw.rounded_rectangle([x, y, x + pw, y + ph], radius=ph // 2, fill=bg, outline=border, width=2)
    draw.text((x + pad_x - bb[0], y + pad_y - bb[1]), text, font=fnt, fill=fg)
    return pw, ph


def draw_deck_mockup(canvas, cx, cy, scale=1.0, lang="en"):
    """Draws a sleek Corsair Galleon 100 SD style Stream Deck module centered at (cx, cy)."""
    pad = int(26 * scale)
    key_sz = int(122 * scale)
    gap = int(14 * scale)
    dial_w = int(184 * scale)
    dial_h = int(92 * scale)
    dial_gap = int(26 * scale)
    top_gap = int(26 * scale)

    inner_w = 3 * key_sz + 2 * gap
    inner_h = dial_h + top_gap + 4 * key_sz + 3 * gap
    box_w = inner_w + pad * 2
    box_h = inner_h + pad * 2
    x0 = int(cx - box_w // 2)
    y0 = int(cy - box_h // 2)

    # Drop shadow
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(shadow)
    sdraw.rounded_rectangle(
        [x0 - 6, y0 + 14, x0 + box_w + 6, y0 + box_h + 22],
        radius=int(34 * scale),
        fill=(0, 0, 0, 170),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=24))
    canvas.alpha_composite(shadow)

    draw = ImageDraw.Draw(canvas)
    # Bezel
    draw.rounded_rectangle(
        [x0, y0, x0 + box_w, y0 + box_h],
        radius=int(30 * scale),
        fill=(15, 17, 22, 255),
        outline=(58, 66, 82, 255),
        width=3,
    )

    # Dials centered in inner_w
    dials_total = 2 * dial_w + dial_gap
    dx_start = x0 + pad + (inner_w - dials_total) // 2
    dy = y0 + pad
    dial_l = Image.open(IMGS_DIR / "dials" / "plus_minus_eq@2x.png").convert("RGBA").resize((dial_w, dial_h), Image.Resampling.LANCZOS)
    dial_r = Image.open(IMGS_DIR / "dials" / "mul_div_esc@2x.png").convert("RGBA").resize((dial_w, dial_h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(dial_l, (dx_start, dy))
    canvas.alpha_composite(dial_r, (dx_start + dial_w + dial_gap, dy))

    # 3x4 keys
    dec_name = "decimal_de" if lang == "de" else "decimal"
    ent_name = "enter_hold_profile_de" if lang == "de" else "enter_hold_profile"
    grid = [
        ["num_7", "num_8", "num_9"],
        ["num_4", "num_5", "num_6"],
        ["num_1", "num_2", "num_3"],
        ["num_0", dec_name, ent_name],
    ]
    ky_start = dy + dial_h + top_gap
    kx_start = x0 + pad
    for r, row in enumerate(grid):
        for c, name in enumerate(row):
            kim = Image.open(IMGS_DIR / "keys" / f"{name}@2x.png").convert("RGBA").resize((key_sz, key_sz), Image.Resampling.LANCZOS)
            canvas.alpha_composite(kim, (kx_start + c * (key_sz + gap), ky_start + r * (key_sz + gap)))

    return (x0, y0, x0 + box_w, y0 + box_h)


def draw_header(draw, kicker, title, subtitle):
    f_kick = font(22, bold=True)
    f_title = font(56, bold=True)
    f_sub = font(26, bold=False)
    draw.text((100, 68), kicker.upper(), font=f_kick, fill=ACCENT_CYAN)
    draw.text((100, 102), title, font=f_title, fill=TEXT_MAIN)
    draw.text((100, 174), subtitle, font=f_sub, fill=TEXT_SUB)


def build_thumbnail():
    img = make_backdrop([
        (1420, 480, 380, (76, 175, 255, 55)),
        (1520, 740, 300, (245, 166, 35, 55)),
        (260, 260, 340, (76, 175, 255, 28)),
    ])
    draw = ImageDraw.Draw(img)

    # Left content
    f_badge = font(22, bold=True)
    draw_pill(draw, 100, 140, "FOR CORSAIR GALLEON 100 SD", ACCENT_CYAN, (20, 38, 56, 255), (56, 130, 195, 255), f_badge)

    f_h1 = font(88, bold=True)
    draw.text((100, 215), "Galleon 100 SD", font=f_h1, fill=TEXT_MAIN)
    draw.text((100, 315), "NumBlock", font=f_h1, fill=ACCENT_AMBER)

    f_sub = font(34, bold=False)
    draw.text((100, 445), "Full 3×4 Numpad & Math Rotary Dials", font=f_sub, fill=TEXT_SUB)
    draw.text((100, 495), "for Elgato Stream Deck on Windows", font=f_sub, fill=TEXT_SUB)

    # Feature pills
    f_pill = font(24, bold=True)
    px = 100
    py = 605
    pills = [
        ("Native Win32", ACCENT_AMBER, (44, 34, 20, 255), (140, 98, 32, 255)),
        ("EN / DE", ACCENT_CYAN, (20, 36, 52, 255), (52, 118, 178, 255)),
        ("Bundled Profile", TEXT_MAIN, (28, 33, 44, 255), (72, 82, 102, 255)),
        ("Zero Runtimes", ACCENT_GREEN, (18, 42, 30, 255), (46, 130, 82, 255)),
    ]
    for label, fg, bg, bd in pills:
        pw, _ = draw_pill(draw, px, py, label, fg, bg, bd, f_pill, pad_x=24, pad_y=12)
        px += pw + 16

    # Footer micro-line
    f_foot = font(24, bold=False)
    draw.text((100, 740), "True Numpad Scan Codes  •  Live Dial Opacity  •  3-Way Multi-Function Keys", font=f_foot, fill=TEXT_MUTED)

    # Right deck mockup
    draw_deck_mockup(img, cx=1440, cy=480, scale=1.18, lang="en")

    img.save(OUT_DIR / "thumbnail.png")


def build_gallery_01_layout():
    img = make_backdrop([
        (960, 520, 380, (76, 175, 255, 42)),
        (1100, 780, 260, (245, 166, 35, 45)),
    ])
    draw = ImageDraw.Draw(img)
    draw_header(
        draw,
        "OUT-OF-THE-BOX UNIVERSAL PROFILE",
        "Complete 3×4 Numpad + Dual Math Dials",
        "Installs a ready-to-use NumBlock profile for every Galleon 100 SD with zero manual setup.",
    )

    # Center mockup
    bx0, by0, bx1, by1 = draw_deck_mockup(img, cx=960, cy=582, scale=0.97, lang="en")

    # Callout cards left & right
    f_ct = font(26, bold=True)
    f_cd = font(21, bold=False)

    def callout(x, y, w, h, title, lines, accent, line_to):
        draw.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=CARD_BG, outline=CARD_BORDER, width=2)
        draw.rounded_rectangle([x, y + 18, x + 6, y + h - 18], radius=3, fill=accent)
        draw.text((x + 26, y + 20), title, font=f_ct, fill=accent)
        ly = y + 60
        for ln in lines:
            draw.text((x + 26, ly), ln, font=f_cd, fill=TEXT_SUB)
            ly += 30
        # Connector line
        start_x = x + w if line_to[0] > x else x
        start_y = y + h // 2
        draw.line([(start_x, start_y), line_to], fill=accent, width=3)
        draw.ellipse([line_to[0] - 6, line_to[1] - 6, line_to[0] + 6, line_to[1] + 6], fill=accent)

    callout(100, 270, 480, 150, "Left Dial: + / − & Equals",
            ["Rotate left for +, right for −", "Press dial for = (customizable)"],
            ACCENT_CYAN, (bx0 + 36, by0 + 72))

    callout(100, 500, 480, 150, "True Windows Numpad Keys",
            ["Sends real VK_NUMPAD0–9 scan codes", "Auto-NumLock ensures digits always type"],
            TEXT_MAIN, (bx0 + 20, by0 + 340))

    callout(1340, 270, 480, 150, "Right Dial: × / ÷ & Esc",
            ["Rotate left for ×, right for ÷", "Press dial for Esc to clear input"],
            ACCENT_CYAN, (bx1 - 36, by0 + 72))

    callout(1340, 640, 480, 170, "Enter / Multi-Function Key",
            ["Short press: Numpad Enter", "Long press: Return to previous profile", "Double-click: Optional custom key"],
            ACCENT_AMBER, (bx1 - 30, by1 - 80))

    img.save(OUT_DIR / "gallery_01_layout.png")


def build_gallery_02_dials_opacity():
    img = make_backdrop([
        (500, 560, 340, (76, 175, 255, 45)),
        (1420, 560, 340, (245, 166, 35, 38)),
    ])
    draw = ImageDraw.Draw(img)
    draw_header(
        draw,
        "ROTARY DIAL DISPLAY & CONTROL",
        "Live Background Opacity & Smart Debouncing",
        "Match your wallpaper with a live 0–100% opacity slider and prevent accidental burst inputs.",
    )

    # 3 opacity showcase cards
    fg_l = Image.open(IMGS_DIR / "dials" / "fg_plus_minus_eq@2x.png").convert("RGBA")
    fg_r = Image.open(IMGS_DIR / "dials" / "fg_mul_div_esc@2x.png").convert("RGBA")

    levels = [
        ("0 %  —  Transparent", "Seamless over custom wallpapers", 0),
        ("65 %  —  Smoked Glass", "Default balanced readability", 65),
        ("100 %  —  Solid Panel", "Maximum contrast in any lighting", 100),
    ]

    card_w, card_h = 540, 460
    start_x = 100
    gap = 50
    cy = 270

    f_ct = font(30, bold=True)
    f_cd = font(22, bold=False)

    for i, (title, desc, op) in enumerate(levels):
        x = start_x + i * (card_w + gap)
        draw.rounded_rectangle([x, cy, x + card_w, cy + card_h], radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)

        # Simulated sleek dark gaming wallpaper strip behind dial
        wp_x, wp_y, wp_w, wp_h = x + 35, cy + 35, card_w - 70, 230
        wp = Image.new("RGBA", (wp_w, wp_h), (18, 28, 48, 255))
        wdraw = ImageDraw.Draw(wp)
        for yy in range(wp_h):
            t = yy / wp_h
            wdraw.line([(0, yy), (wp_w, yy)], fill=(int(22 + 34 * t), int(46 + 18 * t), int(92 - 26 * t), 255))
        # Subtle diagonal accent via proper alpha compositing
        accent_layer = Image.new("RGBA", (wp_w, wp_h), (0, 0, 0, 0))
        ImageDraw.Draw(accent_layer).polygon([(0, wp_h), (wp_w, 0), (wp_w, wp_h)], fill=(245, 166, 35, 38))
        wp = Image.alpha_composite(wp, accent_layer)

        # Render dial with requested opacity
        dial_w, dial_h = 380, 190
        dial = Image.new("RGBA", (dial_w, dial_h), (0, 0, 0, 0))
        ddraw = ImageDraw.Draw(dial)
        if op > 0:
            fill_a = round(op * 2.55)
            bord_a = round(min(255, op * 1.6 + 35))
            ddraw.rounded_rectangle([8, 8, dial_w - 8, dial_h - 8], radius=24, fill=(22, 24, 30, fill_a), outline=(110, 120, 140, bord_a), width=3)
        fg_use = fg_l if i != 1 else fg_r
        dial.alpha_composite(fg_use.resize((dial_w, dial_h), Image.Resampling.LANCZOS))
        wp.alpha_composite(dial, ((wp_w - dial_w) // 2, (wp_h - dial_h) // 2))

        # Paste rounded preview
        mask = Image.new("L", (wp_w, wp_h), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, wp_w, wp_h], radius=16, fill=255)
        img.paste(wp, (wp_x, wp_y), mask)

        # Slider bar graphic
        sx, sy, sw = x + 40, cy + 305, card_w - 80
        draw.rounded_rectangle([sx, sy, sx + sw, sy + 10], radius=5, fill=(48, 54, 68, 255))
        fill_w = int(sw * (op / 100.0))
        if fill_w > 0:
            draw.rounded_rectangle([sx, sy, sx + fill_w, sy + 10], radius=5, fill=ACCENT_CYAN)
        kx = sx + fill_w
        draw.ellipse([kx - 11, sy - 6, kx + 11, sy + 16], fill=TEXT_MAIN, outline=ACCENT_CYAN, width=3)

        draw.text((x + 36, cy + 345), title, font=f_ct, fill=TEXT_MAIN)
        draw.text((x + 36, cy + 392), desc, font=f_cd, fill=TEXT_SUB)

    # Bottom info banner
    draw.rounded_rectangle([100, 770, 1820, 885], radius=20, fill=CARD_BG, outline=CARD_BORDER, width=2)
    f_b = font(26, bold=True)
    f_bs = font(22, bold=False)
    draw.text((140, 796), "Smart Debounce (180 ms default)", font=f_b, fill=ACCENT_AMBER)
    draw.text((140, 836), "Prevents accidental '+++' bursts on fast turns — adjustable down to 0 ms for per-detent input. Presets: +/−, ×/÷, or Custom.", font=f_bs, fill=TEXT_SUB)

    img.save(OUT_DIR / "gallery_02_dials_opacity.png")


def build_gallery_03_multifunction():
    img = make_backdrop([
        (380, 520, 320, (245, 166, 35, 42)),
        (1460, 520, 320, (76, 175, 255, 42)),
    ])
    draw = ImageDraw.Draw(img)
    draw_header(
        draw,
        "3-WAY MULTI-FUNCTION & PROFILE FLOW",
        "One Key, Three Actions — Seamless Profile Switching",
        "Every key supports short press, double-click, and long press with optional auto-repeat.",
    )

    # 3 action cards across the middle
    cards = [
        ("01", "SHORT PRESS", "Instant Numpad Input", "Fires immediately on press when no hold/double-click is set — zero latency for fast typing.", ACCENT_CYAN, "enter"),
        ("02", "DOUBLE-CLICK", "Optional Second Action", "Assign Backspace, Esc, Delete, Equals, or Tab to a quick double-tap (adjustable timing).", TEXT_MAIN, "backspace"),
        ("03", "LONG PRESS", "Hold to Switch or Repeat", "Hold Enter to jump back to your previous profile, or hold Backspace with smooth auto-repeat.", ACCENT_AMBER, "enter_hold_profile"),
    ]

    cw, ch = 540, 440
    gap = 50
    sy = 270
    f_num = font(24, bold=True)
    f_tag = font(22, bold=True)
    f_h = font(32, bold=True)
    f_p = font(22, bold=False)

    for i, (num, tag, heading, desc, accent, icon_name) in enumerate(cards):
        x = 100 + i * (cw + gap)
        draw.rounded_rectangle([x, sy, x + cw, sy + ch], radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
        draw_pill(draw, x + 36, sy + 34, f"{num}  •  {tag}", accent, (16, 20, 28, 255), accent, f_tag, pad_x=18, pad_y=8)

        kim = Image.open(IMGS_DIR / "keys" / f"{icon_name}@2x.png").convert("RGBA").resize((132, 132), Image.Resampling.LANCZOS)
        img.alpha_composite(kim, (x + cw - 168, sy + 34))

        draw.text((x + 36, sy + 200), heading, font=f_h, fill=TEXT_MAIN)

        # Simple word wrap
        words = desc.split()
        lines, cur = [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if draw.textbbox((0, 0), test, font=f_p)[2] > cw - 72:
                lines.append(cur)
                cur = w
            else:
                cur = test
        if cur:
            lines.append(cur)
        ly = sy + 256
        for ln in lines:
            draw.text((x + 36, ly), ln, font=f_p, fill=TEXT_SUB)
            ly += 34

    # Bottom workflow strip
    draw.rounded_rectangle([100, 755, 1820, 885], radius=20, fill=CARD_BG, outline=CARD_BORDER, width=2)
    f_w = font(26, bold=True)
    f_ws = font(22, bold=False)
    picon = Image.open(IMGS_DIR / "pluginIcon.png").convert("RGBA").resize((76, 76), Image.Resampling.LANCZOS)
    img.alpha_composite(picon, (132, 782))
    draw.text((232, 786), "1-Click Jump In, Hold Enter to Return", font=f_w, fill=TEXT_MAIN)
    draw.text((232, 826), "Place the \"Open NumBlock\" action on your home page — hold Enter inside NumBlock to snap right back.", font=f_ws, fill=TEXT_SUB)

    img.save(OUT_DIR / "gallery_03_multifunction.png")


def build_gallery_04_multilang_native():
    img = make_backdrop([
        (520, 560, 340, (76, 175, 255, 42)),
        (1400, 560, 340, (74, 222, 128, 36)),
    ])
    draw = ImageDraw.Draw(img)
    draw_header(
        draw,
        "BILINGUAL & LIGHTWEIGHT ARCHITECTURE",
        "Auto-Detected EN / DE Localization & Native Win32",
        "Automatically matches your Stream Deck language with localized UI & key icons — zero external dependencies.",
    )

    # Left card: English vs German icon comparison
    lx, ly, lw, lh = 100, 270, 840, 595
    draw.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)

    f_ct = font(30, bold=True)
    f_sub = font(22, bold=False)
    f_lbl = font(24, bold=True)
    draw.text((lx + 40, ly + 36), "Automatic Language Detection", font=f_ct, fill=TEXT_MAIN)
    draw.text((lx + 40, ly + 80), "Actions, Property Inspector & key icons adapt to Stream Deck's language.", font=f_sub, fill=TEXT_SUB)

    # EN row
    draw.rounded_rectangle([lx + 40, ly + 145, lx + lw - 40, ly + 335], radius=18, fill=(16, 19, 26, 255), outline=(50, 58, 74, 255), width=2)
    draw_pill(draw, lx + 68, ly + 172, "ENGLISH (DEFAULT)", ACCENT_CYAN, (20, 38, 56, 255), ACCENT_CYAN, font(20, bold=True), pad_x=16, pad_y=7)
    draw.text((lx + 68, ly + 230), "Decimal Point (.)", font=f_lbl, fill=TEXT_MAIN)
    draw.text((lx + 68, ly + 266), "HOLD: PROFILE", font=f_sub, fill=TEXT_SUB)
    img.alpha_composite(Image.open(IMGS_DIR / "keys" / "decimal@2x.png").convert("RGBA").resize((136, 136), Image.Resampling.LANCZOS), (lx + lw - 350, ly + 172))
    img.alpha_composite(Image.open(IMGS_DIR / "keys" / "enter_hold_profile@2x.png").convert("RGBA").resize((136, 136), Image.Resampling.LANCZOS), (lx + lw - 196, ly + 172))

    # DE row
    draw.rounded_rectangle([lx + 40, ly + 365, lx + lw - 40, ly + 555], radius=18, fill=(16, 19, 26, 255), outline=(50, 58, 74, 255), width=2)
    draw_pill(draw, lx + 68, ly + 392, "DEUTSCH (GERMAN)", ACCENT_AMBER, (44, 34, 20, 255), ACCENT_AMBER, font(20, bold=True), pad_x=16, pad_y=7)
    draw.text((lx + 68, ly + 450), "Numpad Komma (,)", font=f_lbl, fill=TEXT_MAIN)
    draw.text((lx + 68, ly + 486), "HOLD: PROFIL", font=f_sub, fill=TEXT_SUB)
    img.alpha_composite(Image.open(IMGS_DIR / "keys" / "decimal_de@2x.png").convert("RGBA").resize((136, 136), Image.Resampling.LANCZOS), (lx + lw - 350, ly + 392))
    img.alpha_composite(Image.open(IMGS_DIR / "keys" / "enter_hold_profile_de@2x.png").convert("RGBA").resize((136, 136), Image.Resampling.LANCZOS), (lx + lw - 196, ly + 392))

    # Right card: Native specs
    rx, ry, rw, rh = 980, 270, 840, 595
    draw.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=24, fill=CARD_BG, outline=CARD_BORDER, width=2)
    draw.text((rx + 40, ry + 36), "Built for Speed & Privacy", font=f_ct, fill=TEXT_MAIN)
    draw.text((rx + 40, ry + 80), "Pure local Windows executable — nothing extra to install.", font=f_sub, fill=TEXT_SUB)

    specs = [
        ("Tiny Native Binary (~24 KB)", "Compiled C# executable using built-in Windows .NET Framework 4.x.", ACCENT_GREEN),
        ("100% Offline & Private", "Only connects to Stream Deck's local WebSocket (127.0.0.1). No telemetry.", ACCENT_CYAN),
        ("True Win32 SendInput", "Real hardware numpad scan codes work in Excel, games, banking & calculators.", ACCENT_AMBER),
        ("Free & Open Source (MIT)", "Full source code & build scripts available on GitHub.", TEXT_MAIN),
    ]
    sy_item = ry + 150
    for stitle, sdesc, scol in specs:
        draw.rounded_rectangle([rx + 40, sy_item, rx + rw - 40, sy_item + 94], radius=14, fill=(16, 19, 26, 255), outline=(44, 52, 66, 255), width=1)
        draw.ellipse([rx + 64, sy_item + 35, rx + 82, sy_item + 53], fill=scol)
        draw.text((rx + 104, sy_item + 16), stitle, font=font(24, bold=True), fill=TEXT_MAIN)
        draw.text((rx + 104, sy_item + 50), sdesc, font=font(20, bold=False), fill=TEXT_SUB)
        sy_item += 108

    img.save(OUT_DIR / "gallery_04_multilang_native.png")


build_thumbnail()
build_gallery_01_layout()
build_gallery_02_dials_opacity()
build_gallery_03_multifunction()
build_gallery_04_multilang_native()
print("Generated Marketplace thumbnail + 4 gallery images in:", OUT_DIR)
