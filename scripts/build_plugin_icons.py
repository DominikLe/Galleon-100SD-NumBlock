import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = str(REPO_ROOT / "de.galleon.numblock.sdPlugin")
IMGS_DIR = os.path.join(PLUGIN_DIR, "imgs")
KEYS_DIR = os.path.join(IMGS_DIR, "keys")
DIALS_DIR = os.path.join(IMGS_DIR, "dials")
os.makedirs(KEYS_DIR, exist_ok=True)
os.makedirs(DIALS_DIR, exist_ok=True)

SCALE = 4
SIZE = 144 * SCALE

BG_OUTER = (14, 15, 18, 255)
KEY_TOP = (28, 30, 36, 255)
KEY_BORDER = (52, 56, 66, 255)
TEXT_MAIN = (242, 244, 248, 255)
TEXT_SUB = (145, 152, 168, 255)
ACCENT_ENTER = (245, 166, 35, 255)
ACCENT_ENTER_BG = (42, 34, 22, 255)
ACCENT_ENTER_BORDER = (160, 110, 30, 255)
ACCENT_DIAL = (76, 175, 255, 255)


def load_font(size, bold=True):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_key_base(bg=KEY_TOP, border=KEY_BORDER):
    img = Image.new("RGBA", (SIZE, SIZE), BG_OUTER)
    draw = ImageDraw.Draw(img)
    pad = 10 * SCALE
    radius = 22 * SCALE
    draw.rounded_rectangle(
        [pad, pad, SIZE - pad, SIZE - pad],
        radius=radius,
        fill=bg,
        outline=border,
        width=2 * SCALE,
    )
    return img, draw


def draw_centered_text(draw, text, font, y_offset=0, color=TEXT_MAIN):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (SIZE - tw) / 2 - bbox[0]
    y = (SIZE - th) / 2 - bbox[1] + y_offset
    draw.text((x, y), text, font=font, fill=color)


def save_key_pair(img, base_path):
    img.resize((72, 72), Image.Resampling.LANCZOS).save(base_path + ".png")
    img.resize((144, 144), Image.Resampling.LANCZOS).save(base_path + "@2x.png")


def make_text_key(label, name, font_size=74, y_offset=-2, color=TEXT_MAIN, homing_bar=False, bg=KEY_TOP, border=KEY_BORDER):
    img, draw = draw_key_base(bg=bg, border=border)
    font = load_font(font_size * SCALE, bold=True)
    draw_centered_text(draw, label, font, y_offset=y_offset * SCALE, color=color)
    if homing_bar:
        bar_w = 34 * SCALE
        bar_h = 4 * SCALE
        bx0 = (SIZE - bar_w) / 2
        by0 = SIZE - 28 * SCALE
        draw.rounded_rectangle([bx0, by0, bx0 + bar_w, by0 + bar_h], radius=2 * SCALE, fill=ACCENT_ENTER)
    save_key_pair(img, os.path.join(KEYS_DIR, name))


def make_enter_key(name="enter_hold_back", mode="back", hold_label="HOLD: PROFILE"):
    img, draw = draw_key_base(bg=ACCENT_ENTER_BG, border=ACCENT_ENTER_BORDER)
    show_hold = mode in ("back", "profile")
    cx, cy = SIZE // 2, int(SIZE * (0.42 if show_hold else 0.50))
    w = 34 * SCALE
    h = 20 * SCALE
    lw = 6 * SCALE
    draw.line([(cx + w // 2, cy - h // 2), (cx + w // 2, cy + h // 2)], fill=ACCENT_ENTER, width=lw)
    draw.line([(cx + w // 2, cy + h // 2), (cx - w // 2 + 4 * SCALE, cy + h // 2)], fill=ACCENT_ENTER, width=lw)
    ax = cx - w // 2
    ay = cy + h // 2
    ah = 11 * SCALE
    draw.polygon([(ax - 2 * SCALE, ay), (ax + ah, ay - ah), (ax + ah, ay + ah)], fill=ACCENT_ENTER)

    if mode == "back":
        sub_color = (210, 165, 95, 255)
        sub_font = load_font(15 * SCALE, bold=True)
        label = "HOLD"
        bb = draw.textbbox((0, 0), label, font=sub_font)
        lw_t = bb[2] - bb[0]
        lh_t = bb[3] - bb[1]
        icon_w = 22 * SCALE
        icon_h = 14 * SCALE
        gap = 7 * SCALE
        total_w = lw_t + gap + icon_w
        start_x = (SIZE - total_w) / 2
        cy_sub = int(SIZE * 0.77)

        draw.text((start_x - bb[0], cy_sub - lh_t / 2 - bb[1]), label, font=sub_font, fill=sub_color)

        bx = start_x + lw_t + gap
        by = cy_sub - icon_h / 2
        pts = [
            (bx, cy_sub),
            (bx + 6 * SCALE, by),
            (bx + icon_w, by),
            (bx + icon_w, by + icon_h),
            (bx + 6 * SCALE, by + icon_h),
        ]
        draw.polygon(pts, outline=sub_color, width=2 * SCALE)
        xc = bx + 6 * SCALE + (icon_w - 6 * SCALE) / 2
        xr = 3 * SCALE
        draw.line([(xc - xr, cy_sub - xr), (xc + xr, cy_sub + xr)], fill=sub_color, width=2 * SCALE)
        draw.line([(xc - xr, cy_sub + xr), (xc + xr, cy_sub - xr)], fill=sub_color, width=2 * SCALE)
    elif mode == "profile":
        sub_color = (210, 165, 95, 255)
        sub_font = load_font(14 * SCALE, bold=True)
        draw_centered_text(draw, hold_label, sub_font, y_offset=38 * SCALE, color=sub_color)

    save_key_pair(img, os.path.join(KEYS_DIR, name))


def make_backspace_key():
    img, draw = draw_key_base()
    cx, cy = SIZE // 2, SIZE // 2
    iw, ih = 58 * SCALE, 38 * SCALE
    bx, by = cx - iw // 2, cy - ih // 2
    pts = [
        (bx, cy),
        (bx + 16 * SCALE, by),
        (bx + iw, by),
        (bx + iw, by + ih),
        (bx + 16 * SCALE, by + ih),
    ]
    draw.polygon(pts, outline=TEXT_MAIN, width=4 * SCALE)
    xc = bx + 16 * SCALE + (iw - 16 * SCALE) / 2
    xr = 8 * SCALE
    draw.line([(xc - xr, cy - xr), (xc + xr, cy + xr)], fill=TEXT_MAIN, width=4 * SCALE)
    draw.line([(xc - xr, cy + xr), (xc + xr, cy - xr)], fill=TEXT_MAIN, width=4 * SCALE)
    save_key_pair(img, os.path.join(KEYS_DIR, "backspace"))


def make_dial_strip(left_sym, right_sym, press_label, name):
    W, H = 200 * SCALE, 100 * SCALE
    img = Image.new("RGBA", (W, H), BG_OUTER)
    draw = ImageDraw.Draw(img)
    pad = 5 * SCALE
    draw.rounded_rectangle(
        [pad, pad, W - pad, H - pad],
        radius=14 * SCALE,
        fill=KEY_TOP,
        outline=KEY_BORDER,
        width=2 * SCALE,
    )

    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fdraw = ImageDraw.Draw(fg)

    for d in (draw, fdraw):
        d.line([(W // 2, 16 * SCALE), (W // 2, 62 * SCALE)], fill=(180, 190, 210, 160), width=2 * SCALE)

        sym_font = load_font(44 * SCALE, bold=True)
        bb_l = d.textbbox((0, 0), left_sym, font=sym_font)
        lw, lh = bb_l[2] - bb_l[0], bb_l[3] - bb_l[1]
        d.text((W * 0.25 - lw / 2 - bb_l[0], H * 0.37 - lh / 2 - bb_l[1]), left_sym, font=sym_font, fill=ACCENT_DIAL)

        bb_r = d.textbbox((0, 0), right_sym, font=sym_font)
        rw, rh = bb_r[2] - bb_r[0], bb_r[3] - bb_r[1]
        d.text((W * 0.75 - rw / 2 - bb_r[0], H * 0.37 - rh / 2 - bb_r[1]), right_sym, font=sym_font, fill=TEXT_MAIN)

        if press_label:
            sub_font = load_font(15 * SCALE, bold=True)
            bb_s = d.textbbox((0, 0), press_label, font=sub_font)
            sw, sh = bb_s[2] - bb_s[0], bb_s[3] - bb_s[1]
            d.text((W / 2 - sw / 2 - bb_s[0], H * 0.80 - sh / 2 - bb_s[1]), press_label, font=sub_font, fill=(215, 222, 235, 235))

    img.resize((200, 100), Image.Resampling.LANCZOS).save(os.path.join(DIALS_DIR, name + ".png"))
    img.resize((400, 200), Image.Resampling.LANCZOS).save(os.path.join(DIALS_DIR, name + "@2x.png"))
    fg.resize((400, 200), Image.Resampling.LANCZOS).save(os.path.join(DIALS_DIR, "fg_" + name + "@2x.png"))


def make_plugin_and_category_icons():
    S = 512
    img = Image.new("RGBA", (S, S), (18, 20, 25, 255))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([24, 24, S - 24, S - 24], radius=72, fill=(28, 30, 38, 255), outline=(65, 72, 86, 255), width=8)
    cell = 92
    gap = 26
    total = 3 * cell + 2 * gap
    start = (S - total) // 2
    for r in range(3):
        for c in range(3):
            x0 = start + c * (cell + gap)
            y0 = start + r * (cell + gap)
            fill = ACCENT_ENTER if (r == 2 and c == 2) else (230, 234, 242, 255)
            draw.rounded_rectangle([x0, y0, x0 + cell, y0 + cell], radius=18, fill=fill)
    img.resize((256, 256), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "pluginIcon.png"))
    img.save(os.path.join(IMGS_DIR, "pluginIcon@2x.png"))

    C = 112
    cat = Image.new("RGBA", (C, C), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cat)
    cc = 22
    cg = 8
    ct = 3 * cc + 2 * cg
    cs = (C - ct) // 2
    for r in range(3):
        for c in range(3):
            x0 = cs + c * (cc + cg)
            y0 = cs + r * (cc + cg)
            cd.rounded_rectangle([x0, y0, x0 + cc, y0 + cc], radius=5, fill=(235, 235, 235, 255))
    cat.resize((28, 28), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "categoryIcon.png"))
    cat.resize((56, 56), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "categoryIcon@2x.png"))

    D = 80
    di = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    dd = ImageDraw.Draw(di)
    dd.ellipse([10, 10, D - 10, D - 10], outline=(235, 235, 235, 255), width=7)
    dd.line([(D // 2, 16), (D // 2, D // 2 - 4)], fill=(235, 235, 235, 255), width=7)
    di.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionDial.png"))
    di.resize((40, 40), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionDial@2x.png"))

    cat.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionKey.png"))
    cat.resize((40, 40), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionKey@2x.png"))

    E = 80
    ei = Image.new("RGBA", (E, E), (0, 0, 0, 0))
    ed = ImageDraw.Draw(ei)
    ed.line([(62, 22), (62, 50)], fill=(245, 166, 35, 255), width=8)
    ed.line([(62, 50), (22, 50)], fill=(245, 166, 35, 255), width=8)
    ed.polygon([(14, 50), (30, 36), (30, 64)], fill=(245, 166, 35, 255))
    ei.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionEnter.png"))
    ei.resize((40, 40), Image.Resampling.LANCZOS).save(os.path.join(IMGS_DIR, "actionEnter@2x.png"))


for d in range(10):
    make_text_key(str(d), f"num_{d}", font_size=74, y_offset=(-4 if d == 5 else -2), homing_bar=(d == 5))

make_text_key(".", "decimal", font_size=86, y_offset=14)
make_text_key(",", "decimal_de", font_size=86, y_offset=14)
make_enter_key("enter_hold_back", mode="back")
make_enter_key("enter_hold_profile", mode="profile", hold_label="HOLD: PROFILE")
make_enter_key("enter_hold_profile_de", mode="profile", hold_label="HOLD: PROFIL")
make_enter_key("enter", mode="plain")
make_backspace_key()
make_text_key("+", "add", font_size=78, y_offset=-4, color=ACCENT_DIAL)
make_text_key("−", "subtract", font_size=78, y_offset=-4, color=ACCENT_DIAL)
make_text_key("×", "multiply", font_size=78, y_offset=-4, color=ACCENT_DIAL)
make_text_key("÷", "divide", font_size=78, y_offset=-4, color=ACCENT_DIAL)
make_text_key("=", "equals", font_size=78, y_offset=-4, color=ACCENT_ENTER)
make_text_key("ESC", "esc", font_size=38, y_offset=0, color=TEXT_SUB)
make_text_key("TAB", "tab", font_size=38, y_offset=0, color=TEXT_SUB)
make_text_key("DEL", "delete", font_size=38, y_offset=0, color=TEXT_SUB)
make_text_key("NUM", "numlock", font_size=36, y_offset=0, color=ACCENT_DIAL)

make_dial_strip("+", "−", "PRESS: =", "plus_minus_eq")
make_dial_strip("+", "−", "PRESS: ESC", "plus_minus_esc")
make_dial_strip("+", "−", "PRESS: ⌫", "plus_minus_back")
make_dial_strip("+", "−", "", "plus_minus")
make_dial_strip("×", "÷", "PRESS: ESC", "mul_div_esc")
make_dial_strip("×", "÷", "PRESS: =", "mul_div_eq")
make_dial_strip("×", "÷", "PRESS: ⌫", "mul_div_back")
make_dial_strip("×", "÷", "", "mul_div")

make_plugin_and_category_icons()
print("All plugin icons generated successfully!")
