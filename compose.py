#!/usr/bin/env python3
"""Deterministic renderer for news-image-20261126.

Composites the fixed AI-generated photo assets in assets/ with the verified
44-story slate in stories.py into a 1024x1024 front page. No clock, no
randomness, no network. Any text that does not fit its box raises instead of
being silently truncated, so a bad fit fails loudly at build time.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import stories as S

W = 1024
H = 1024
MARGIN = 16
PAPER = (248, 244, 236)
NAVY = (11, 42, 74)
NAVY_DARK = (8, 32, 56)
GOLD = (212, 160, 23)
INK = (17, 17, 17)
MUTED = (70, 70, 70)
RULE = (180, 172, 155)
CARD = (255, 255, 255)
CARD_LINE = (200, 192, 175)
RED = (176, 0, 32)
RED_BG = (255, 240, 240)
CHIP_COLORS = [
    (31, 119, 180), (44, 160, 44), (214, 39, 40), (148, 103, 189),
    (255, 127, 14), (23, 190, 207), (140, 86, 75),
]

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that all fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, fnt, x, y, max_w, max_lines, fill, leading=None):
    """Draw wrapped text; raise if it needs more than max_lines."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise ValueError(
            "text needs %d lines, max %d: %r" % (len(lines), max_lines, text))
    step = leading if leading is not None else int(fnt.size * 1.22)
    for i, line in enumerate(lines):
        draw.text((x, y + i * step), line, font=fnt, fill=fill)
    return y + len(lines) * step


def fit_one_line(draw, text, fnt, max_w):
    """Raise if a single line does not fit."""
    if draw.textlength(text, font=fnt) > max_w:
        raise ValueError("line too wide (%d > %d): %r"
                         % (draw.textlength(text, font=fnt), max_w, text))


def photo_box(img, path, box):
    """Centre-crop the photo at path into box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    src = Image.open(os.path.join(HERE, "assets", path)).convert("RGB")
    sw, sh = src.size
    scale = max(bw / sw, bh / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    left = (nw - bw) // 2
    top = (nh - bh) // 2
    img.paste(src.crop((left, top, left + bw, top + bh)), (x0, y0))


def kicker_head_deck(draw, x, y, w, kicker, headline, deck,
                     head_fnt, deck_fnt, head_lines, deck_lines,
                     head_fill=INK):
    """Kicker line, wrapped headline, wrapped deck inside width w."""
    kf = font(SANS_BOLD, 8)
    draw.text((x, y), kicker, font=kf, fill=RED)
    y += 12
    y = draw_wrapped(draw, headline, head_fnt, x, y, w, head_lines, head_fill,
                     leading=int(head_fnt.size * 1.18))
    y += 2
    draw_wrapped(draw, deck, deck_fnt, x, y, w, deck_lines, MUTED,
                 leading=int(deck_fnt.size * 1.2))
    return y


def big_card(draw, img, x, y, w, h, asset, kicker, headline, deck):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE)
    photo_h = 76
    photo_box(img, asset, (x + 1, y + 1, x + w - 1, y + 1 + photo_h))
    tx = x + 8
    tw = w - 16
    kicker_head_deck(draw, tx, y + photo_h + 6, tw, kicker, headline, deck,
                     font(SERIF, 15), font(SANS, 9), 2, 2)


def small_card(draw, img, x, y, w, h, asset, kicker, headline, deck):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=CARD_LINE)
    photo_h = 40
    photo_box(img, asset, (x + 1, y + 1, x + w - 1, y + 1 + photo_h))
    tx = x + 6
    tw = w - 12
    kf = font(SANS_BOLD, 7)
    draw.text((tx, y + photo_h + 3), kicker, font=kf, fill=RED)
    draw_wrapped(draw, headline, font(SANS_BOLD, 11), tx, y + photo_h + 12,
                 tw, 2, INK, leading=12)
    deck_fnt = font(SANS, 8)
    draw_wrapped(draw, deck, deck_fnt, tx, y + photo_h + 38, tw, 2, MUTED,
                 leading=10)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 84], fill=NAVY)
    draw.rectangle([0, 84, W, 86], fill=GOLD)
    mast = font(SERIF, 46)
    mw = draw.textlength(S.MASTHEAD, font=mast)
    draw.text(((W - mw) / 2, 2), S.MASTHEAD, font=mast, fill=(255, 255, 255))
    date_fnt = font(SANS_BOLD, 17)
    dw = draw.textlength(S.DATE_LINE, font=date_fnt)
    draw.text(((W - dw) / 2, 50), S.DATE_LINE, font=date_fnt, fill=GOLD)
    sub_fnt = font(SANS, 11)
    sw = draw.textlength(S.SUBHEAD, font=sub_fnt)
    if sw > W - 2 * MARGIN:
        raise ValueError("sub-headline too wide: %d" % sw)
    draw.text(((W - sw) / 2, 70), S.SUBHEAD, font=sub_fnt,
              fill=(220, 228, 238))

    # ---- Count strip ----------------------------------------------------
    count_fnt = font(SANS_BOLD, 12)
    cw = draw.textlength(S.COUNT_STRIP, font=count_fnt)
    draw.text(((W - cw) / 2, 90), S.COUNT_STRIP, font=count_fnt, fill=NAVY)

    # ---- Numbers strip: 6 cells ----------------------------------------
    strip_y, strip_h = 106, 46
    gap = 4
    cell_w = (W - 2 * MARGIN - 5 * gap) // 6
    for i, (fig, label) in enumerate(S.NUMBERS):
        x0 = MARGIN + i * (cell_w + gap)
        draw.rectangle([x0, strip_y, x0 + cell_w, strip_y + strip_h],
                       fill=CARD, outline=CARD_LINE)
        fig_fnt = font(SANS_BOLD, 14)
        fit_one_line(draw, fig, fig_fnt, cell_w - 10)
        fw = draw.textlength(fig, font=fig_fnt)
        draw.text((x0 + (cell_w - fw) / 2, strip_y + 4), fig,
                  font=fig_fnt, fill=NAVY)
        lab_fnt = font(SANS, 8)
        fit_one_line(draw, label, lab_fnt, cell_w - 8)
        lw = draw.textlength(label, font=lab_fnt)
        draw.text((x0 + (cell_w - lw) / 2, strip_y + 26), label,
                  font=lab_fnt, fill=MUTED)

    # ---- Region legend: all 7 labels must print -------------------------
    leg_y = 158
    leg_fnt = font(SANS_BOLD, 10)
    parts = []
    total_w = 0
    for (name, count), color in zip(S.REGIONS, CHIP_COLORS):
        label = "%s %d" % (name, count)
        lw = draw.textlength(label, font=leg_fnt)
        parts.append((label, color, lw))
        total_w += 12 + lw + 18
    total_w -= 18
    x = (W - total_w) / 2
    for label, color, lw in parts:
        draw.ellipse([x, leg_y + 2, x + 9, leg_y + 11], fill=color)
        draw.text((x + 12, leg_y), label, font=leg_fnt, fill=INK)
        x += 12 + lw + 18
    if sum(c for _, c in S.REGIONS) != S.TOTAL_STORIES:
        raise ValueError("region counts do not sum to %d" % S.TOTAL_STORIES)
    # Recount from the per-story tags: legend must match the tags exactly.
    from collections import Counter
    recount = Counter(S.REGION_TAGS)
    if len(S.REGION_TAGS) != S.TOTAL_STORIES:
        raise ValueError("REGION_TAGS holds %d stories, expected %d"
                         % (len(S.REGION_TAGS), S.TOTAL_STORIES))
    if len(S.FIELDS) != 14:
        raise ValueError("FIELDS holds %d fields, expected 14"
                         % len(S.FIELDS))
    for name, count in S.REGIONS:
        if recount[name] != count:
            raise ValueError("region recount mismatch for %s: tags give %d, "
                             "legend says %d" % (name, recount[name], count))

    # ---- Lead tier: globe grid ------------------------------------------
    # Big row: H1 left, globe centre, H2 right.
    big_y, big_h, big_w = 178, 152, 384
    big_card(draw, img, MARGIN, big_y, big_w, big_h, *S.BIG[0])
    big_card(draw, img, W - MARGIN - big_w, big_y, big_w, big_h, *S.BIG[1])
    # Globe: centre-cropped square, circular mask, white ring.
    globe = Image.open(os.path.join(HERE, "assets", "globe.jpg")).convert("RGB")
    side = min(globe.size)
    globe = globe.crop(((globe.size[0] - side) // 2,
                        (globe.size[1] - side) // 2,
                        (globe.size[0] + side) // 2,
                        (globe.size[1] + side) // 2))
    globe = globe.resize((160, 160), Image.LANCZOS)
    mask = Image.new("L", (160, 160), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 159, 159], fill=255)
    img.paste(globe, (432, 178), mask)
    draw.ellipse([432, 178, 591, 337], outline=(255, 255, 255), width=4)
    draw.ellipse([428, 174, 595, 341], outline=CARD_LINE, width=1)

    # H3 wide banner.
    ban_y, ban_h = 338, 92
    draw.rectangle([MARGIN, ban_y, W - MARGIN, ban_y + ban_h],
                   fill=CARD, outline=CARD_LINE)
    photo_box(img, S.BANNER[0], (MARGIN + 1, ban_y + 1, MARGIN + 201,
                                  ban_y + ban_h - 1))
    bx = MARGIN + 212
    bw = W - MARGIN - bx - 10
    kicker_head_deck(draw, bx, ban_y + 8, bw, S.BANNER[1], S.BANNER[2],
                     S.BANNER[3], font(SERIF, 16), font(SANS, 10), 1, 2)

    # Small rows: 5 cards each, 100px tall (FIX PASS 1 / M2: 90 -> 100,
    # headlines 10pt -> 11pt, funded by briefs leading 14 -> 13).
    small_w = (W - 2 * MARGIN - 4 * 8) // 5
    for row, cards in enumerate((S.SMALL_ROW_1, S.SMALL_ROW_2)):
        y = 436 + row * 104
        for col, card in enumerate(cards):
            x = MARGIN + col * (small_w + 8)
            small_card(draw, img, x, y, small_w, 100, *card)

    # ---- Briefs tier -----------------------------------------------------
    brief_y = 644
    head_fnt = font(SANS_BOLD, 11)
    draw.text((MARGIN, brief_y),
              "THE REST OF THE DAY — 31 BRIEFS, ALL DATED",
              font=head_fnt, fill=NAVY)
    draw.line([MARGIN, brief_y + 17, W - MARGIN, brief_y + 17], fill=RULE)
    brief_fnt = font(SANS, 9)
    col_w = (W - 2 * MARGIN - 24) // 2
    col_a = S.BRIEFS[:16]
    col_b = S.BRIEFS[16:]
    if len(S.BRIEFS) != 31:
        raise ValueError("briefs tier must hold 31 lines, got %d"
                         % len(S.BRIEFS))
    for col_i, lines in enumerate((col_a, col_b)):
        x = MARGIN + col_i * (col_w + 24)
        for row_i, line in enumerate(lines):
            text = "•  " + line
            fit_one_line(draw, text, brief_fnt, col_w)
            draw.text((x, brief_y + 22 + row_i * 13), text,
                      font=brief_fnt, fill=INK)

    # ---- DATE CHECK ------------------------------------------------------
    dc_y, dc_h = 884, 102
    draw.rectangle([MARGIN, dc_y, W - MARGIN, dc_y + dc_h],
                   fill=RED_BG, outline=RED, width=2)
    dc_head = font(SANS_BOLD, 11)
    draw.text((MARGIN + 10, dc_y + 6),
              "DATE CHECK — DON'T BE FOOLED BY STALE NEWS",
              font=dc_head, fill=RED)
    trap_fnt = font(SANS, 9)
    trap_col_w = (W - 2 * MARGIN - 20 - 24) // 2
    for i, (claim, correct) in enumerate(S.DATE_CHECK):
        col = i // 4
        row = i % 4
        x = MARGIN + 10 + col * (trap_col_w + 24)
        y = dc_y + 26 + row * 18
        text = "✗ %s → %s" % (claim, correct)
        fit_one_line(draw, text, trap_fnt, trap_col_w)
        draw.text((x, y), text, font=trap_fnt, fill=INK)

    # ---- Footer ----------------------------------------------------------
    foot_fnt = font(SANS, 8)
    for i, line in enumerate((S.FOOTER_1, S.FOOTER_2)):
        fit_one_line(draw, line, foot_fnt, W - 2 * MARGIN)
        lw = draw.textlength(line, font=foot_fnt)
        draw.text(((W - lw) / 2, 992 + i * 12), line, font=foot_fnt,
                  fill=MUTED)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    return out


if __name__ == "__main__":
    path = render()
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))
