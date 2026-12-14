import unittest
from frame_gap import gaps


class TestFrames(unittest.TestCase):
    def test_groups(self):
        names = ["a004.EXR", "a1.exr", "a2.png", "b3.exr", "a3.txt"]
        self.assertEqual(list(gaps(names)), [("a#.exr", 2, 3)])

    def test_contiguous(self):
        self.assertEqual(list(gaps(["09.png", "9.png", "10.png"])), [])

    def test_sparse(self):
        self.assertEqual(list(gaps(["0.jpg", "1000000000.jpg"])),
                         [("#.jpg", 1, 999999999)])
