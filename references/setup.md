# Set up: build the brand folder

Goal: one `brand/` folder that holds the whole taste, written from real sources, short enough that Claude reads it every time.

## Step 1: find the sources

Ask once where the brand lives if it isn't obvious, then look for all of these (any can be missing):

| Source | Where it usually is | What it gives |
|---|---|---|
| The live site's code | `globals.css`, `tailwind.config.*`, `@theme` blocks, `layout.tsx` font imports, CSS variables | The real colours, fonts, corners, shadows, easing. **Highest priority.** |
| Style guide export | `style-guide.md`, `DESIGN.md`, a Stage export, a Figma export | Named tokens, type scale, do and don't |
| Strategy and copy | `strategy.md`, the homepage text, `project.md` | Voice, tagline, audience, CTA words |
| References | `moodboard.md`, a references folder, links | What the person likes, in their own words |
| Visual assets | logo files, illustrations, icons, stickers, a Limora AI project or style | The visual world beyond colours |
| Motion | the CSS transitions and keyframes, animation libraries in `package.json` | Speed, easing, what moves |
| Past pieces | decks, proposals, posts, reels they liked | Examples to copy the feel from |

Then run the token scan from the project folder. It reads CSS and config files only and prints what it found, with where each value comes from:

```bash
python3 <this skill's folder>/scripts/extract_tokens.py <project folder> > brand-scan.json
```

Read the files the scan points to before trusting a value: a colour used once in a test page is not a brand colour.

## Step 2: settle conflicts

Exports drift. A style guide can carry an old project name or a palette that the site later replaced (a real case: a style guide export still had a lime accent and another font, while the live site had moved to near-black, warm stone and a new font). The logo drifts too: use the one the live site shows, not a draft from the logo exploration. Build a short table of every value that disagrees between sources, keep the live one (rule 2), and show the table to the person:

> I found 2 palettes. The site uses near-black #0C0A07 with warm stone, the old export still has a lime #CCEA5A. I kept the site's version. Tell me if the lime should come back.

Only ask about conflicts you can't settle from the code. Batch the questions.

## Step 3: ask what the files can't tell you

Three to five questions at most, in one message, only for what's missing:

- Two or three words a client should feel, and one they should never feel.
- A piece outside the website they're proud of (a deck, a post, a video), if any.
- For video: who edits (themselves, an editor, a tool) and where it's posted.
- Anything that must never happen ("never use stock photos", "no emoji").

## Step 4: write the folder

Create `brand/` at the root of the workspace they work in (or `~/brand/` if they want it in every project). Follow `references/brand-folder.md` for what goes in each file. Keep `BRAND.md` under 120 lines: it's read every time, the other files only when a piece needs them.

```
brand/
  BRAND.md        the rules, read every time
  tokens.json     colours, fonts, type scale, corners, shadows, spacing, motion values
  tokens.css      the same as CSS variables, ready to paste into any page
  voice.md        how the brand writes, with real sentences
  visuals.md      images, icons, illustrations, logo use, image prompts that work
  motion.md       speed, easing, what moves and what never does
  video.md        cut pace, captions, titles, colour, music, transitions
  layouts.md      how a slide, a document page, a post and a one-pager are built
  examples/       the best real pieces, with one line each on why
  brand-pack.md   everything above in one file, for the Claude app
```

Write `tokens.css` from `tokens.json` with the script, so they never disagree:

```bash
python3 <this skill's folder>/scripts/tokens_to_css.py brand/tokens.json > brand/tokens.css
```

## Step 5: make it load everywhere

1. **Claude Code.** Add this line to the project's `CLAUDE.md` (create it if needed), or to `~/.claude/CLAUDE.md` for every project:

   ```
   Brand: before making anything visual or written for this brand (deck, proposal, page, post, email, video brief, image), read brand/BRAND.md and use the taste-everywhere skill.
   ```

2. **The Claude app.** Build the one-file pack and tell them where to put it: in a Claude Project's knowledge, or attached to a chat, so a proposal written on their phone follows the same rules.

   ```bash
   python3 <this skill's folder>/scripts/pack.py brand > brand/brand-pack.md
   ```

3. **Claude's design system (if available).** If the person's Claude can save a design system for its Slides and Design artifacts, offer to save the brand there too, so decks made in Claude start on brand. If it isn't available, skip this without comment.

## Step 6: show it

Render the brand sheet: one page with the palette, the type scale, the corners, a button, a card, a slide frame, a caption sample and the voice lines, all drawn with their own tokens.

```bash
python3 <this skill's folder>/scripts/brand_sheet.py brand > brand/brand-sheet.html
```

Open it (or publish it as a page if they use artifacts) and ask one question: "Does this look like you?" Fix what they point at, then you're done. Tell them what they can now ask for, in one line each: a deck, a proposal, a post, a video brief.
