import io
import re
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = str(Path(__file__).parent.parent / "assets" / "Caveat.ttf")
# paper, ink, accent
THEMES = {
    "classic": ((250, 242, 222), (54, 45, 80), (190, 70, 80)),
    "love": ((255, 228, 236), (110, 30, 70), (230, 60, 120)),
    "night": ((32, 34, 64), (240, 236, 255), (255, 200, 90)),
}
W, H, PAD, STEP = 1200, 850, 100, 72


def clean(text: str) -> str:
    """The font has no emoji, so drop them instead of drawing empty boxes."""
    text = "".join(c for c in text if c == "\n" or unicodedata.category(c) not in ("So", "Cs", "Cn", "Cf", "Mn", "Sk", "Cc"))
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def wrap(text, font, width):
    lines = []
    for paragraph in text.split("\n"):
        line = ""
        for word in paragraph.split():
            test = f"{line} {word}".strip()
            if font.getlength(test) <= width:
                line = test
                continue
            if line:
                lines.append(line)
            line = ""
            for char in word:  # very long words are split
                if font.getlength(line + char) > width:
                    lines.append(line)
                    line = ""
                line += char
        lines.append(line)
    return lines


def render(text: str, theme: str, title: str) -> bytes:
    paper, ink, accent = THEMES.get(theme, THEMES["classic"])
    font, head = ImageFont.truetype(FONT, 52), ImageFont.truetype(FONT, 76)
    lines = wrap(text, font, W - 2 * PAD)
    height = max(H, 260 + STEP * len(lines) + 120)
    image = Image.new("RGB", (W, height), paper)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((35, 35, W - 35, height - 35), 30, outline=accent, width=6)
    draw.text((PAD, 75), title, font=head, fill=accent)
    # stamp
    draw.rectangle((W - 230, 70, W - 90, 210), outline=accent, width=5)
    x, y = W - 160, 130
    draw.ellipse((x - 38, y - 22, x + 2, y + 18), fill=accent)
    draw.ellipse((x - 2, y - 22, x + 38, y + 18), fill=accent)
    draw.polygon([(x - 35, y + 8), (x + 35, y + 8), (x, y + 46)], fill=accent)
    ruled = tuple((p * 4 + i) // 5 for p, i in zip(paper, ink))
    for n in range((height - 360) // STEP + 1):
        line_y = 260 + STEP * n + 62
        draw.line((PAD, line_y, W - PAD, line_y), fill=ruled, width=2)
    for n, line in enumerate(lines):
        draw.text((PAD, 260 + STEP * n), line, font=font, fill=ink)
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()
