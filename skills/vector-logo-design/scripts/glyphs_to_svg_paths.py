#!/usr/bin/env python3
"""Convert a Unicode string into font-independent SVG path elements.

Example:
  python glyphs_to_svg_paths.py \
    --font /path/to/japanese-font.ttc --font-index 0 \
    --text 'メーメ' --x 384.5 --y 500 --scale 0.085 --fill '#FFFFFF'

Use a font whose license permits the intended logo/commercial use.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTCollection, TTFont


def load_font(path: Path, font_index: int):
    if path.suffix.lower() in {".ttc", ".otc"}:
        collection = TTCollection(str(path))
        if not 0 <= font_index < len(collection.fonts):
            raise SystemExit(
                f"font index {font_index} outside collection range "
                f"0..{len(collection.fonts) - 1}"
            )
        return collection.fonts[font_index]
    if font_index != 0:
        raise SystemExit("--font-index is only meaningful for TTC/OTC collections")
    return TTFont(str(path))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--font", required=True, type=Path)
    parser.add_argument("--font-index", type=int, default=0)
    parser.add_argument("--text", required=True)
    parser.add_argument("--x", type=float, default=0.0)
    parser.add_argument("--y", type=float, default=0.0)
    parser.add_argument("--scale", type=float, default=1.0)
    parser.add_argument("--fill", default="#000000")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.font.exists():
        raise SystemExit(f"font not found: {args.font}")
    if args.scale <= 0:
        raise SystemExit("--scale must be positive")

    font = load_font(args.font, args.font_index)
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap() or {}

    lines = [
        f'<g fill="{escape(args.fill)}" '
        f'transform="translate({args.x:g} {args.y:g}) '
        f'scale({args.scale:g} {-args.scale:g})">'
    ]

    cursor = 0
    for char in args.text:
        glyph_name = cmap.get(ord(char))
        if glyph_name is None:
            raise SystemExit(f"font has no glyph for U+{ord(char):04X} {char!r}")
        pen = SVGPathPen(glyph_set)
        glyph_set[glyph_name].draw(pen)
        path_data = pen.getCommands()
        lines.append(
            f'  <path d="{path_data}" transform="translate({cursor:g} 0)"/>'
        )
        cursor += glyph_set[glyph_name].width

    lines.append("</g>")
    result = "\n".join(lines) + "\n"

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
