video-frame-collage
====================

A small solo CLI that grabs frames from a video and lays them out as a static collage image (grid). Useful for quick previews, thumbnails, and sharing.

Goals
- Simple CLI: point at a video, choose grid size, get a PNG.
- No runtime requirements to execute here; code only.
- Modular so extraction/tiling can be tested independently.

Planned features
- Select N frames uniformly or by timestamps
- Grid layout with margins and background
- Output PNG or JPEG, optional scaling
- Seedable pseudo-random sampling
- Optional ffprobe integration for real metadata

License
- Personal project demo. No warranty.
