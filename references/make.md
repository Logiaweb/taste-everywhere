# Make: any piece, on brand

## Every piece, in this order

1. Read `brand/BRAND.md`. Then read only the files the piece needs (table below).
2. Ask only what you can't infer: who it's for, the one thing it must achieve, and any facts it needs (prices, dates, names). Batch the questions in one message. If they gave enough, don't ask.
3. Build it with the recipe below, using the exact tokens (hex values, font names, sizes). Load the brand fonts; never let a piece fall back to a system font without saying so.
4. Run the check (`references/check.md`). Fix what fails.
5. Hand it over: where it is, "on brand: checked X, Y, Z", and the "Needs you" list.

| Piece | Read | Tool |
|---|---|---|
| Slide deck | tokens, layouts, visuals, voice | Slides artifact, or an HTML deck, or .pptx if asked |
| Proposal, report, one-pager document | tokens, layouts, voice | Docs, or an HTML page, or .docx/.pdf if asked |
| Social post, ad, story | tokens, layouts, visuals, voice | Limora AI (if connected) or an HTML frame rendered to PNG |
| Email, newsletter | voice, tokens | Plain text or HTML email |
| Video edit brief, captions, title cards | video, motion, tokens, voice | Markdown brief + caption style sheet + title card frames |
| New page or section | tokens, motion, visuals, voice | Code in the project |
| Image | visuals | Limora AI with their style or template |
| Any writing (bio, caption, script) | voice | Text |

## Recipes

### Slide deck
- One idea per slide, the title says the point. Follow the slide layout in `layouts.md`; if it says nothing, use the site's section rhythm: big headline in the display font, short body, generous margins, one picture.
- Accent at most once per slide. Dark slides only where the site uses dark surfaces (for example the closing slide).
- Pictures: their real assets first (logo, illustrations, screenshots of their site), then Limora AI in their style if they say yes, never stock icons.
- If the Slides artifact type is available, use it and put the tokens in the deck's CSS. Otherwise build an HTML deck at 1920x1080 per slide with `tokens.css` pasted in.
- End with one clear next step in their CTA words.

### Proposal or document
- Cover: their logo, the client's name, the title, the date. Then: the goal (in the client's words), what you found, what's included, timeline, investment, next step.
- Numbers and prices in the mono or tabular font from tokens, aligned right in tables.
- Every fact you don't have goes in `[brackets]` and on the "Needs you" list (rule 3).
- Write in their voice: same sentence length, same words, no hype if their voice has none.

### Social post, ad, story
- Sizes: 1080x1080 (post), 1080x1350 (portrait), 1080x1920 (story, keep text out of the top 250 px and bottom 300 px).
- One message, a headline of 8 words or fewer, the logo small.
- With Limora AI: generate in their project with their style or template, pass the palette and the never-list in the prompt. Without it: build the frame in HTML with their tokens and render it to PNG.

### Email
- Their voice, short paragraphs, one CTA in their CTA words. If HTML: their background, text colour, accent only on the button, the body font with a safe fallback.

### Video edit brief
The skill doesn't edit footage. It gives the editor (a person, or an editing tool) everything needed to cut in the brand's style:
- **The brief:** goal, length, platform, the hook, beat by beat what's on screen and what's said, where the CTA lands.
- **Caption style sheet:** font, weight, size as a share of frame width, colour, outline or box, position, max words per line, how a key word is emphasised (accent colour, weight), timing.
- **Title cards and end card:** render them as PNG frames at 1080x1920 from the tokens so the editor drops them in as they are.
- **Cut, colour, sound:** pace, transitions allowed, colour look, music mood, from `video.md`.
- If `video.md` is mostly "Not set yet", derive captions and cards from the type and colour tokens, say which parts are derived, and ask for 2 reels they like to finish `video.md`.

### New page or section
- Import `tokens.css` (or map tokens onto the project's theme), reuse the site's components, and follow `motion.md` for any animation.

## Updating the brand

When they say the brand changed ("we moved to a darker palette", "new font"), update `tokens.json`, regenerate `tokens.css` and `brand-pack.md`, update `BRAND.md`, re-render the brand sheet, and list which past pieces now look out of date.
