#!/usr/bin/env python3
"""Render an SVG or HTML visual to PNG.

Usage:
  python scripts/render.py input.svg output.png [--width 1080]
  python scripts/render.py input.html output.png [--width 1080 --height 1350]

SVG uses rsvg-convert if installed, else a headless Chromium via Playwright.
HTML always uses Playwright (pip install playwright && playwright install chromium).
Prints the output path and pixel size, or a clear error.
"""
import argparse, os, shutil, subprocess, sys

def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")

def via_rsvg(src, dst, width):
    subprocess.run(["rsvg-convert", "-w", str(width), "-o", dst, src], check=True)

def via_playwright(src, dst, width, height):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("Playwright not installed: pip install playwright && playwright install chromium")
    url = "file://" + os.path.abspath(src)
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": width, "height": height or width})
        page.goto(url)
        page.wait_for_timeout(500)  # let fonts and scripts (e.g. rough.js) settle
        page.screenshot(path=dst, full_page=height is None)
        b.close()

def main():
    a = argparse.ArgumentParser()
    a.add_argument("src"); a.add_argument("dst")
    a.add_argument("--width", type=int, default=1080)
    a.add_argument("--height", type=int, default=None)
    o = a.parse_args()
    if not os.path.exists(o.src):
        sys.exit(f"Input not found: {o.src}")
    if o.src.lower().endswith(".svg") and shutil.which("rsvg-convert"):
        via_rsvg(o.src, o.dst, o.width)
    else:
        via_playwright(o.src, o.dst, o.width, o.height)
    w, h = png_size(o.dst)
    print(f"{o.dst} {w}x{h}")

if __name__ == "__main__":
    main()
