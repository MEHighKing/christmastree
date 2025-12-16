import shutil
from datetime import datetime

RESET = "\033[0m"
BOLD = "\033[1m"

FG = {
    "black": "\033[30m",
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "bblack": "\033[90m",
    "bred": "\033[91m",
    "bgreen": "\033[92m",
    "byellow": "\033[93m",
    "bblue": "\033[94m",
    "bmagenta": "\033[95m",
    "bcyan": "\033[96m",
    "bwhite": "\033[97m",
}

CLEAR = "\033[2J"
HOME = "\033[H"
HIDE = "\033[?25l"
SHOW = "\033[?25h"


def color(text: str, name: str) -> str:
    return FG.get(name, "") + text + RESET


def days_until_christmas() -> int:
    now = datetime.now()
    year = now.year
    christmas = datetime(year, 12, 25)
    if now > christmas:
        christmas = datetime(year + 1, 12, 25)
    return (christmas - now).days


def require_terminal_size(min_cols: int, min_rows: int) -> tuple[int, int]:
    size = shutil.get_terminal_size(fallback=(80, 24))
    if size.columns < min_cols or size.lines < min_rows:
        print(
            f"Please enlarge your terminal to at least "
            f"{min_cols}x{min_rows} (current: {size.columns}x{size.lines})."
        )
        raise SystemExit(1)
    return size.columns, size.lines
