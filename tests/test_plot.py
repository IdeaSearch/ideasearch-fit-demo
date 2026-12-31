import unittest

import numpy as np

from src.core.fitting import FittingEngine


class PlotTests(unittest.TestCase):
    def test_named_features(self):
        engine = FittingEngine({"constant_map": {"pi": np.pi},
                                "fitter_params": {"variable_names": ["t", "A"]}})
        x = np.array([[1., 3.], [2., 4.]])
        np.testing.assert_allclose(engine.evaluate_expression("A*t+pi", x), [3+np.pi, 8+np.pi])

    def test_default_and_constant(self):
        engine = FittingEngine({"constant_map": {}})
        x = np.arange(3.)
        np.testing.assert_array_equal(engine.evaluate_expression("2*x1", x), [0, 2, 4])
        np.testing.assert_array_equal(engine.evaluate_expression("2", x), [2, 2, 2])

    def test_unknown_variable_does_not_draw_zero_curve(self):
        engine = FittingEngine({"constant_map": {}})
        with self.assertRaises(KeyError):
            engine.evaluate_expression("unknown", np.arange(3.))
