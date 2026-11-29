# visual-thinker

A Claude skill that turns articles, transcripts, notes and content ideas into explanatory visuals: concept cards, contrast cards, Venns, matrices, visual analogies, annotated charts, carousels and dense infographics.

It's built on the documented methods of Dan Roam, Jack Butcher, Jessica Hagy, Tim Urban, Gene Zelazny, Cole Nussbaumer Knaflic, Nancy Duarte, Edward Tufte and others. Every source is listed in `references/sources.md`.

## Structure

- `SKILL.md`: the router. Hard rules, the five layers (relationship → structure → analogy → style → format), the 13-step workflow and the delivery checks.
- `references/`: methods, analogies, data storytelling, formats, styles, inspiration, rendering, sources, practitioner examples, and the user's reference library.
- `assets/user-references/`: 25 reference visuals used for inspiration. They belong to their creators; credits are in `references/user-references.md`.
- `scripts/render.py`: exports SVG or HTML to PNG.
- `scripts/pinterest_feed.py`: reads a public Pinterest board through its RSS feed.
- `evals/`: three test cases with graders.
