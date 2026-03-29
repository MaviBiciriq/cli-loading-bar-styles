#!/usr/bin/env python3

import os
import sys
import time
from dataclasses import dataclass

@dataclass
class Style:
    name: str
    fill: str
    empty: str
    left: str = "["
    right: str = "]"
    pointer: str = ""

STYLES = [
    Style("Classic Block","█","-"),
    Style("Thin Line","═"," "),
    Style("Dot Trail","●","○"),
    Style("Arrow Sweep","="," ","[","]",">"),
    Style("Pipe Loader","|"," "),
    Style("Rounded Blocks","■","□"),
    Style("Braille","⣿","⣀"),
    Style("Chevron",">"," "),
    Style("Minimal","█"," "),
    Style("Neon","▓","░"),
    Style("Soft","▰","▱"),
    Style("Squares","▪","▫"),
    Style("Hash","#","-"),
    Style("Equal","=","."),
    Style("Wave","≈"," "),
    Style("Diamond","◆","◇"),
    Style("Circle","●"," "),
    Style("Dots","█","."),
    Style("Corner","▣","▢"),
    Style("Heavy","━","─"),
    Style("Shade","▓","▒"),
    Style("Light","▒","░"),
    Style("Stars","★","☆"),
    Style("Triangle","▲","△"),
    Style("Half","▌"," "),
    Style("Arrow Right","➤"," "),
    Style("Arrow Left","◄"," "),
    Style("Double Arrow","⇢"," "),
    Style("Box","■","."),
    Style("Rounded","▮","▯"),
    Style("Binary","1","0"),
    Style("Hex","A","."),
    Style("Spark","✳","✩"),
    Style("Moon","◕","◔"),
    Style("Sun","☀","☁"),
    Style("Leaf","❧","❀"),
    Style("Pixel","█","."),
    Style("Chess","■","□"),
    Style("Rail","▬","─"),
    Style("Meteor","☄","."),
    Style("Gear","⚙","."),
    Style("Dot","•"," "),
    Style("Crystal","◆","."),
    Style("Fire","🔥","."),
    Style("Water","💧","."),
    Style("Grass","🌿","."),
    Style("Music","♪","."),
    Style("Clock","◷","◌"),
    Style("Pulse","▰","."),
    Style("Grid","▓"," "),
]

WIDTH = 30

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def render(style, progress):
    filled = int(progress * WIDTH)
    bar = style.fill * filled + style.empty * (WIDTH - filled)

    if style.pointer:
        pos = min(filled, WIDTH - 1)
        bar = list(bar)
        bar[pos] = style.pointer
        bar = "".join(bar)

    return f"{style.left}{bar}{style.right} {int(progress*100)}%"

def preview(style):
    clear()
    print(f"Preview: {style.name}\n")

    for i in range(101):
        sys.stdout.write("\r" + render(style, i/100))
        sys.stdout.flush()
        time.sleep(0.02)

    print("\n\nDone!")
    input("Press Enter to return...")

def menu():
    while True:
        clear()
        print("CLI Loading Bar Styles\n")

        for i, s in enumerate(STYLES, 1):
            print(f"{i:02d}. {s.name}")

        print("\nQ. Quit")

        choice = input("\nChoice: ").lower()

        if choice == "q":
            break

        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(STYLES):
                preview(STYLES[idx])

if __name__ == "__main__":
    menu()
