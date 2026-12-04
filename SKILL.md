---
name: taste-everywhere
description: Takes the taste someone already built for their website (style guide, references, colours, fonts, visuals, motion, voice) and turns it into one brand folder that every Claude piece follows - then uses it to make anything on brand - a slide deck, a client proposal, a one-pager, a social post or ad, an email, a video edit brief with caption and title styles, a document or a new page. Run it once to set up ("set up my brand", "save my taste", "make my style reusable"), then every time something new is needed ("make a deck on brand", "write a proposal for this client", "brief my editor for this reel", "make this match my brand", "is this on brand?"). Also updates the folder when the brand changes and checks any existing piece against it.
---

# Taste everywhere

The person already has taste: they built a website with a style guide, references, a palette, fonts, maybe custom visuals and motion. Right now that taste lives inside one project. This skill moves it into **one brand folder** that Claude reads every time it makes something, so a deck, a proposal, a post or a video brief looks like it came from the same brand as the site.

The person is usually a designer or a founder, not a developer. Talk in plain English, show instead of describing, and keep updates short.

## Two modes

| Mode | When | Guide |
|---|---|---|
| **Set up** | No `brand/` folder yet, or "set up / save / update my brand" | `references/setup.md` |
| **Make** | `brand/` exists and they want a piece: deck, proposal, post, ad, email, video brief, doc, page | `references/make.md` |
| **Check** | "Is this on brand?", or the last step of every Make | `references/check.md` |

Look for the brand folder first: `brand/BRAND.md` in the current project, then in `~/brand/`. If it isn't there and they asked to make something, say so in one line and run Set up first (it takes a few minutes), then go back to their request.

## Rules

1. **The brand folder is the source of truth.** Every Make reads `brand/BRAND.md` first, then only the files that piece needs (the table in `references/make.md` says which). Never fall back to a default palette, a default font or a generic template.
2. **What's live wins.** When sources disagree (an old style guide export, a newer site, a Figma file), the live site's code is the truth, then the most recent export, then older notes. Show every conflict you found and which value you kept. Never silently average two palettes.
3. **Never invent brand facts.** Prices, client names, numbers, claims, testimonials, legal text, addresses: if the piece needs one and it isn't in the brand folder or the request, leave a clear `[bracket]` and list it at the end under "Needs you".
4. **Rules over adjectives.** Write rules Claude can follow ("one accent colour, used once per page", "headlines in Clash Grotesk 600, never above 3 lines") instead of moods ("bold, modern, clean"). A mood is only allowed next to an example.
5. **Use the right Claude tool for the piece.** Slides for decks, Docs for proposals and documents, a web page for one-pagers, Limora AI for images (when connected), an editor brief for video. `references/make.md` has a recipe per piece.
6. **Check before handing over.** Run the check in `references/check.md` on every piece. Fix what fails, then hand it over with a one-line "on brand: yes, checked X, Y, Z".
7. **Learn from feedback.** When the person corrects something that will matter again ("never use the lime on text", "our decks are always dark"), add it to `brand/BRAND.md` under "Learned" with the date, and say so in one line. One-off fixes don't go in.
8. **Spend credits only with a yes.** Image generation, video tools and anything paid: say what it costs first.

## Done means

- **Set up:** the `brand/` folder exists with every file filled from real sources, conflicts listed, the CLAUDE.md pointer added, the brand sheet shown, and the one-file pack written for the Claude app.
- **Make:** the piece exists in the right tool, it passed the check, and the "Needs you" list is shown (or "nothing needed").
