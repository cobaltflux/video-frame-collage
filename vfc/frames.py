from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Sequence


@dataclass(frozen=True)
class FrameSpec:
    index: int
    timestamp_s: float


def pick_uniform(count: int, total_frames: int, fps: float) -> List[FrameSpec]:
    if count <= 0 or total_frames <= 0 or fps <= 0:
        return []
    if count == 1:
        mid = total_frames // 2
        return [FrameSpec(mid, mid / fps)]
    step = max(1, total_frames // count)
    out: List[FrameSpec] = []
    i = step // 2
    while len(out) < count and i < total_frames:
        out.append(FrameSpec(i, i / fps))
        i += step
    if len(out) < count and total_frames > 0:
        out.append(FrameSpec(total_frames - 1, (total_frames - 1) / fps))
    return out[:count]


def pick_by_timestamps(timestamps: Sequence[float], fps: float, total_frames: int) -> List[FrameSpec]:
    out: List[FrameSpec] = []
    for t in timestamps:
        if t < 0:
            continue
        idx = min(total_frames - 1, max(0, int(round(t * fps))))
        out.append(FrameSpec(idx, idx / fps))
    # Deduplicate by index while preserving order
    seen = set()
    uniq: List[FrameSpec] = []
    for f in out:
        if f.index not in seen:
            seen.add(f.index)
            uniq.append(f)
    return uniq

