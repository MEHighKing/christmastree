import select
import sys
import termios
import tty


def _stdin_has_data() -> bool:
    return bool(select.select([sys.stdin], [], [], 0)[0])


def set_raw_mode():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    tty.setcbreak(fd)
    return fd, old


def restore_mode(fd, old):
    termios.tcsetattr(fd, termios.TCSADRAIN, old)


def should_quit() -> bool:
    if _stdin_has_data():
        ch = sys.stdin.read(1)
        if ch.lower() == "q":
            return True
    return False
