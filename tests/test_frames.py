from vfc.frames import pick_uniform, pick_by_timestamps


def test_pick_uniform_basic():
    out = pick_uniform(4, 120, 30.0)
    assert len(out) == 4
    assert out[0].index < out[-1].index


def test_pick_by_timestamps_dedup():
    out = pick_by_timestamps([0.0, 0.01, 0.0], fps=25.0, total_frames=100)
    idxs = [o.index for o in out]
    assert len(idxs) == len(set(idxs))

