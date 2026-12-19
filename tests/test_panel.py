import json
import unittest

import numpy as np
import pandas as pd

from src.panel import agregar, indicadores, OUT


def serie(nombre, datos):
    return pd.Series(datos, name=nombre, index=pd.date_range("2025-12-31 23:00", periods=len(datos), freq="min"))


class Panel(unittest.TestCase):
    def test_direccion(self):
        a = agregar(serie("dv", [359, 1]*30+[90, 270]*30))
        self.assertLess(min(a.iloc[0], 360-a.iloc[0]), .001)
        self.assertTrue(np.isnan(a.iloc[1]))

    def test_lluvia(self):
        a = agregar(serie("p2", [0]*60+[0]*59+[np.nan]))
        self.assertEqual(a.iloc[0], 0)
        self.assertTrue(np.isnan(a.iloc[1]))

    def test_salto_no_cruza_corte_ni_invalido(self):
        limite, f = indicadores(serie("h", [10, 11]*30+[90, 110, 80, 82]))
        self.assertEqual(limite, 1)
        self.assertEqual(f.iloc[-1].tolist(), [0, 1, 1, 1])

    def test_integracion(self):
        red = json.loads((OUT / "red.json").read_text())
        self.assertEqual(red["6004"]["inicio"], "2025-11-30T19")
        for v, n in dict(t=2131, nivel=2113, radiacion=2026, p1=2125).items():
            f = json.loads((OUT / (v+".json")).read_text())
            self.assertEqual(len(f), n)
            self.assertTrue(f and all(r["inf"] <= r["pred"] <= r["sup"] for r in f.values()))
