import unittest

import numpy as np
import pandas as pd

from src.relaciones import ajustar, angulo, hora, intervalo, medidas, pares


class Relaciones(unittest.TestCase):
    def test_cobertura(self):
        s = pd.Series(1., index=pd.date_range("2026-01-01", periods=120, freq="min"))
        s.iloc[:6] = np.nan
        self.assertEqual(hora(s).iloc[0], 1)
        self.assertTrue(np.isnan(hora(s, True).iloc[0]))
        self.assertEqual(hora(s, True).iloc[1], 60)
        s.iloc[6] = np.nan
        self.assertTrue(np.isnan(hora(s).iloc[0]))

    def test_circular(self):
        self.assertEqual(angulo(359, 1), 2)
        self.assertEqual(angulo(0, 180), 180)

    def test_rezago_con_hueco(self):
        x = pd.Series([1., 5, np.nan, 2, 7, 4])
        y = x.shift(1)
        self.assertEqual(medidas(pares(x, y, 1))[0], 4)
        self.assertAlmostEqual(medidas(pares(x, y, 1))[1], 1)
        self.assertAlmostEqual(medidas(pares(y, x, -1))[2], 1)

    def test_ciclo(self):
        idx = pd.date_range("2026-01-29", periods=144, freq="h")
        s = pd.Series(idx.hour + idx.month, index=idx)
        self.assertTrue(ajustar(s).eq(0).all())

    def test_bloques(self):
        idx = pd.date_range("2026-03-01", periods=240, freq="h")
        x = pd.Series(np.arange(len(idx), dtype=float), index=idx)
        np.testing.assert_allclose(intervalo(pares(x, -x)), [10, -1, -1])
