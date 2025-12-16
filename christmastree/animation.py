import random
import sys
import time

from .input_handling import restore_mode, set_raw_mode, should_quit
from .tree import build_wide_tree, generate_frame
from .util import (
    BOLD,
    CLEAR,
    HIDE,
    HOME,
    RESET,
    SHOW,
    color,
    days_until_christmas,
    require_terminal_size,
)


def run_animation() -> None:
    term_w_target = 100
    term_h_target = 40

    term_w, term_h = require_terminal_size(term_w_target, term_h_target)

    foliage, trunk, foliage_mask, deco_spots, tree_w = build_wide_tree(
        height=20, width=65
    )

    foliage_h = len(foliage)
    top_margin = 2
    tree_top_y = top_margin
    star_region_top = max(0, tree_top_y - 5)
    star_region_bottom = tree_top_y - 1
    left = (term_w - tree_w) // 2
    right = left + tree_w - 1

    stars: list[tuple[int, int, int]] = []
    for _ in range(45):
        sx = random.randint(left - 10, right + 10)
        sy = random.randint(star_region_top, star_region_bottom)
        phase = random.randint(0, 9)
        stars.append((sx, sy, phase))

    balloons: list[tuple[float, float, str, str]] = []
    max_balloons = 22

    sys.stdout.write(CLEAR + HIDE)
    sys.stdout.flush()

    fd, old_termios = set_raw_mode()

    start = time.time()
    try:
        try:
            while True:
                t = time.time() - start

                if len(balloons) < max_balloons and random.random() < 0.45:
                    base_y = tree_top_y + foliage_h + len(trunk) + 2
                    bx = random.randint(left + 3, right - 3)
                    bcol = random.choice(
                        ["bred", "byellow", "bblue", "bmagenta", "bcyan"]
                    )
                    bch = random.choice(["󰨦", "", "", ""])
                    balloons.append((float(bx), float(base_y), bcol, bch))

                new_balloons: list[tuple[float, float, str, str]] = []
                vanish_y = star_region_top - 1
                for bx, by, bcol, bch in balloons:
                    by -= 0.3
                    if by > vanish_y:
                        new_balloons.append((bx, by, bcol, bch))
                balloons = new_balloons

                frame = generate_frame(
                    term_w,
                    term_h - 2,  # Leave space for 1 blank line and the message
                    foliage,
                    trunk,
                    foliage_mask,
                    deco_spots,
                    t,
                    balloons,
                    stars,
                )

                days = days_until_christmas()
                if days == 0:
                    day_str = "is today"
                else:
                    day_str = f"is {days} day{'s' if days > 1 else ''} away"
                msg = f"Christmas {day_str}! Wish you a Merry Christmas!"

                # Center the message within the terminal width for proper alignment
                msg_line = color(BOLD + msg.center(term_w) + RESET, "bgreen")

                # The frame has term_h - 2 lines. We add a blank line, then the message.
                out = HOME + frame + "\n" + msg_line

                sys.stdout.write(out)
                sys.stdout.flush()

                if should_quit():
                    break

                time.sleep(0.12)
        except KeyboardInterrupt:
            pass
    finally:
        restore_mode(fd, old_termios)
        sys.stdout.write(RESET + SHOW + "\n")
        sys.stdout.flush()
