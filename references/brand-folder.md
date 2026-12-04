# What goes in each file

Fill every file from real sources. If a section has no source, write `Not set yet` and one line on how to set it (for example "send me 2 reels you like"), never a guess.

## BRAND.md (read every time, under 120 lines)

```markdown
# <Brand> brand

One line: what the brand is and who it's for.
Feel: <2-3 words>. Never: <1-2 words>.

## Colours
- Background: #... (name). Text: #... Muted text: #...
- Accent: #... Use it for <one job>, at most <once per page/slide>.
- Dark surfaces: #... for <which moments>.
- Never: <e.g. accent on body text, gradients, pure black>.

## Type
- Headlines: <font> <weight>, tight tracking <value>. Body: <font> <weight> <size>/<line height>.
- Numbers: <font or tabular numerals>.
- Never: <e.g. more than 2 fonts, all caps headlines>.

## Shape
- Corners <px>. Borders <px> <colour>. Shadows: <soft/none + value>. Spacing: <base unit>.

## Pictures
- <What images look like, in one or two lines.> Details in visuals.md.

## Motion
- <duration> <easing>. Moves: <what>. Never moves: <what>. Details in motion.md.

## Voice
- <3 rules>, for example: short sentences, no hype words, talk to "you".
- Tagline: "<...>". Main CTA: "<...>".

## Always
- <3-6 rules that make a piece look like this brand.>

## Never
- <3-6 things that would make it look generic or off-brand.>

## Learned
- <date>: <rule added from feedback>.
```

## tokens.json

```json
{
  "name": "Brand",
  "color": { "background": "#ffffff", "surface": "#faf9f7", "text": "#0e0c09", "muted": "#786e64",
             "border": "#f4efe6", "accent": "#0c0a07", "accentText": "#faf9f7",
             "highlight": "#2f6fe0", "highlightText": "#faf9f7", "night": "#0c0a07", "onNight": "#faf9f7" },
  "font": { "display": { "family": "Clash Grotesk", "weight": 600, "source": "where to load it" },
            "body": { "family": "DM Sans", "weight": 400, "source": "Google Fonts" },
            "mono": { "family": "JetBrains Mono", "source": "Google Fonts" } },
  "type": { "display": [72, 1.0, -0.02], "h1": [48, 1.05, -0.02], "h2": [32, 1.1, -0.01], "h3": [22, 1.2, 0], "body": [16, 1.5, 0], "label": [13, 1.2, 0] },
  "radius": { "default": 8, "card": 8, "button": 8 },
  "border": { "width": 1 },
  "shadow": { "card": "0 1px 2px rgba(0,0,0,.04), 0 8px 24px rgba(0,0,0,.06)" },
  "space": { "unit": 8 },
  "motion": { "duration": 200, "easing": "cubic-bezier(0.16, 1, 0.3, 1)" }
}
```

`accent` is the main action colour (buttons). `highlight` is the one colour used to point at a single word or detail (captions, a key word in a headline); leave it out if the brand has none. `type` entries are `[size px, line height, letter spacing em]`. Keep the keys above so the scripts work; add more keys freely.

## voice.md

- The 3-5 voice rules, each with a **real** sentence from their site or past work as the example.
- Words they use and words they never use.
- How a headline, a button, an email opening and a social caption sound (one real or approved example each).

## visuals.md

- Logo: files, which version on light and dark, minimum size, clear space. Save `brand/logo.svg` **tightly cropped** (no empty space around the mark in the viewBox), or it shows up tiny in every piece. If only a padded file exists, crop the viewBox to the mark.
- Photos, illustrations, icons, 3D: which ones the brand uses and which it never uses.
- The Limora AI style or template IDs and the project to generate in, if they have them, and 2-3 prompts that gave on-brand results.
- Image do and don't, one line each.

## motion.md

- Default duration and easing (from tokens), hover behaviour, how things enter.
- The signature moves (for example "logo draws itself on the loader"), where they appear.
- What never moves.

## video.md

- Format and length per platform.
- Cut pace (for example "a cut every 1.5-3 s, no cut during a key number").
- Captions: font, weight, size relative to frame width, colour, background or outline, position, words per line, how emphasis is shown.
- Title cards and lower thirds: layout, colours, how long they stay.
- Colour look, music mood, sound effects (yes or no), transitions allowed.
- Brand moments: intro, outro, logo use, CTA end card.
- If they have no video yet: derive captions and title cards from the type and colour tokens, mark the rest `Not set yet`.

## layouts.md

How each kind of piece is built, so every new one looks related:

- **Slide (16:9):** margins, where the title sits, how many words max, how pictures sit, the cover and the closing slide.
- **Document page (proposal, report):** cover, heading style, how numbers and prices are shown, the signature or next-step block.
- **Social post (1:1, 4:5) and story (9:16):** safe areas, headline size, logo placement.
- **One-pager / page:** the section rhythm from their site.

## examples/

Copy or link their 3-8 best pieces. One line each: what to copy from it ("the cover layout", "the way numbers are shown").
