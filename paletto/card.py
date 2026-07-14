"""Render a shareable swatch card PNG from a palette."""
from __future__ import annotations
from .naming import slug


def render_card(palette, out_path: str, name: str = "palette",
                width: int = 900):
    from PIL import Image, ImageDraw, ImageFont

    n = len(palette)
    swatch_h = 180
    header_h = 90
    height = header_h + swatch_h
    img = Image.new("RGB", (width, height), "#ffffff")
    draw = ImageDraw.Draw(img)

    def font(size):
        try:
            return ImageFont.truetype(
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
        except Exception:
            return ImageFont.load_default()

    # header
    draw.text((32, 28), name, fill="#1a1a1a", font=font(34))
    draw.text((width - 150, 40), "paletto", fill="#9aa0a6", font=font(20))

    col_w = width / n
    for i, (c, w) in enumerate(palette):
        x0 = int(i * col_w)
        x1 = int((i + 1) * col_w)
        draw.rectangle([x0, header_h, x1, height], fill=c.rgb)
        tx = x0 + 16
        ty = header_h + swatch_h - 62
        draw.text((tx, ty), c.hex.upper(), fill=c.readable_text(), font=font(22))
        draw.text((tx, ty + 30), f"{int(round(w * 100))}%",
                  fill=c.readable_text(), font=font(18))
    img.save(out_path)
    return out_path
