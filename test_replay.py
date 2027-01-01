import unittest
import subprocess
import random
import math
from reference import reference
from replay import measure
from waves import wave


class Replay(unittest.TestCase):
    def test_random(self):
        rng = random.Random(2027)
        for _ in range(100):
            rows = [(rng.randrange(-32768,32768),rng.randrange(-32768,32768))
                    for _ in range(rng.randrange(3,500))]
            got = measure(rows)
            for key,x in reference(rows).items():
                self.assertAlmostEqual(x,got[key],places=8)

    def test_phase(self):
        for lag in range(0,181,5):
            for third in (0,.25,.5,1):
                got = measure(wave(lag,third))
                p = math.cos(math.radians(lag))
                self.assertAlmostEqual(got['watts'],12*p,delta=.004)
                self.assertAlmostEqual(got['pf'],p/math.hypot(1,third),delta=.0005)

    def test_malformed(self):
        for data in ['','2,3\n','a,1\n','2,3\n2,32768\n','0,0\n1,1x\n']:
            self.assertEqual(subprocess.run(['./meter'],input=data,text=True).returncode,2)
