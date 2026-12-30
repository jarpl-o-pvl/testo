#!/usr/bin/env python3
import sys
import time
import random

# Unicode-«глаз» + моргание и «поворот зрачка» (влево/вправо)

OPEN_LEFT2   = "╭(•ᴗ⟲)╮"  # визуально зрачок влево
OPEN_CENTER2 = "╭(•ᴗ•)╮"  # центр
OPEN_RIGHT2  = "╭(⟳ᴗ•)╮"  # визуально зрачок вправо

HALF = "╭( -.- )╮"
CLOSE = "╭(  ᴗ  )╮"

FRAMES = [
    ("left",   OPEN_LEFT2,    0.10),
    ("center", OPEN_CENTER2, 0.10),
    ("right",  OPEN_RIGHT2,  0.10),
    ("center", OPEN_CENTER2, 0.07),
    ("half",   HALF,          0.07),
    ("close",  CLOSE,         0.05),
    ("half2",  HALF,          0.06),
    ("open",   OPEN_CENTER2, 0.12),
]

def clear_line():
    sys.stdout.write("\r\033[2K")
    sys.stdout.flush()

def render(payload):
    clear_line()
    sys.stdout.write(payload)
    sys.stdout.write("  (Ctrl+C — выход)")
    sys.stdout.flush()

def main():
    rng = random.Random()
    try:
        while True:
            # иногда делаем небольшую паузу, чтобы взгляд не был слишком регулярным
            if rng.random() < 0.10:
                time.sleep(0.30)

            # «сердцебиение»/микродвижение перед морганием
            for _ in range(rng.randint(0, 2)):
                clear_line()
                sys.stdout.write("╭(•ᴗ•)╮  (Ctrl+C — выход)")
                sys.stdout.flush()
                time.sleep(0.06)

            for _, payload, dt in FRAMES:
                render(payload)
                time.sleep(dt)

            # микро-дрожь (почти незаметно)
            for _ in range(rng.randint(1, 3)):
                clear_line()
                sys.stdout.write("╭(•ᴗ•)╮  (Ctrl+C — выход)")
                sys.stdout.flush()
                time.sleep(0.05)
                clear_line()
                sys.stdout.write("╭( -.- )╮  (Ctrl+C — выход)")
                sys.stdout.flush()
                time.sleep(0.04)

    except KeyboardInterrupt:
        clear_line()
        sys.stdout.write("До встречи, Ярик!\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
