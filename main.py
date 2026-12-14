#!/usr/bin/env python3
"""Write one reusable product-photo prompt formula plus a filled example."""
import os

ENTRY = """FORMULA: Studio e-commerce photo of one [PRODUCT + colour/material], centred, label to camera, [ANGLE: 45° three-quarter], [LENS: 85mm, f/8, sharp throughout], [BACKGROUND: seamless matte white], [SURFACE/PROP], [LIGHTING: large softbox upper-left, white fill card right], tamed reflections, soft shadow, [STYLE: clean premium, true colours], square crop, wide margin, no hands, text, logos, clutter, distortion.
EXAMPLE: One amber glass serum dropper bottle, blank cream label to camera, centred, 45° three-quarter, 85mm, f/8, sharp throughout, seamless matte white, pale stone plinth, large softbox upper-left, white fill card right, tamed reflections, soft shadow, clean premium style, true colours, square crop, wide margin, no hands, text, logos, clutter, distortion.
"""


def main() -> None:
    text = ENTRY
    words = len(text.split())
    chars = len(text)
    assert 1 <= chars <= 780, chars  # gate limit, newline included
    assert words < 120, words  # task limit
    for slot in ("[PRODUCT", "[ANGLE:", "[LENS:", "[BACKGROUND:",
                 "[SURFACE/PROP]", "[LIGHTING:", "[STYLE:", "EXAMPLE:"):
        assert slot in text, slot
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == text
    print(f"wrote {path}: {words} words, {chars} chars")


if __name__ == "__main__":
    main()
