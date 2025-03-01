from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Tuple


@dataclass
class Grid:
    cols: int
    rows: int
    cell_w: int
    cell_h: int
    margin: int = 8
    bg: Tuple[int, int, int] = (20, 20, 24)


def compute_canvas_size(g: Grid) -> Tuple[int, int]:
    width = g.cols * g.cell_w + (g.cols + 1) * g.margin
    height = g.rows * g.cell_h + (g.rows + 1) * g.margin
    return width, height


def paste_cells(canvas, images: List, g: Grid):
    from PIL import Image  # local import to keep dependency surface small

    x = g.margin
    y = g.margin
    idx = 0
    for r in range(g.rows):
        x = g.margin
        for c in range(g.cols):
            if idx >= len(images):
                return canvas
            img = images[idx].copy()
            img = img.resize((g.cell_w, g.cell_h), Image.Resampling.LANCZOS)
            canvas.paste(img, (x, y))
            x += g.cell_w + g.margin
            idx += 1
        y += g.cell_h + g.margin
    return canvas

