# Inspiration: the user's Pinterest board and Pinterest search

Designers look before they draw. This step brings in fresh forms, so the skill isn't limited to its method cards. Run it after the relationship is known (workflow step 3) and before choosing the final structure.

## Contents
- 1. Sources, in order
- 2. Reading the user's board (no sign-in needed)
- 3. Searching Pinterest
- 4. Breaking down a pin
- 5. Rules
- 6. Fallbacks

---

## 1. Sources, in order

1. The user's board "visuals inspo": https://www.pinterest.com/withabibay/visuals-inspo/ (her taste, always first).
2. Pinterest search, using relationship-based queries.
3. General web image search, if available.
4. The reference notes in `user-references.md`.
5. First principles: image schemas and analogies (`analogies.md`).

## 2. Reading the user's board (no sign-in needed)

Pinterest shows a login popup to signed-out visitors, but every public board has an RSS feed that doesn't need a login. Tested 29 Nov 2026:

1. Open `https://www.pinterest.com/withabibay/visuals-inspo.rss` in a browser tool (cloud browser, Claude in Chrome or the built-in browser). Plain web fetch is refused by Pinterest, so use a browser.
2. Each `<item>` gives the pin link, the caption (often naming the creator) and a thumbnail like `https://i.pinimg.com/236x/....jpg`.
3. Change `236x` to `736x` in the image link and open it. The full-size image loads with no login.
4. Look at the newest pins first. If the board has grown past what the feed lists, open the board page too and compare counts. It's not yet known whether the feed caps the number of pins.
5. `scripts/pinterest_feed.py` parses a saved feed into a list of full-size image links. Tested 29 Nov 2026: the shell can't reach pinterest.com (network allowlist) and WebFetch is refused (robots rules), so open the `.rss` URL in a browser first, read the items there (or save the page and pass the file to the script).

The board must stay public. A secret board has no feed; in that case, use the user's signed-in Chrome if it's connected.

## 3. Searching Pinterest

- URL: `https://www.pinterest.com/search/pins/?q=<query>`. Signed out, the login popup covers the middle of the page, but results load behind it. Take a screenshot (widen the window to 1920 px to see more columns).
- **Search by relationship and style, never by topic.** Topic searches ("AI agents", "ghostwriting") return stock art. Build 3 or 4 queries:
  - relationship + format: "expectation vs reality minimal diagram", "venn diagram minimal poster", "2x2 matrix infographic"
  - analogy object + "visual metaphor": "tangled thread visual metaphor", "iceberg visual metaphor minimal"
  - style + "infographic" or "poster": "black and white line diagram", "hand drawn chart paper texture"
- The 29 Nov 2026 test query "expectation vs reality minimal diagram" returned:
  - a progress-bar version
  - an arrow vs scribbled-arrow version
  - a "what you expect / what will happen / what you can handle" wave series

## 4. Breaking down a pin

For each useful pin (8 to 12 per search), note:

```
Pin: [link] · creator if visible
Relationship: ...
Structure/method: ... (or a new one: name it)
Analogy/object: ...
Style: ...
What it reveals / hides: ...
Steal-able move: ... (one move, e.g. "same unit twice, one property changed")
```

Then combine: the structure from one pin, the style from another, plus the client's own content and twist. This is Butcher's "familiar with a twist".

## 5. Rules

- **Inspiration, never copying.** Don't trace, recreate or lightly edit a pin. Pinterest is full of reposts with no credit, so you can't tell who made a pin, and it's never a method source.
- Credit a creator only when their name is on the image or the caption.
- If a pin gives a new structure that worked, add it as a new card in `methods.md` (named and described in our own words). If it gives a new style, add it to `styles.md`.
- Tell the user which pins influenced the visual.

## 6. Fallbacks

If no browser tool is available, say so in one line, then use `user-references.md` and first principles. Never claim to have looked at pins you couldn't open.
