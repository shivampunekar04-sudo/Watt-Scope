import unittest
from align import align
from waves import wave
from replay import measure


class Timing(unittest.TestCase):
    def test_overlap(self):
        for d in range(-10,11):
            rows = list(wave(count=160+abs(d),delay=d))
            clean = align(rows,d)
            self.assertEqual(len(clean),160)
            self.assertAlmostEqual(measure(clean)['watts'],6,delta=.002)

    def test_bounds(self):
        self.assertRaises(ValueError,align,list(wave()),159)
        self.assertRaises(ValueError,align,list(wave()),.5)
