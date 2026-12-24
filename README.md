# Image Features

Turn a grayscale image into a small, reproducible set of numerical intensity descriptors. This is a lightweight starting point for scientific data analysis: the output is structured JSON that can be inspected, compared across images, or used in a downstream dashboard.

## Quick start

Requires **Python 3.12** and uses only the standard library. Run these commands from the repository root:

```bash
python image_features.py sample.pgm
python image_features.py sample.pgm | python -m json.tool
```

The included synthetic `sample.pgm` is a 2 × 2 image with intensities `0`, `85`, `170`, and `255`. The program normalizes them to `[0, 1]` and returns a JSON object with the schema version, method, parameters, features, and warnings. Its `features` object is:

```json
{
  "width": 2,
  "height": 2,
  "mean": 0.5,
  "population_sd": 0.37267799624996495,
  "histogram_counts": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
}
```

The histogram contains 16 **counts**, not fractions: their sum is the number of pixels. The descriptors summarize intensity, not image shape or object identity.

## Use your own image

Pass the path to an ASCII Portable Graymap (PGM, `P2`) file:

```bash
python image_features.py path/to/image.pgm
```

The parser validates the image dimensions, maximum intensity, pixel count, and pixel range. It supports images of up to 1,000,000 pixels, files no larger than 5,000,000 bytes, and declared maximum intensity values from 1 to 65,535. Other image formats (including binary `P5`, PNG, or JPEG) are not supported.

## Tests

```bash
python -m unittest discover -v
```

The test checks known normalized intensities and rejects an image with a missing pixel.

## Scope and attribution

These are simple intensity descriptors for exploratory analysis, not object detection, segmentation, or medical interpretation. Part of the private Scientific Dashboard prototype. Initial implementation is AI-assisted; automated tests are separate from authored contributions.
