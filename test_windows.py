from windows import worst
from pathlib import Path
from waves import wave
from skew import sweep
import unittest


class Windows(unittest.TestCase):
    def test_leakage(self):
        self.assertLess(worst(80),.002)
        self.assertGreater(worst(60),1)

    def test_examples(self):
        self.assertEqual(Path('skew.csv').read_text().splitlines(),list(sweep()))
        self.assertEqual(Path('load.csv').read_text(),''.join(f'{v},{i}\n' for v,i in wave()))
