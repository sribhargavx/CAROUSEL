"""Soul Vision Studios — luxury ad design engine (Pillow, 2x supersampled)."""
import os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FONTS = "/home/user/CAROUSEL/svs/fonts"
PHOTOS = "/home/user/CAROUSEL/svs/batch1/assets/photos"

# ---------- palettes ----------
NOIR_TOP, NOIR_BOT = (13, 11, 8), (26, 21, 15)
CHAM_TOP, CHAM_BOT = (247, 240, 222), (232, 215, 180)
IVORY = (247, 241, 228)
INK = (30, 24, 16)
INK_SOFT = (74, 60, 42)
GOLD = (201, 162, 75)
GOLD_LT = (233, 206, 143)
GOLD_DK = (150, 117, 52)
BROWN = (58, 46, 32)

GOLD_STOPS = [
    (0.00, (253, 245, 216)), (0.22, (238, 212, 150)), (0.42, (203, 165, 80)),
    (0.56, (166, 128, 56)), (0.72, (216, 182, 114)), (0.88, (242, 227, 180)),
    (1.00, (252, 244, 214)),
]

_photo_cache = {}
_font_cache = {}


def F(weight=400, style="normal", size=40):
    key = (weight, style, size)
    if key not in _font_cache:
        name = f"{ {'playfair':'playfair-display','cormorant':'cormorant-garamond','montserrat':'montserrat','marcellus':'marcellus'} }"
        fam = weight[0] if isinstance(weight, tuple) else None
        # weight passed as (family, w)
        family, w = weight if isinstance(weight, tuple) else ("montserrat", 400)
        fname = {
            "playfair": "playfair-display", "cormorant": "cormorant-garamond",
            "montserrat": "montserrat", "marcellus": "marcellus",
        }[family]
        path = os.path.join(FONTS, f"{fname}-latin-{w}-{style}.ttf")
        if not os.path.exists(path):
            path = os.path.join(FONTS, f"{fname}-latin-{400 if style=='normal' else 400}-{style}.ttf")
        _font_cache[key] = ImageFont.truetype(path, size)
    return _font_cache[key]


def _lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def ramp_color(t, stops=GOLD_STOPS):
    t = max(0.0, min(1.0, t))
    for i in range(len(stops) - 1):
        p0, c0 = stops[i]; p1, c1 = stops[i + 1]
        if t <= p1:
            return _lerp(c0, c1, (t - p0) / (p1 - p0) if p1 > p0 else 0)
    return stops[-1][1]


def gold_image(w, h, angle="v"):
    """Metallic gold gradient image (RGB)."""
    w, h = max(int(w), 1), max(int(h), 1)
    if angle == "v":
        t = np.linspace(0, 1, h)[:, None].repeat(w, axis=1)
    elif angle == "h":
        t = np.linspace(0, 1, w)[None, :].repeat(h, axis=0)
    else:  # diagonal
        xx = np.linspace(0, 1, w)[None, :].repeat(h, axis=0)
        yy = np.linspace(0, 1, h)[:, None].repeat(w, axis=1)
        t = (xx * 0.35 + yy * 0.65)
    lut = np.array([ramp_color(i / 255) for i in range(256)], dtype=np.uint8)
    idx = (t * 255).astype(np.uint8)
    return Image.fromarray(lut[idx], "RGB")


# ---------- text ----------
def text_layer(text, font, fill, tracking=0.0, gradient=False, grad_angle="v", line_gap=1.06):
    """Render text (single or multi-line via \n) to a tight RGBA layer.
    fill: rgb tuple / 'gold' / ('gold', angle). tracking in px (logical, applied by caller ss)."""
    lines = text.split("\n")
    tmp = Image.new("RGBA", (10, 10))
    d = ImageDraw.Draw(tmp)
    asc, desc = font.getmetrics()
    line_h = int((asc + desc) * line_gap)
    widths = []
    for ln in lines:
        if tracking:
            w = sum(d.textlength(ch, font=font) for ch in ln) + tracking * max(len(ln) - 1, 0)
        else:
            w = d.textlength(ln, font=font)
        widths.append(int(w) + 4)
    W = max(widths) + 8
    H = line_h * len(lines) + 8 + desc
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(layer)
    for i, ln in enumerate(lines):
        baseline = 4 + asc + i * line_h
        lw = widths[i]
        x = 4 + (W - 8 - lw) // 2
        if tracking:
            cx = float(x)
            for ch in ln:
                dr.text((cx, baseline), ch, font=font, fill=(255, 255, 255, 255), anchor="ls")
                cx += d.textlength(ch, font=font) + tracking
        else:
            dr.text((x, baseline), ln, font=font, fill=(255, 255, 255, 255), anchor="ls")
    bbox = layer.getbbox()
    if bbox:
        layer = layer.crop(bbox)
    # colorize
    alpha = layer.getchannel("A")
    if gradient:
        ang = grad_angle
        col = gold_image(layer.width, layer.height, ang).convert("RGBA")
        col.putalpha(alpha)
        return col
    else:
        col = tuple(fill)
        if len(col) == 4:
            solid = Image.new("RGBA", layer.size, col)
            a = alpha.point(lambda v, c=col[3]: v * c // 255)
            solid.putalpha(a)
        else:
            solid = Image.new("RGBA", layer.size, col + (255,))
            solid.putalpha(alpha)
        return solid


def paste_center(img, layer, cx, cy, ss):
    x = int(cx * ss - layer.width / 2)
    y = int(cy * ss - layer.height / 2)
    img.paste(layer, (x, y), layer)


def paste(img, layer, x, y, ss):
    img.paste(layer, (int(x * ss), int(y * ss)), layer)


def measure(text, font, tracking=0.0):
    d = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    lines = text.split("\n")
    out = []
    for ln in lines:
        if tracking:
            w = sum(d.textlength(ch, font=font) for ch in ln) + tracking * max(len(ln) - 1, 0)
        else:
            w = d.textlength(ln, font=font)
        out.append(w)
    return out, max(out) if out else 0


# ---------- shapes ----------
def rr(draw, box, r, fill=None, outline=None, width=1, ss=1):
    x0, y0, x1, y1 = [int(v * ss) for v in box]
    draw.rounded_rectangle([x0, y0, x1, y1], radius=int(r * ss), fill=fill, outline=outline, width=max(int(width * ss), 1))


def diamond(draw, cx, cy, size, fill, ss=1):
    s = size * ss / 2
    cx, cy = cx * ss, cy * ss
    draw.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill=fill)


def arrow_right(draw, x, y, length, color, thick=3, ss=1):
    """Vector → so we never depend on glyph coverage."""
    x, y, L, t = x * ss, y * ss, length * ss, thick * ss
    draw.line([(x, y), (x + L, y)], fill=color, width=max(int(t), 1))
    h = L * 0.42
    draw.line([(x + L - h, y - h * 0.62), (x + L, y)], fill=color, width=max(int(t), 1))
    draw.line([(x + L - h, y + h * 0.62), (x + L, y)], fill=color, width=max(int(t), 1))


def swipe_hint(img, cx, cy, ss, color=GOLD_LT, label="SWIPE", size=22):
    font = F(("montserrat", 700), "normal", int(size * ss))
    layer = text_layer(label, font, color, tracking=5 * ss)
    w_total = layer.width + 12 * ss + 18 * ss
    x0 = cx * ss - w_total / 2
    y0 = cy * ss - layer.height / 2
    img.paste(layer, (int(x0), int(y0)), layer)
    d = ImageDraw.Draw(img)
    arrow_right(d, x0 / ss + layer.width / ss + 10, cy, 16, color + (255,), thick=2.4, ss=ss)


# ---------- backgrounds ----------
def bg_noir(w, h, ss, glow=True):
    top = np.array(NOIR_TOP, float); bot = np.array(NOIR_BOT, float)
    t = np.linspace(0, 1, h)[:, None]
    arr = top[None, None, :] * (1 - t[..., None]) + bot[None, None, :] * t[..., None]
    arr = np.repeat(arr, w, axis=1)
    if glow:
        yy, xx = np.mgrid[0:h, 0:w]
        cx, cy = w * 0.5, h * 0.78
        r = np.sqrt(((xx - cx) / (w * 0.75)) ** 2 + ((yy - cy) / (h * 0.55)) ** 2)
        g = np.clip(1 - r, 0, 1) ** 2 * 26
        arr[..., 0] += g * 1.15; arr[..., 1] += g * 0.85; arr[..., 2] += g * 0.45
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def bg_champagne(w, h, ss):
    top = np.array(CHAM_TOP, float); bot = np.array(CHAM_BOT, float)
    t = np.linspace(0, 1, h)[:, None]
    arr = top[None, None, :] * (1 - t[..., None]) + bot[None, None, :] * t[..., None]
    arr = np.repeat(arr, w, axis=1)
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w * 0.8)) ** 2 + ((yy - h / 2) / (h * 0.75)) ** 2)
    shade = (np.clip(r - 0.55, 0, 1) * 40)[..., None]
    arr = arr - shade
    # subtle warm center lift
    r2 = np.sqrt(((xx - w / 2) / (w * 0.5)) ** 2 + ((yy - h * 0.42) / (h * 0.4)) ** 2)
    lift = (np.clip(1 - r2, 0, 1) ** 2 * 10)[..., None]
    arr = arr + lift
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def lin_scrim(size, ss, top_a=0.0, mid_a=0.0, bot_a=0.75, color=(8, 6, 4)):
    w, h = size
    ys = np.linspace(0, 1, h)
    alphas = np.interp(ys, [0, 0.45, 1], [top_a, mid_a, bot_a])
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    arr[..., 3] = (alphas[:, None] * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def top_scrim(size, ss, a=0.66, h_frac=0.34, color=(8, 6, 4)):
    w, h = size
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = color
    hh = int(h * h_frac)
    al = np.interp(np.arange(hh), [0, hh], [a, 0])
    arr[:hh, :, 3] = (al[:, None] * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


# ---------- photos ----------
def get_photo(name):
    if name not in _photo_cache:
        _photo_cache[name] = Image.open(os.path.join(PHOTOS, name)).convert("RGB")
    return _photo_cache[name]


def cover(img, w, h, focus=(0.5, 0.5), zoom=1.0):
    w, h = int(w), int(h)
    scale = max(w / img.width, h / img.height) * max(zoom, 1.0)
    rw, rh = int(math.ceil(img.width * scale)), int(math.ceil(img.height * scale))
    im = img.resize((rw, rh), Image.LANCZOS)
    fx, fy = focus
    x = int((rw - w) * fx); y = int((rh - h) * fy)
    x = max(0, min(x, rw - w)); y = max(0, min(y, rh - h))
    return im.crop((x, y, x + w, y + h))


def rounded_photo(photo_name, w, h, ss, focus=(0.5, 0.5), radius=18, border=True,
                  border_alpha=140, grayscale=False, warm=0.0, zoom=1.0):
    """Returns RGBA layer at 2x resolution."""
    W, H = int(w * ss), int(h * ss)
    src = cover(get_photo(photo_name), W, H, focus, zoom=zoom)
    if grayscale:
        src = ImageOps.grayscale(src).convert("RGB")
        # warm duotone-ish lift
        a = np.asarray(src).astype(np.float32)
        a[..., 0] = np.clip(a[..., 0] * 1.04 + 6, 0, 255)
        a[..., 2] = np.clip(a[..., 2] * 0.97, 0, 255)
        src = Image.fromarray(a.astype(np.uint8))
    elif warm:
        a = np.asarray(src).astype(np.float32)
        a[..., 0] = np.clip(a[..., 0] * (1 + warm * 0.10) + warm * 5, 0, 255)
        a[..., 2] = np.clip(a[..., 2] * (1 - warm * 0.06), 0, 255)
        src = Image.fromarray(a.astype(np.uint8))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, W - 1, H - 1], radius=int(radius * ss), fill=255)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(src, (0, 0), mask)
    if border:
        bd = ImageDraw.Draw(out)
        bd.rounded_rectangle([ss, ss, W - 1 - ss, H - 1 - ss], radius=int(radius * ss),
                             outline=GOLD_LT + (border_alpha,), width=max(int(1.5 * ss), 1))
    return out


def fullbleed(photo_name, w, h, ss, focus=(0.5, 0.5), grayscale=False, warm=0.0, zoom=1.0):
    W, H = int(w * ss), int(h * ss)
    src = cover(get_photo(photo_name), W, H, focus, zoom=zoom)
    if grayscale:
        src = ImageOps.grayscale(src).convert("RGB")
        a = np.asarray(src).astype(np.float32)
        a[..., 0] = np.clip(a[..., 0] * 1.05 + 5, 0, 255)
        a[..., 2] = np.clip(a[..., 2] * 0.96, 0, 255)
        src = Image.fromarray(a.astype(np.uint8))
    elif warm:
        a = np.asarray(src).astype(np.float32)
        a[..., 0] = np.clip(a[..., 0] * (1 + warm * 0.10) + warm * 5, 0, 255)
        a[..., 2] = np.clip(a[..., 2] * (1 - warm * 0.06), 0, 255)
        src = Image.fromarray(a.astype(np.uint8))
    return src.convert("RGBA")


# ---------- components ----------
def eyebrow(img, cx, y, ss, text, color=GOLD_LT, size=25, tracking=6.5, diamondize=True, align="c"):
    """Tracked small-caps eyebrow with ◆ separators drawn as vectors. align: c/l/r."""
    font = F(("montserrat", 600), "normal", int(size * ss))
    parts = [p.strip() for p in text.split("◆")]
    d = ImageDraw.Draw(Image.new("RGBA", (4, 4)))
    gap = 16 * ss
    dw = 7 * ss
    widths = []
    for p in parts:
        if tracking:
            w = sum(d.textlength(ch, font=font) for ch in p) + tracking * ss * max(len(p) - 1, 0)
        else:
            w = d.textlength(p, font=font)
        widths.append(w)
    total = sum(widths) + (len(parts) - 1) * (gap + dw + gap) if diamondize else sum(widths) + (len(parts)-1)*gap
    if align == "l":
        x = cx * ss
    elif align == "r":
        x = cx * ss - total
    else:
        x = cx * ss - total / 2
    lay_y = y * ss
    for i, p in enumerate(parts):
        layer = text_layer(p, font, color, tracking=tracking * ss)
        img.paste(layer, (int(x), int(lay_y - layer.height / 2)), layer)
        x += widths[i]
        if diamondize and i < len(parts) - 1:
            dd = ImageDraw.Draw(img)
            diamond(dd, (x + gap + dw / 2) / ss, y, 6.5, tuple(color) + (235,), ss=ss)
            x += gap + dw + gap
    return


def hairline(img, x0, y0, x1, y1, ss, color=GOLD_LT, alpha=120, width=1.2):
    d = ImageDraw.Draw(img)
    d.line([(x0 * ss, y0 * ss), (x1 * ss, y1 * ss)], fill=tuple(color) + (alpha,), width=max(int(width * ss), 1))


def inset_frame(img, w, h, ss, m=36, alpha=90, color=GOLD_LT):
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([m * ss, m * ss, (w - m) * ss, (h - m) * ss], radius=int(10 * ss),
                        outline=tuple(color) + (alpha,), width=max(int(1.2 * ss), 1))


def pill(img, cx, y, ss, text, w=None, h=76, size=30, fg=(24, 18, 10), tracking=2.6,
         fill="gold", arrow=True, font_family=("montserrat", 700), color=GOLD_LT):
    font = F(font_family, "normal", int(size * ss))
    layer = text_layer(text, font, fg, tracking=tracking * ss)
    pad_x = 44 * ss
    tw = layer.width
    pill_w = (tw + pad_x * 2 + (30 * ss if arrow else 0)) / ss
    if w:
        pill_w = w
    H = h * ss
    W = int(pill_w * ss)
    x0 = int(cx * ss - W / 2); y0 = int(y * ss - H / 2)
    shape = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shape)
    if fill == "gold":
        grad = gold_image(W, H, "h").convert("RGBA")
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=H // 2, fill=255)
        grad.putalpha(mask)
        img.paste(grad, (x0, y0), grad)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([x0, y0, x0 + W - 1, y0 + H - 1], radius=H // 2,
                            outline=(120, 92, 40, 160), width=max(int(1.2 * ss), 1))
    else:  # outline pill
        sd.rounded_rectangle([0, 0, W - 1, H - 1], radius=H // 2,
                             outline=tuple(color if color else GOLD_LT) + (220,), width=max(int(1.6 * ss), 1))
        img.paste(shape, (x0, y0), shape)
    # text + arrow centered
    total_w = tw + (26 * ss + 16 * ss if arrow else 0)
    tx = x0 + (W - total_w) / 2
    ty = y0 + H / 2
    img.paste(layer, (int(tx), int(ty - layer.height / 2)), layer)
    if arrow:
        d2 = ImageDraw.Draw(img)
        arrow_right(d2, (tx + tw + 26) / ss, ty, 16, fg + (255,), thick=2.6, ss=ss)
    return pill_w


def badge_svs(img, cx, cy, r, ss, dark=True, ring=True):
    """Circular SVS monogram."""
    R = r * ss
    x0, y0 = cx * ss - R, cy * ss - R
    x1, y1 = cx * ss + R, cy * ss + R
    d = ImageDraw.Draw(img)
    if dark:
        d.ellipse([x0, y0, x1, y1], fill=(18, 14, 9, 242))
    else:
        d.ellipse([x0, y0, x1, y1], fill=(247, 240, 224, 246))
    if ring:
        grad_ring = Image.new("RGBA", (int(2 * R), int(2 * R)), (0, 0, 0, 0))
        gd = ImageDraw.Draw(grad_ring)
        gd.ellipse([1.5 * ss, 1.5 * ss, 2 * R - 1.5 * ss, 2 * R - 1.5 * ss],
                   outline=(233, 206, 143, 255), width=max(int(2.4 * ss), 1))
        img.paste(grad_ring, (int(x0), int(y0)), grad_ring)
    fg = GOLD_LT if dark else BROWN
    f1 = F(("playfair", 700), "normal", int(r * 1.02 * ss))
    l1 = text_layer("SVS", f1, fg)
    paste_center(img, l1, cx, cy - r * 0.16, ss)
    f2 = F(("montserrat", 600), "normal", int(r * 0.24 * ss))
    l2 = text_layer("S T U D I O S", f2, fg, tracking=1.5 * ss)
    paste_center(img, l2, cx, cy + r * 0.44, ss)


def footer_link(img, cx, y, ss, text="HYDERABAD ◆ DESTINATION WEDDINGS", color=None, size=20, tracking=5):
    color = color or (168, 150, 118)
    font = F(("montserrat", 500), "normal", int(size * ss))
    eyebrow(img, cx, y, ss, text, color=color, size=size, tracking=tracking)


def finish(img, W, H, ss, grain=4.8, vignette=0.16, save_path=None, fmt="PNG"):
    """Downscale supersampled canvas, add grain + vignette, save."""
    out = img.resize((W, H), Image.LANCZOS).convert("RGB")
    arr = np.asarray(out).astype(np.int16)
    rng = np.random.default_rng(7)
    noise = rng.normal(0, grain, arr.shape[:2])
    arr = arr + noise[..., None]
    # vignette
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H / 2) / (H * 0.72)) ** 2)
    v = 1 - np.clip(r - 0.62, 0, 1) ** 1.6 * vignette * 3.2
    arr = arr * v[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    if save_path:
        out.save(save_path, fmt, quality=95) if fmt == "JPEG" else out.save(save_path, fmt)
    return out


def canvas(w, h, ss, bg="noir"):
    if bg == "noir":
        base = bg_noir(w * ss, h * ss, ss)
    elif bg == "champagne":
        base = bg_champagne(w * ss, h * ss, ss)
    else:
        base = Image.new("RGB", (w * ss, h * ss), bg)
    return base.convert("RGBA")


def scrim_merge(base, scrim):
    base.alpha_composite(scrim)
    return base
