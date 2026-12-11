import os
import sys
import time
from pyfiglet import figlet_format

TOOL_NAME = "IP INFO"
AUTHOR = "Emon"
VERSION = "v2.0"
GITHUB = "github.com/monirhossenemon"
TELEGRAM = "t.me/emon"
FONT = "slant"

R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
C = "\033[96m"
W = "\033[97m"
RESET = "\033[0m"

def type_print(text, delay=0.001):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def loading():
    print()
    chars = ["|", "/", "-", "\\"]
    for i in range(20):
        sys.stdout.write(f"\r{C}[{chars[i % 4]}] Loading Tool... {i*5}%{RESET}")
        sys.stdout.flush()
        time.sleep(0.05)
    print()
    bar_len = 30
    for i in range(bar_len + 1):
        bar = "█" * i + "░" * (bar_len - i)
        percent = int((i / bar_len) * 100)
        sys.stdout.write(f"\r{G}[{bar}] {percent}%{RESET}")
        sys.stdout.flush()
        time.sleep(0.03)
    print(f"\n{Y}[+] Loaded Successfully!{RESET}")
    time.sleep(0.5)

def show_banner(tool_name="MY TOOL", version="v1.0", author="Emon"):
    os.system("clear")
    banner_text = figlet_format(tool_name, font=FONT)
    lines = banner_text.strip("\n").split("\n")
    max_len = max(len(line) for line in lines)
    width = max_len + 4
    type_print(G + "╔" + "═" * width + "╗" + RESET, 0.002)
    for line in lines:
        padded = "  " + line.ljust(max_len) + "  "
        type_print(G + "║" + RESET + R + padded + RESET + G + "║" + RESET, 0.0005)
    type_print(G + "╠" + "═" * width + "╣" + RESET, 0.002)
    infos = [
        (f"Author  : {author}", C),
        (f"Version : {version}", Y),
        (f"Github  : {GITHUB}", W),
        (f"Telegram: {TELEGRAM}", C),
    ]
    for text, color in infos:
        type_print(G + "║" + RESET + color + text.center(width) + RESET + G + "║" + RESET, 0.005)
    type_print(G + "╚" + "═" * width + "╝" + RESET, 0.002)
    loading()

if __name__ == "__main__":
    show_banner(TOOL_NAME, VERSION, AUTHOR)