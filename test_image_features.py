import tempfile, unittest
from pathlib import Path
from image_features import encode
class ImageTests(unittest.TestCase):
    def test_known_intensities_and_bad_input(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.pgm"
            p.write_text("P2\n2 1\n255\n0 255\n", encoding="ascii")
            f = encode(p)["features"]
            self.assertEqual(f["mean"], .5)
            self.assertEqual(sum(f["histogram_counts"]), 2)
            p.write_text("P2\n2 1\n255\n255\n", encoding="ascii")
            with self.assertRaises(ValueError):
                encode(p)
