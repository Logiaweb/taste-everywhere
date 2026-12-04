#!/usr/bin/env python3
"""Join the brand folder into one file for the Claude app: python3 pack.py brand > brand/brand-pack.md

Put the result in a Claude Project's knowledge (or attach it to a chat) so pieces made outside
Claude Code follow the same rules.
"""
import pathlib
import sys

ORDER = ["BRAND.md", "tokens.json", "voice.md", "visuals.md", "layouts.md", "motion.md", "video.md"]
HEAD = ("# Brand pack\n\nUse this for anything you make for this brand: decks, proposals, documents, posts, "
        "emails, video briefs, images. Follow BRAND.md first. Use the exact values in tokens.json. "
        "Never invent prices, names, numbers or claims: leave them in [brackets] and list them at the end.\n")


def pack(folder: pathlib.Path) -> str:
    parts = [HEAD]
    for name in ORDER:
        p = folder / name
        if p.exists():
            body = p.read_text(encoding="utf-8").strip()
            if name.endswith(".json"):
                body = "```json\n" + body + "\n```"
            parts.append(f"\n---\n\n## File: {name}\n\n{body}\n")
    ex = folder / "examples"
    if ex.is_dir():
        notes = [f"- {p.name}" for p in sorted(ex.iterdir()) if not p.name.startswith(".")]
        if notes:
            parts.append("\n---\n\n## Examples in the brand folder\n\n" + "\n".join(notes) + "\n")
    return "".join(parts)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.stdout.write(pack(pathlib.Path(sys.argv[1])))
