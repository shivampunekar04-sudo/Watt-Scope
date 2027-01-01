from spectrum import phasor
from waves import wave
from math import degrees
from cmath import phase
import unittest


class Spectrum(unittest.TestCase):
    def test_components(self):
        for lag in (0,30,60,90):
            rows = list(wave(lag))
            self.assertAlmostEqual(degrees(phase(phasor(rows,1))),-lag,delta=.02)
            for h,amps in [(1,1),(2,0),(3,.5)]:
                self.assertAlmostEqual(abs(phasor(rows,h)),amps,delta=.0003)

    def test_invalid(self):
        self.assertRaises(ValueError,phasor,list(wave(count=79)),1)
        self.assertRaises(ValueError,phasor,list(wave()),40)
