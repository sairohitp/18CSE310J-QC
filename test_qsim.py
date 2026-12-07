import math
import unittest

from qsim import Circuit


class SimulatorTest(unittest.TestCase):
    def test_x_flips_qubit(self):
        self.assertEqual(Circuit(1).apply("X", 0).probabilities(), {"1": 1.0})

    def test_hadamard_gives_even_split(self):
        p = Circuit(1).apply("H", 0).probabilities()
        self.assertAlmostEqual(p["0"], 0.5)
        self.assertAlmostEqual(p["1"], 0.5)

    def test_h_twice_is_identity(self):
        p = Circuit(1).apply("H", 0).apply("H", 0).probabilities()
        self.assertAlmostEqual(p["0"], 1.0)

    def test_bell_state(self):
        p = Circuit(2).apply("H", 0).cnot(0, 1).probabilities()
        self.assertEqual(set(p), {"00", "11"})
        self.assertAlmostEqual(sum(p.values()), 1.0)

    def test_measure_counts_add_up(self):
        counts = Circuit(2).apply("H", 0).cnot(0, 1).measure(shots=500, seed=1)
        self.assertEqual(sum(counts.values()), 500)

    def test_bad_qubit(self):
        with self.assertRaises(IndexError):
            Circuit(1).apply("X", 3)

    def test_state_stays_normalised(self):
        c = Circuit(3).apply("H", 0).apply("T", 0).apply("Y", 1).cnot(0, 2)
        self.assertTrue(math.isclose(sum(abs(a) ** 2 for a in c.state), 1.0))


if __name__ == "__main__":
    unittest.main()
