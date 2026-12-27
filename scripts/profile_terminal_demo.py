#!/usr/bin/env python3
"""
Calm black/grey/green terminal ASCII portrait & contribution demo.
Honors ascii-terminal-animation-pack & ascii-ansi-colorizer:
- TTY-only animation (falls back to static ASCII-only poster if piped/redirected)
- Supports --no-color and NO_COLOR env var with plainTextFallback
"""
import argparse
import math
import os
import sys
import time

PORTRAIT = ["", "                ******##########", "            ********################", "         ##########################****", "       ####################*#*##*#*******", "      ####*#*#*#*######***##************%%", "    #**#******#**##*#***********@+====-:::==", "   **************************@=-:::::......==", "   ****%@@@@%%@%%##**###%@%=-:::........... =", "  *@+---:=-:--==----:-:-:=++++...... ..   .  =", "  =-::::.....:........:...:---=+....      . .=", " ==:......................:.---=*....      . ==", " ==...    ...        .....::-#+*-.........  .==", "  =..   ...           .-::-=+---:....... ... =", "  =.  ....        ....::..=++*#-...... . .   =", "   =   .       ....  .:.....:-..... .. .....=", "   == ...  ......   . ..............     ..==", "    ==     . ...........:: ... ...    .. .==", "      =    ....:::::..............       =", "       ==......::.::.......  ......  . ==", "         ==. .....:... ....  ......: ==", "            ==....:..... ..  .... ==", "                ====... .:..===="]

def ansi_rgb(r: int, g: int, b: int) -> str:
    return f"\x1b[38;2;{r};{g};{b}m"

RESET = "\x1b[0m"
HIDE_CURSOR = "\x1b[?25l"
SHOW_CURSOR = "\x1b[?25h"
HOME = "\x1b[H"
CLEAR = "\x1b[2J"

INFO_LINES = [
    "alihammad-exe@github",
    "--------------------",
    "Name   : Ali Hammad",
    "Host   : Pakistan",
    "Focus  : AI / ML | Systems | CLI",
    "Stack  : Python | C/C++ | Java | Kotlin | C#",
    "Bio    : veni, vidi, vici...",
    "",
    "52w Contributions : 127",
    "Longest / Current : 5d / 2d",
]

def render_frame(t: float, use_color: bool) -> str:
    ramp = " .:-=+*#%@"
    lines = []
    for y, p_row in enumerate(PORTRAIT):
        padded = p_row.ljust(50)
        if not use_color:
            info = INFO_LINES[y - 2] if 2 <= y < 2 + len(INFO_LINES) else ""
            lines.append((padded + "  " + info).rstrip())
            continue
        out = []
        for x, ch in enumerate(padded):
            if ch == " ":
                out.append(" ")
            else:
                idx = ramp.find(ch)
                lum = (idx / (len(ramp) - 1)) if idx >= 0 else 0.3
                wave = 0.82 + 0.18 * math.sin(t * 2.2 - y * 0.22 - x * 0.05)
                g = int((65 + lum * 155) * wave)
                r = int(g * (0.68 if lum > 0.72 else 0.28))
                b = int(g * (0.72 if lum > 0.72 else 0.35))
                out.append(f"{ansi_rgb(r, g, b)}{ch}{RESET}")
        if 2 <= y < 2 + len(INFO_LINES):
            info = INFO_LINES[y - 2]
            col = ansi_rgb(63, 185, 80) if y in (2, 10) else ansi_rgb(160, 175, 165)
            out.append(f"  {col}{info}{RESET}")
        lines.append("".join(out))
    return "\n".join(lines)

def main() -> None:
    parser = argparse.ArgumentParser(description="Calm ASCII profile terminal demo")
    parser.add_argument("--no-color", action="store_true", help="Disable ANSI color output")
    parser.add_argument("--duration", type=float, default=3.0, help="Animation duration in seconds")
    parser.add_argument("--fps", type=int, default=12, help="Frames per second (default: 12)")
    args = parser.parse_args()

    use_color = (not args.no_color) and (not os.environ.get("NO_COLOR")) and sys.stdout.isatty()
    if not sys.stdout.isatty():
        # Non-interactive / redirected output: emit static plainTextFallback
        print(render_frame(0.0, use_color=False))
        return

    sys.stdout.write(HIDE_CURSOR + CLEAR)
    sys.stdout.flush()
    start = time.monotonic()
    interval = 1.0 / max(1, args.fps)
    try:
        while time.monotonic() - start < args.duration:
            t = time.monotonic() - start
            sys.stdout.write(HOME + render_frame(t, use_color=use_color) + "\n")
            sys.stdout.flush()
            time.sleep(interval)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write(SHOW_CURSOR + RESET + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
