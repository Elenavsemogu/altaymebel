#!/usr/bin/env python3
"""Render the two-line logo: Студия дизайна / Мебель Pro."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1] / "public" / "images"
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"

BRASS = (196, 164, 106, 255)
CREAM = (250, 246, 236, 255)
INK = (26, 23, 20, 255)
DARK = (20, 18, 16, 255)
WHITE = (247, 244, 238, 255)


def rounded_rect(draw, box, radius, fill):
    draw.rounded_rectangle(box, radius=radius, fill=fill)


def draw_mark(draw, x, y, size, dark=False):
    brass = BRASS if not dark else (184, 149, 79, 255)
    door = DARK if not dark else WHITE
    rounded_rect(draw, (x, y, x + size, y + size), int(size * 0.22), brass)
    inset = size * 0.18
    door_w = size * 0.27
    door_h = size * 0.64
    gap = size * 0.09
    left = x + inset
    top = y + inset
    rounded_rect(draw, (left, top, left + door_w, top + door_h), int(size * 0.05), door)
    rounded_rect(
        draw,
        (left + door_w + gap, top, left + door_w + gap + door_w, top + door_h),
        int(size * 0.05),
        door,
    )
    handle_w = door_w * 0.62
    handle_h = max(3, int(size * 0.055))
    hy = top + door_h * 0.38
    draw.rounded_rectangle(
        (left + (door_w - handle_w) / 2, hy, left + (door_w + handle_w) / 2, hy + handle_h),
        radius=handle_h / 2,
        fill=brass,
    )
    hx = left + door_w + gap
    draw.rounded_rectangle(
        (hx + (door_w - handle_w) / 2, hy, hx + (door_w + handle_w) / 2, hy + handle_h),
        radius=handle_h / 2,
        fill=brass,
    )


def draw_tracked(draw, xy, text, font, fill, tracking):
    x, y = xy
    for char in text:
        draw.text((x, y), char, font=font, fill=fill)
        x += draw.textlength(char, font=font) + tracking
    return x


def tracked_width(draw, text, font, tracking):
    if not text:
        return 0
    return sum(draw.textlength(char, font=font) for char in text) + tracking * (len(text) - 1)


def render(path, dark=False, light_variant=False):
    scale = 3
    height = 64 * scale
    mark = 46 * scale
    pad_y = 9 * scale
    gap = 14 * scale
    top_font = ImageFont.truetype(FONT_BOLD, 11 * scale)
    name_font = ImageFont.truetype(FONT_BOLD, 22 * scale)
    top = "СТУДИЯ ДИЗАЙНА"
    name = "Мебель Pro"
    tracking = 1.6 * scale
    dummy = Image.new("RGBA", (10, 10))
    measure = ImageDraw.Draw(dummy)
    top_w = tracked_width(measure, top, top_font, tracking)
    name_w = measure.textlength(name, font=name_font)
    text_w = max(top_w, name_w)
    width = int(8 * scale + mark + gap + text_w + 12 * scale)
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw_mark(draw, 4 * scale, pad_y, mark, dark=dark)
    text_x = 4 * scale + mark + gap
    top_color = CREAM if not dark else INK
    name_color = CREAM if not dark else INK
    if light_variant:
        top_color = CREAM
        name_color = CREAM
    if dark:
        top_color = (90, 78, 58, 255)
        name_color = INK
    draw_tracked(draw, (text_x, 12 * scale), top, top_font, top_color, tracking)
    draw.text((text_x, 28 * scale), name, font=name_font, fill=name_color)
    img.save(path)
    print(path.name, img.size)


def write_svg(path, dark=False):
    top_fill = "#5A4E3A" if dark else "#FAF6EC"
    name_fill = "#1A1714" if dark else "#FAF6EC"
    door = "#F7F4EE" if dark else "#141210"
    brass = "#B8954F" if dark else "#C4A46A"
    path.write_text(
        f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 60" role="img" aria-label="Студия дизайна Мебель Pro">
  <g transform="translate(2,8)">
    <rect x="0" y="0" width="44" height="44" rx="10" fill="{brass}"/>
    <rect x="8" y="8" width="12" height="28" rx="2" fill="{door}"/>
    <rect x="24" y="8" width="12" height="28" rx="2" fill="{door}"/>
    <rect x="10" y="18" width="8" height="2.5" rx="1" fill="{brass}"/>
    <rect x="26" y="18" width="8" height="2.5" rx="1" fill="{brass}"/>
  </g>
  <text x="58" y="24" fill="{top_fill}" font-family="Arial, Helvetica, sans-serif" font-size="10" font-weight="700" letter-spacing="1.6">СТУДИЯ ДИЗАЙНА</text>
  <text x="58" y="46" fill="{name_fill}" font-family="Arial, Helvetica, sans-serif" font-size="20" font-weight="700">Мебель Pro</text>
</svg>
''',
        encoding="utf-8",
    )


def main():
    ROOT.mkdir(parents=True, exist_ok=True)
    render(ROOT / "logo.png")
    render(ROOT / "logo-light.png", light_variant=True)
    render(ROOT / "logo-dark.png", dark=True)
    write_svg(ROOT / "logo.svg")
    write_svg(ROOT / "logo-dark.svg", dark=True)


if __name__ == "__main__":
    main()
