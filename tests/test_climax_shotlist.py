import csv
from pathlib import Path
from statistics import mean, median

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[1] / "outputs/climax_shotlist_filmfour_2026-12-29.csv").open()))


def segment(name):
    return [r for r in ROWS if r["segment"] == name]


def test_shots_are_contiguous():
    for name in ("live_action", "animated_block"):
        rows = segment(name)
        for a, b in zip(rows, rows[1:]):
            assert a["end_s"] == b["start_s"]
        for r in rows:
            assert abs(float(r["end_s"]) - float(r["start_s"]) - float(r["duration_s"])) < 0.011


def test_reported_figures():
    live = [float(r["duration_s"]) for r in segment("live_action")]
    drawn = [float(r["duration_s"]) for r in segment("animated_block")]
    assert (len(live), round(mean(live), 2), round(median(live), 2)) == (102, 6.48, 3.62)
    assert (len(drawn), round(mean(drawn), 2), round(median(drawn), 2)) == (5, 5.23, 5.76)
    assert segment("live_action")[-1]["end_s"] == segment("animated_block")[0]["start_s"]
