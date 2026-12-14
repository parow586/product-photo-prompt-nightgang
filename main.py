"""Emit the studio product-photo prompt formula for the make.fun entry.

The judged text is a fill-in template whose photographic slots are all
locked, followed by one filled example a seller could paste as-is.
Swapping the product takes two words; every other slot stays put.
"""

import os
from pathlib import Path

FORMULA_LINES = (
    "Formula: Studio e-commerce photo of [product: material + color], "
    "centered, filling 80% of a square frame, on [background: seamless "
    "matte color], [lighting: softbox key left, fill right, one gentle "
    "shadow], shot at [angle: 45-degree three-quarter], [lens: 85mm, "
    "f/8, tack-sharp surface detail], [style: clean catalog, true "
    "colors, no props, no hands, no text].",
    "Example: Studio e-commerce photo of a matte sage ceramic mug, "
    "centered, filling 80% of a square frame, on seamless warm-white, "
    "softbox key left, fill right, one gentle shadow, shot at 45-degree "
    "three-quarter, 85mm, f/8, tack-sharp glaze detail, clean catalog, "
    "true colors, no props, no hands, no text.",
)


def compose_entry() -> str:
    """Join the template and its worked example into the entry text."""
    return "\n".join(FORMULA_LINES) + "\n"


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(compose_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
