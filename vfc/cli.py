from __future__ import annotations

import argparse
import os
import random
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Args:
    input: str
    output: str
    cols: int
    rows: int
    width: int
    height: int
    margin: int
    seed: Optional[int]


def parse_args(argv: Optional[List[str]] = None) -> Args:
    p = argparse.ArgumentParser(description="Build a collage from video frames")
    p.add_argument("input", help="input video path")
    p.add_argument("output", help="output image path (png/jpg)")
    p.add_argument("--cols", type=int, default=3)
    p.add_argument("--rows", type=int, default=3)
    p.add_argument("--width", type=int, default=360)
    p.add_argument("--height", type=int, default=200)
    p.add_argument("--margin", type=int, default=8)
    p.add_argument("--seed", type=int, default=None)
    ns = p.parse_args(argv)
    return Args(
        input=ns.input,
        output=ns.output,
        cols=ns.cols,
        rows=ns.rows,
        width=ns.width,
        height=ns.height,
        margin=ns.margin,
        seed=ns.seed,
    )


def extract_images_stub(path: str, count: int):
    # Placeholder image generator to avoid runtime deps
    from PIL import Image, ImageDraw

    images = []
    for i in range(count):
        img = Image.new("RGB", (640, 360), (30 + i * 7 % 200, 60 + i * 11 % 200, 90 + i * 13 % 200))
        d = ImageDraw.Draw(img)
        d.text((10, 10), f"{os.path.basename(path)} #{i+1}", fill=(255, 255, 255))
        images.append(img)
    return images


def main(argv: Optional[List[str]] = None) -> int:
    args = parse_args(argv)
    if args.seed is not None:
        random.seed(args.seed)

    from .collage import Grid, compute_canvas_size, paste_cells
    from PIL import Image

    total = args.cols * args.rows
    images = extract_images_stub(args.input, total)

    grid = Grid(cols=args.cols, rows=args.rows, cell_w=args.width, cell_h=args.height, margin=args.margin)
    w, h = compute_canvas_size(grid)
    canvas = Image.new("RGB", (w, h), grid.bg)
    canvas = paste_cells(canvas, images, grid)
    canvas.save(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

