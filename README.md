# taste-everywhere

A Claude skill that takes the taste you built for your website and makes everything else match it.

You already have a style guide, references, a palette, fonts, maybe custom visuals and motion. Right now they live inside one project. This skill turns them into **one brand folder** that Claude reads every time it makes something, so your decks, proposals, posts, emails and video briefs look like they came from the same brand as your site.

## What it does

1. **Set up (once).** Reads your site's code, your style guide export, your strategy and your assets, settles any conflicts (the live site wins), asks you 3 to 5 questions, and writes `brand/`:
   - `BRAND.md`: the short rules Claude reads every time
   - `tokens.json` and `tokens.css`: colours, fonts, type scale, corners, shadows, motion
   - `voice.md`, `visuals.md`, `motion.md`, `video.md`, `layouts.md`, `examples/`
   - `brand-pack.md`: everything in one file for the Claude app
   - `brand-sheet.html`: one page that shows the whole brand, drawn with its own tokens
2. **Make (every time).** "Make a deck for Monday", "write a proposal for this client", "brief my editor for this reel": it reads only what that piece needs, builds it with the right tool, checks it, and lists the facts only you can fill in.
3. **Check.** "Is this on brand?" on anything, with 11 checks (colours, highlight, fonts, scale, shape, pictures, voice, layout, facts, logo, generic tells).

It doesn't edit video footage. For video it gives your editor (or your editing tool) the brief, the caption style and ready-made title and end cards.

## Install

Copy this folder into your project's `.claude/skills/` folder (or `~/.claude/skills/` to use it everywhere). Then tell Claude "set up my brand with taste-everywhere". After that, just ask for what you need.

## Scripts

| Script | What it does |
|---|---|
| `scripts/extract_tokens.py <project>` | Read-only scan of your project for colours, fonts, corners, easing and style guides |
| `scripts/tokens_to_css.py brand/tokens.json` | Writes `tokens.css` from `tokens.json` |
| `scripts/pack.py brand` | Joins the brand folder into one file for the Claude app |
| `scripts/brand_sheet.py brand` | Renders the brand sheet |

## Credits

Made by Logiaweb. The brand sheet footer uses the Logiaweb logo in `assets/`.
