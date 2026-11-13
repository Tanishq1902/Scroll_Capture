"""Generates the icon set in icons/ and the README banner in docs/.

Run it from anywhere:  python scripts/make-icons.py   (needs Pillow)
icons/icon.svg is the same artwork by hand, kept as the editable master.

Everything is drawn in a 128-unit square and supersampled 8x, then downsampled
with LANCZOS, so each size gets its own crisp render rather than one blurry
resize. Small sizes drop the fine detail that would turn to mush at 16px.
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = os.path.join(OUT, "icons")
DOCS = os.path.join(OUT, "docs")
os.makedirs(ICONS, exist_ok=True)
os.makedirs(DOCS, exist_ok=True)

BLUE_DARK = (29, 78, 216)    # #1D4ED8
BLUE      = (59, 130, 246)   # #3B82F6  (the overlay's accent)
INK       = (23, 37, 84)     # #172554  text lines inside the card
INK_SOFT  = (147, 180, 240)  # #93B4F0
WHITE     = (255, 255, 255)


def gradient(size, top, bottom):
    """A vertical gradient image, used as the icon's background fill."""
    img = Image.new("RGB", (1, size))
    px = img.load()
    for y in range(size):
        t = y / max(1, size - 1)
        px[0, y] = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom))
    return img.resize((size, size), Image.BILINEAR)


def draw_icon(px, detail=True):
    """Draws one icon at `px` pixels. Returns an RGBA image."""
    S = 8                       # supersample factor
    W = px * S
    u = W / 128.0               # one design unit in real pixels

    def U(*vals):
        return [v * u for v in vals] if len(vals) > 1 else vals[0] * u

    # --- background: rounded square with a blue gradient -------------------
    mask = Image.new("L", (W, W), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, W - 1, W - 1], radius=U(28), fill=255
    )
    icon = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    icon.paste(gradient(W, BLUE_DARK, BLUE).convert("RGBA"), (0, 0), mask)
    d = ImageDraw.Draw(icon)

    # --- the capture: a white page-strip, tall and narrow ------------------
    card = [U(18), U(22), U(72), U(106)]
    # A soft shadow so the card lifts off the blue instead of sitting flat.
    shadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        [card[0], card[1] + U(3), card[2], card[3] + U(3)],
        radius=U(7), fill=(12, 30, 70, 110),
    )
    icon.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(U(2.2))))
    d.rounded_rectangle(card, radius=U(7), fill=WHITE)

    if detail:
        # Lines of "content": one heading plus body rows, so the strip reads as
        # a page rather than a blank rectangle.
        rows = [
            (26, 32, 38, 6.5, INK),
            (26, 46, 38, 5.0, INK_SOFT),
            (26, 57, 28, 5.0, INK_SOFT),
            (26, 68, 38, 5.0, INK_SOFT),
            (26, 79, 21, 5.0, INK_SOFT),
            (26, 90, 33, 5.0, INK_SOFT),
        ]
        for x, y, w, h, colour in rows:
            d.rounded_rectangle(
                [U(x), U(y), U(x + w), U(y + h)], radius=U(h / 2), fill=colour
            )

    # --- the arrow: says the capture keeps going down the page -------------
    cx = U(95)
    shaft_half = U(5.5)
    d.rounded_rectangle(
        [cx - shaft_half, U(30), cx + shaft_half, U(78)], radius=U(5.5), fill=WHITE
    )
    head_half = U(15)
    d.polygon(
        [(cx - head_half, U(72)), (cx + head_half, U(72)), (cx, U(100))], fill=WHITE
    )

    return icon.resize((px, px), Image.LANCZOS)


# 16px loses the content rows: at that scale they average into grey mud.
for size in (16, 32, 48, 128, 256, 512):
    img = draw_icon(size, detail=size >= 32)
    img.save(os.path.join(ICONS, "icon%d.png" % size))
    print("wrote icons/icon%d.png" % size)


# --- README banner ---------------------------------------------------------
BW, BH = 1280, 440
banner = Image.new("RGB", (BW, BH), (11, 18, 32))
bd = ImageDraw.Draw(banner)

# A wide diagonal wash so the flat navy has some depth.
for y in range(BH):
    t = y / (BH - 1)
    for_row = tuple(
        round(a + (b - a) * t) for a, b in zip((13, 23, 42), (8, 14, 28))
    )
    bd.line([(0, y), (BW, y)], fill=for_row)

glow = Image.new("RGB", (BW, BH), (11, 18, 32))
ImageDraw.Draw(glow).ellipse([BW - 620, -300, BW + 260, 460], fill=(34, 72, 158))
glow = glow.filter(ImageFilter.GaussianBlur(110))
banner = Image.blend(banner, glow, 0.55)
bd = ImageDraw.Draw(banner)

icon = draw_icon(176)
banner.paste(icon, (88, 92), icon)

title_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 60)
tag_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 30)
meta_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 24)

x = 304
bd.text((x, 112), "Scroll Region Capture", font=title_font, fill=(255, 255, 255))
bd.text(
    (x, 192),
    "Screenshot part of a scrolling page — not the whole thing.",
    font=tag_font,
    fill=(176, 196, 230),
)
bd.text(
    (x, 238),
    "Draw a box, drag it through the content, get one tall PNG.",
    font=tag_font,
    fill=(176, 196, 230),
)

# Small feature chips along the bottom, in the overlay's own accent.
chips = ["Manifest V3", "No build step", "Zero dependencies", "activeTab only"]
cx = x
for chip in chips:
    w = bd.textlength(chip, font=meta_font)
    bd.rounded_rectangle([cx, 304, cx + w + 32, 348], radius=22,
                         fill=(24, 44, 86), outline=(59, 130, 246), width=2)
    bd.text((cx + 16, 312), chip, font=meta_font, fill=(190, 212, 245))
    cx += w + 48

banner.save(os.path.join(DOCS, "banner.png"))
print("wrote docs/banner.png", banner.size)
