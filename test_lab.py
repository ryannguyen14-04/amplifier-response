import unittest
import analog


class TestLab(unittest.TestCase):
    def test_cutoff(self):
        gain, phase, clipped = analog.measure(1000)
        self.assertAlmostEqual(gain, 16.99, places=2)
        self.assertEqual(phase, -45)
        self.assertFalse(clipped)
        self.assertTrue(analog.measure(10)[2])
