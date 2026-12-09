import unittest
from math import exp
from decay import Observation, estimate
from scenario import fixture, run


class DecayTests(unittest.TestCase):
    def test_exact_independent_fixture_recovers_exchange(self):
        rows = [Observation(i,440+860*exp(-3*i/60)) for i in range(0,56,5)]
        fitted = estimate(rows,440,7)
        self.assertAlmostEqual(fitted["airChanges"],3)
        self.assertAlmostEqual(fitted["rmse"],0)

    def test_evaluation_does_not_leak_into_the_fit(self):
        clean, changed = [estimate(fixture(mode),420,7) for mode in ("decay","reentry")]
        self.assertEqual(clean["airChanges"],changed["airChanges"])
        self.assertLess(clean["rmse"],12)
        self.assertGreater(changed["rmse"],100)

    def test_constant_trace_is_unidentifiable(self):
        output = run({"mode":"stuck","train":"7"})
        self.assertEqual(output["metrics"][0][1],"No measurable decay")
        self.assertTrue(all(row[2] is None for row in output["table"]["rows"]))

    def test_invalid_reference_or_order(self):
        with self.assertRaises(ValueError):
            estimate(fixture("decay"),800,7)
        with self.assertRaises(ValueError):
            estimate(reversed(fixture("decay")),420,7)
