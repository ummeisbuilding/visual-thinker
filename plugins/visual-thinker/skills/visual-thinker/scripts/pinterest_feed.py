#!/usr/bin/env python3
"""List pins from a Pinterest board RSS feed with full-size image links.

Usage:
  python scripts/pinterest_feed.py feed.xml            # a saved copy of the feed
  python scripts/pinterest_feed.py https://www.pinterest.com/withabibay/visuals-inspo.rss

Many sandboxes block pinterest.com from the shell; if fetching fails, open the
.rss URL in a browser tool, save the page source to a file, and pass the file.
Output: one block per pin with date, pin link, full-size (736x) image, caption.
"""
import html, re, sys, urllib.request
import xml.etree.ElementTree as ET

def load(arg):
    if arg.startswith("http"):
        req = urllib.request.Request(arg, headers={"User-Agent": "Mozilla/5.0"})
        return urllib.request.urlopen(req, timeout=20).read()
    return open(arg, "rb").read()

def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        root = ET.fromstring(load(sys.argv[1]))
    except Exception as e:
        sys.exit(f"Could not read feed: {e}")
    items = root.findall("./channel/item")
    print(f"{len(items)} pins")
    for it in items:
        desc = it.findtext("description") or ""
        m = re.search(r'src="([^"]+)"', desc)
        img = m.group(1).replace("/236x/", "/736x/") if m and m.group(1) else "(no image)"
        caption = html.unescape(re.sub(r"<[^>]+>", " ", desc)).strip()
        caption = re.sub(r"\s+", " ", caption)[:200]
        print(f"\n- {it.findtext('pubDate')}\n  pin: {it.findtext('link')}\n  image: {img}\n  caption: {caption or '(none)'}")

if __name__ == "__main__":
    main()
