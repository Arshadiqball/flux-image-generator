import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import flux_image_generator as m
class T(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(m.job("a blue cup", 1024, 1024, 4, 7)["model"], "flux")
    def test_size(self):
        with self.assertRaises(ValueError):
            m.job("cup", 512, 600, 4, 1)
    def test_steps(self):
        with self.assertRaises(ValueError):
            m.job("cup", 512, 512, 20, 1)
