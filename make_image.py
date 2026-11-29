#!/usr/bin/env python3
"""Deterministic newspaper poster for Sunday 29 November 2026 world news.

Pure Pillow, no network, no photos of real people. Re-running reproduces the
same 1024x1024 entry.png next to this script.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 246, 236)
INK = (24, 22, 20)
MUTED = (96, 90, 82)
ACCENT = (166, 30, 30)
RULE = (24, 22, 20)
CARD = (255, 253, 247)
CARD_LINE = (201, 193, 176)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

STORIES = [
    (
        "SPAIN · ELECTION DAY",
        "Spain votes in snap election",
        "Polls open Sunday for 350 Congress seats; polls favour a PP-Vox majority.",
        "Reuters, 29 Nov 2026",
    ),
    (
        "ISRAEL · POLITICS",
        "Netanyahu offers rival first turn as PM",
        "Netanyahu proposes a unity government with Eisenkot first as PM.",
        "BBC, 29 Nov 2026",
    ),
    (
        "TENNIS · DAVIS CUP FINAL",
        "Alcaraz powers Spain into final",
        "Alcaraz beat Fery 6-2 6-1 in a 2-0 semi win; Spain face Italy Sunday.",
        "The Hindu, 29 Nov 2026",
    ),
    (
        "USA · EARTHQUAKE",
        "M5.0 quake rattles Los Angeles",
        "A magnitude 5.0 quake off Manhattan Beach shook LA; no major damage.",
        "India Today, 29 Nov 2026",
    ),
    (
        "SAUDI ARABIA · AIR DEFENCE",
        "Saudi intercepts Houthi missiles",
        "Air defences downed a cruise missile aimed at Riyadh and one to the south.",
        "The Hindu, 29 Nov 2026",
    ),
    (
        "AFGHANISTAN · KUNAR",
        "School blast kills 10, wounds 110",
        "An explosion at a mining depot beside a school in Asadabad killed 10.",
        "The Hindu, 29 Nov 2026",
    ),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    mast = font(SERIF_B, 58)
    title = "WORLD NEWS"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 26), title, font=mast, fill=INK)
    sub = font(SERIF, 27)
    line2 = "Sunday 29 November 2026  ·  Six stories that defined the day"
    tw2 = d.textlength(line2, font=sub)
    d.text(((W - tw2) / 2, 100), line2, font=sub, fill=MUTED)
    d.rectangle([48, 146, W - 48, 150], fill=RULE)
    d.rectangle([48, 156, W - 48, 158], fill=RULE)

    # Story cards: 2 columns x 3 rows
    margin, gap_x, gap_y = 48, 28, 24
    top = 178
    card_w = (W - 2 * margin - gap_x) // 2
    card_h = 228
    kicker_f = font(SANS_B, 17)
    head_f = font(SERIF_B, 29)
    body_f = font(SANS, 19)
    src_f = font(SANS, 16)

    for i, (kicker, headline, summary, source) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap_x)
        y = top + row * (card_h + gap_y)
        d.rectangle([x, y, x + card_w, y + card_h], fill=CARD, outline=CARD_LINE, width=2)
        d.rectangle([x, y, x + card_w, y + 8], fill=ACCENT)
        tx, ty = x + 22, y + 22
        inner_w = card_w - 44
        d.text((tx, ty), kicker, font=kicker_f, fill=ACCENT)
        ty += 30
        for ln in wrap(d, headline, head_f, inner_w)[:2]:
            d.text((tx, ty), ln, font=head_f, fill=INK)
            ty += 36
        ty += 4
        for ln in wrap(d, summary, body_f, inner_w)[:2]:
            d.text((tx, ty), ln, font=body_f, fill=(52, 48, 44))
            ty += 26
        d.text((tx, y + card_h - 30), source, font=src_f, fill=MUTED)

    # Footer
    fy = top + 3 * card_h + 2 * gap_y + 18
    d.rectangle([48, fy, W - 48, fy + 3], fill=RULE)
    foot_f = font(SANS, 16)
    foot = "Sources (29 Nov 2026): Reuters · BBC · The Hindu · India Today — drawn with code, no photos."
    tw3 = d.textlength(foot, font=foot_f)
    d.text(((W - tw3) / 2, fy + 14), foot, font=foot_f, fill=MUTED)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
