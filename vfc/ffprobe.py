from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from typing import Optional


@dataclass
class VideoMeta:
    width: int
    height: int
    fps: float
    frames: Optional[int]


def probe(path: str) -> VideoMeta:
    # This is a placeholder design; not executed here.
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-count_frames",
        "-show_entries",
        "stream=width,height,avg_frame_rate,nb_read_frames",
        "-of",
        "json",
        path,
    ]
    try:
        out = subprocess.check_output(cmd)
        data = json.loads(out)
        s = data["streams"][0]
        num, den = (s["avg_frame_rate"].split("/", 1) + ["1"])[:2]
        fps = float(num) / float(den)
        frames = int(s.get("nb_read_frames")) if s.get("nb_read_frames") else None
        return VideoMeta(width=int(s["width"]), height=int(s["height"]), fps=fps, frames=frames)
    except Exception:
        return VideoMeta(width=0, height=0, fps=0.0, frames=None)

