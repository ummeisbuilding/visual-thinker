# Rendering

How to turn the chosen method, format and style into a finished file.

## Contents
- 1. Output and export
- 2. Sizes and defaults
- 3. Dense mode
- 4. Tools
- 5. Drawing vocabulary
- 6. Anti-patterns

## 1. Output and export

**Default output:** a self-contained SVG (or an HTML page with inline SVG) that the user can view, export and edit. If the environment can run code and the user wants an image file, convert it to PNG with `scripts/render.py` (uses rsvg-convert or a headless browser) and deliver the file.

The sizes and style defaults below are this skill's own working defaults. They don't come from the sources, except where a practitioner is named.

## 2. Sizes and defaults

**Canvas sizes** (full list in `formats.md`):
- LinkedIn single image / carousel slide: 1080 x 1350 (portrait)
- Square: 1080 x 1080
- X landscape: 1600 x 900
- Slide: 1920 x 1080
- Use what the user or the project specifies first.

**Style defaults (when there's no brand kit):**
- Black on white or white on black (Butcher), with one accent colour for the point (Knaflic).
- Stroke 3 to 6 px at 1080 width. Rounded line caps for a hand-drawn feel.
- One sans or serif family, two weights. The title is the largest text, and labels are at least 28 px at 1080 width so they read on a phone.
- Margins at least 80 px. Content in the top two thirds, title at the top left (zigzag scan, Knaflic).
- Text: 3 to 12 words in the visual itself, more only for tables or step lists.
- Hand-drawn option (Urban, Hagy, Hey, the Hills whiteboard trend): slightly irregular strokes. In HTML, rough.js from a CDN can sketch shapes. Keep it legible.

**With a brand kit:** use its colours, fonts and logo placement. Keep one accent for the point even if the palette has five colours.

**Accessibility:** write alt text that states the Big Idea and what's drawn. Use colour-blind-safe contrasts, and never make colour the only signal (Knaflic).

**Carousel / multi-visual sets:** one idea per slide (Butcher) and segmented reading (Mayer). Repeat the same layout grid on every slide for consistency.

## 3. Dense mode (posters, cheat sheets, metaphor containers)

- Grid first: 2 or 3 columns, numbered sections, equal gutters.
- One icon-plus-label pattern repeated everywhere.
- Body text at least 22 px at 1080 width; headline 70 px or more.
- A one-line takeaway banner at the bottom.
- Check every label against the source content before export.

## 4. Tools (use what the session has; say what was used)

- **SVG / HTML written by hand:** default. Exact, editable, brand fonts possible.
- **Canva connector:** if connected, it can create and edit designs in the user's Canva, useful when she wants to tweak the result herself. Check which actions the connector offers before promising anything.
- **Figma connector:** if connected, for designs she'll refine in Figma. Load the Figma skills before use.
- **Image generation:** only for painterly or illustrative styles that SVG can't do (e.g. the cartoon hands in ref #18). AI images garble text, so add the text afterwards in SVG/HTML. Say clearly that it's generated.
- Describe exactly what was produced: "an SVG file", "a Canva design in your account". Don't call a static file a template or an editable system unless it is one.


## 5. Drawing vocabulary (so anything can be drawn from basic marks)

- **Mike Rohde** (*The Sketchnote Handbook*): almost anything can be drawn from five elements: circle, square, triangle, line and dot. His view is that sketchnotes are about ideas, not art.
- **Dave Gray's visual alphabet** (XPLANE): twelve glyphs. Six open forms (dot, line, angle, arc, spiral, loop) and six closed forms (circle, lens/eye, triangle, square, house, cloud). Combined, they can make almost any object.
- **Sunni Brown's six "basix"** for strategic doodling:
  - lettering (selected words, not sentences)
  - bullets (marks that flag importance; shape and colour show priority)
  - frames (a plain box says normal, a flowing outline says fluid, a burst says exciting)
  - connectors (they show whether a link is hierarchical or parallel, strong, static or dynamic)
  - faces and figures (stick figures are fine; meaning matters more than accuracy)
  - shadows and shading (optional)
- Build icons from these marks so a client's visual system stays consistent.

## 6. Anti-patterns (stop if you see these)

- Clip-art pictures that illustrate the topic but not the relationship (Duarte's pictorial warning).
- A fan of many diverging arrows when two or three options would do as a list (*slide:ology* review).
- Pie charts with more than six slices, or pies at all when bars work (Zelazny; Knaflic).
- 3D effects, heavy gridlines, legends you have to hunt through (Knaflic; Tufte).
- Decorative detail that's interesting but off-message (Mayer's coherence principle).
- A graphic that empties out in the spreadsheet test (Urban).
- More than one accent colour, or highlighting more than about 10% of the visual (Knaflic).
- A trending style used so often it stops being an interrupt (Hills).
- Numbers, quotes or results that aren't in the content (hard rule 1 in SKILL.md).
- A copy of someone's famous visual or character presented as the client's own. Learn the method, make the client's version.