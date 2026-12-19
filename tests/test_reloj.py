import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from src.eda import leer, locales
from src.reloj import colombia, comparar, solar


class Reloj(unittest.TestCase):
    def test_limites_e_idempotencia(self):
        t = pd.DatetimeIndex(["2025-12-01 00:00","2026-04-30 23:59"])
        cot = colombia(t, "6004")
        self.assertEqual(list(cot.strftime("%F %R")), ["2025-11-30 19:00","2026-04-30 18:59"])
        self.assertTrue(colombia(cot, 6004).equals(cot))
        for k in [35,367,803]:
            self.assertTrue(colombia(t, k).tz_localize(None).equals(t))

    def test_sol_equinoccio(self):
        t = pd.DatetimeIndex(["2026-03-20 00:00","2026-03-20 12:00"])
        noche, dia = solar(t)
        self.assertLess(noche,-.95)
        self.assertGreater(dia,.95)

    def test_recuperar_desfase(self):
        t = pd.date_range("2026-02-01 00:30",periods=240,freq="h")
        y = pd.Series(np.maximum(solar(t),0),index=t)
        filas = list(comparar(y.shift(3),y))
        self.assertEqual(len(filas),24)
        self.assertEqual(max(filas,key=lambda f:f[3])[1],-3)
        self.assertEqual(len({f[2] for f in filas}),1)

    @unittest.skipUnless(Path("data/datos_prueba_tecnica_SIATA.zip").exists(), "requiere ZIP original")
    def test_integracion_archivos(self):
        series = locales(leer())
        r = series["6004"].radiacion
        self.assertEqual(r.count(),214823)
        self.assertEqual(r.groupby(r.index.hour).mean().idxmax(),12)
        self.assertEqual((r[(r.index.hour>=20)|(r.index.hour<4)]>0).sum(),0)
        base = pd.concat([s.codigo for s in series.values()],axis=1,join="inner")
        self.assertEqual(len(base),217140)
        self.assertTrue(base.index.is_unique)
        self.assertEqual(r.isna().sum(),2617)
