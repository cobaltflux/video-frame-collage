from __future__ import annotations

from typing import Tuple


def fit_within(src_w: int, src_h: int, dst_w: int, dst_h: int) -> Tuple[int, int]:
    if src_w <= 0 or src_h <= 0 or dst_w <= 0 or dst_h <= 0:
        return 0, 0
    scale = min(dst_w / src_w, dst_h / src_h)
    return int(src_w * scale), int(src_h * scale)

