# visual-thinker

A Claude skill that turns articles, transcripts, notes and content ideas into explanatory visuals: concept cards, contrast cards, Venns, matrices, visual analogies, annotated charts, carousels and dense infographics.

It's built on the documented methods of Dan Roam, Jack Butcher, Jessica Hagy, Tim Urban, Gene Zelazny, Cole Nussbaumer Knaflic, Nancy Duarte, Edward Tufte and others. Every source is listed in `references/sources.md`.

## Install

### Claude app (claude.ai, desktop, mobile)

1. Download the skill: **[visual-thinker.zip](https://github.com/ummeisbuilding/visual-thinker/raw/main/dist/visual-thinker.zip)**
2. In Claude, open **Customize → Skills** (or **Settings → Capabilities → Skills**).
3. Click **Upload skill** (or **+**), choose `visual-thinker.zip`, and make sure it's switched on.

Then just ask: "Turn this article into a visual."

### Claude Code

One line, in a Claude Code session (version 2.1.275 or later):

```
/plugin install visual-thinker --marketplace ummeisbuilding/visual-thinker
```

On older versions, use two lines:

```
/plugin marketplace add ummeisbuilding/visual-thinker
/plugin install visual-thinker@visual-thinker
```

## What's inside

```
plugins/visual-thinker/skills/visual-thinker/
├── SKILL.md       the workflow: hard rules, five layers, 13 steps, delivery checks
├── references/    methods, analogies, data storytelling, formats, styles,
│                  inspiration, rendering, sources, practitioner examples
├── assets/        25 reference visuals used for inspiration (credits in
│                  references/user-references.md; they belong to their creators)
├── scripts/       render.py (SVG/HTML → PNG), pinterest_feed.py
└── evals/         three test cases with graders
```

`dist/visual-thinker.zip` is the same skill folder, zipped for upload to the Claude app.
