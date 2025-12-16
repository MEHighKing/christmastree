from __future__ import annotations

import random
from typing import List, Optional

from .util import FG, RESET


def build_wide_tree(
    height: int = 20, width: int = 65
) -> tuple[list[str], list[str], list[list[bool]], list[tuple[int, int]], int]:
    foliage: List[str] = []
    foliage_mask: List[List[bool]] = []
    deco_spots: list[tuple[int, int]] = []

    max_w = width if width % 2 == 1 else width + 1
    center = max_w // 2

    spread_step = (max_w // 2 - 2) / (height - 1)

    for r in range(height):
        spread = int(2 + r * spread_step)
        line_chars: List[str] = []
        mask_line: List[bool] = []
        for x in range(max_w):
            if center - spread <= x <= center + spread:
                if random.random() < 0.08:
                    ch = " "
                    mask = False
                else:
                    ch = ""
                    mask = True
            else:
                ch = " "
                mask = False
            line_chars.append(ch)
            mask_line.append(mask)
        foliage.append("".join(line_chars))
        foliage_mask.append(mask_line)

    for r in range(height // 3, height):
        for c in range(max_w):
            if foliage_mask[r][c] and random.random() < 0.08:
                deco_spots.append((r, c))

    trunk_height = max(5, height // 3)
    trunk_width = max_w // 5
    if trunk_width % 2 == 0:
        trunk_width += 1
    trunk: List[str] = []
    t_left = center - trunk_width // 2
    bark_chars = ["║", "│", "┃"]
    inner_chars = ["▒", "░", "▓", "█"]
    for _ in range(trunk_height):
        trunk_line_chars: List[str] = []
        for x in range(max_w):
            if t_left <= x <= t_left + trunk_width - 1:
                if x == t_left or x == t_left + trunk_width - 1:
                    ch = random.choice(bark_chars)
                else:
                    ch = random.choice(inner_chars)
            else:
                ch = " "
            trunk_line_chars.append(ch)
        trunk.append("".join(trunk_line_chars))

    return foliage, trunk, foliage_mask, deco_spots, max_w


def generate_frame(
    term_w: int,
    term_h: int,
    foliage: list[str],
    trunk: list[str],
    foliage_mask: list[list[bool]],
    deco_spots: list[tuple[int, int]],
    t: float,
    balloons: list[tuple[float, float, str, str]],
    stars: list[tuple[int, int, int]],
) -> str:
    buf: list[list[tuple[str, Optional[str]]]] = [
        [(" ", None) for _ in range(term_w)] for _ in range(term_h)
    ]

    foliage_h = len(foliage)
    top_margin = 2
    left = (term_w - len(foliage[0])) // 2

    for r, line in enumerate(foliage):
        y = top_margin + r
        if 0 <= y < term_h:
            for c, ch in enumerate(line):
                x = left + c
                if 0 <= x < term_w and ch != " ":
                    buf[y][x] = (ch, "green")

    deco_colors = ["bred", "byellow", "bblue", "bmagenta", "bcyan"]
    deco_chars = ["●", "•", "◆", "◎"]
    for r, c in deco_spots:
        y = top_margin + r
        x = left + c
        if 0 <= y < term_h and 0 <= x < term_w and foliage_mask[r][c]:
            if random.random() < 0.25:
                continue
            dcol = random.choice(deco_colors)
            dch = random.choice(deco_chars)
            buf[y][x] = (dch, dcol)

    trunk_colors = ["yellow", "byellow", "bred"]
    for r, line in enumerate(trunk):
        y = top_margin + foliage_h + r
        if 0 <= y < term_h:
            for c, ch in enumerate(line):
                x = left + c
                if 0 <= x < term_w and ch != " ":
                    col = (
                        random.choice(trunk_colors)
                        if random.random() < 0.08
                        else "yellow"
                    )
                    buf[y][x] = (ch, col)

    star_y = top_margin - 1
    star_x = left + len(foliage[0]) // 2
    if 0 <= star_y < term_h and 0 <= star_x < term_w:
        scol = random.choice(["byellow", "bwhite", "bcyan"])
        sch = random.choice(["✶", "★", "✸"])
        buf[star_y][star_x] = (sch, scol)

    for x, y, col, ch in balloons:
        iy, ix = int(y), int(x)
        if 0 <= iy < term_h and 0 <= ix < term_w:
            buf[iy][ix] = (ch, col)

    for sx, sy, phase in stars:
        if 0 <= sy < term_h and 0 <= sx < term_w:
            if int((t * 10 + phase) % 8) < 4:
                col = random.choice(["bwhite", "byellow", "bcyan"])
                ch = random.choice(["*", "✺", "✸"])
                buf[sy][sx] = (ch, col)

    lines: list[str] = []
    for row in buf:
        last = None
        parts: list[str] = []
        for ch, col in row:
            if col != last:
                if col is None:
                    parts.append(RESET)
                else:
                    parts.append(FG.get(col, ""))  # safe: default is str
                last = col
            parts.append(ch)
        parts.append(RESET)
        lines.append("".join(parts))
    return "\n".join(lines)
