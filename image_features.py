"""Reproducible intensity features for ASCII PGM (P2) images."""
import argparse, json, statistics
from pathlib import Path

def encode(path):
    path = Path(path)
    if path.stat().st_size > 5_000_000:
        raise ValueError("PGM file exceeds 5 MB")
    words = " ".join(line.split("#", 1)[0] for line in path.read_text(encoding="ascii").splitlines()).split()
    if len(words) < 5 or words[0] != "P2":
        raise ValueError("Only ASCII PGM (P2) is supported")
    width, height, maximum = map(int, words[1:4])
    if not (1 <= width and 1 <= height and width * height <= 1_000_000 and 1 <= maximum <= 65535):
        raise ValueError("Invalid image dimensions or maximum")
    pixels = list(map(int, words[4:]))
    if len(pixels) != width * height or any(x < 0 or x > maximum for x in pixels):
        raise ValueError("Unexpected pixel count or range")
    values = [x / maximum for x in pixels]
    bins = [0] * 16
    for x in values:
        bins[min(15, int(x * 16))] += 1
    return {"schema_version": "1.0", "method": "pgm_intensity",
            "parameters": {"intensity_range": [0, 1], "histogram_bins": 16},
            "features": {"width": width, "height": height, "mean": statistics.mean(values),
                         "population_sd": statistics.pstdev(values), "histogram_counts": bins},
            "warnings": ["Intensity descriptors do not identify objects or diagnose images."]}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pgm", type=Path)
    print(json.dumps(encode(p.parse_args().pgm)))
