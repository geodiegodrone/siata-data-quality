import unittest
import numpy as np
import pandas as pd

from src.eda import centro, regular, huecos


class Exploracion(unittest.TestCase):
    def test_minuto_repetido_y_centinela(self):
        g = pd.date_range("2026-01-01", periods=3, freq="min")
        d = pd.DataFrame({"p1": [8, 2, -999]},
                         index=[g[0] + pd.Timedelta(seconds=15), g[0], g[2]])
        r = regular(d, g)
        self.assertEqual(r.p1.iloc[0], 2)
        self.assertEqual(r.p1.isna().sum(), 2)

    def test_huecos_extremos(self):
        g = pd.date_range("2026-01-01", periods=5, freq="min")
        s = pd.Series([True, True, False, False, True], index=g)
        self.assertEqual(huecos(s)["size"].tolist(), [2,1])
        self.assertTrue(huecos(s & False).empty)

    def test_lluvia_excluye_faltantes(self):
        s = pd.Series([0, .254, np.nan], name="p1")
        self.assertEqual(centro(s, [0,0,0]).iloc[0], 50)

    def test_direccion_circular(self):
        s = pd.Series([359,1,90,270], name="dv")
        r = centro(s,[0,0,1,1])
        self.assertLess(min(r[0],360-r[0]),1e-7)
        self.assertTrue(np.isnan(r[1]))
