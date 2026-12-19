import unittest
import numpy as np
import pandas as pd

from src.modelos import agregar, descomponer, entradas, estimar, intervalos, radio, validar


class Pronostico(unittest.TestCase):
    def setUp(self):
        t = pd.date_range("2025-12-01", "2026-05-01", freq="h",
                          inclusive="left", tz="America/Bogota")
        self.y = pd.Series(20+np.cos(np.arange(len(t))/4),index=t,name="t")

    def test_cobertura(self):
        t = pd.date_range("2026-01-01", periods=120, freq="min")
        s = pd.Series(1.,index=t,name="t")
        s.iloc[:6] = np.nan
        s.iloc[60:67] = np.nan
        self.assertEqual(agregar(s).count(),1)
        self.assertEqual(agregar(s.rename("p1")).count(),0)

    def test_reconstruccion(self):
        a,b,c = descomponer(self.y)
        self.assertTrue(np.allclose((a+b+c)[12:-12],self.y[12:-12]))

    def test_cambio_futuro(self):
        corte = pd.Timestamp("2026-02-16",tz=self.y.index.tz)
        nueva = self.y.copy()
        nueva.loc[corte:] += 50
        a,b = validar(self.y),validar(nueva)
        for f in (a,b):
            self.assertEqual(f.index.min().month,2)
            self.assertTrue((f.groupby("modelo").size()==2136).all())
        cols = ["pred","inf","sup","escala"]
        pd.testing.assert_frame_equal(a.loc[a.index<=corte,cols],b.loc[b.index<=corte,cols])

    def test_calibracion(self):
        self.assertEqual(radio(np.arange(1,11)),10)
        f = pd.DataFrame(dict(pred=[0.1],real=[1.],error=[.9],prob=[.2]))
        prev = pd.DataFrame(dict(error=[2.]*40+[0.]*500,prob=[.2]*40+[0.]*500))
        g = intervalos(f,prev,"p1")
        self.assertEqual(g.inf.iloc[0],0)
        self.assertTrue(g.cubre.iloc[0])
        self.assertFalse(g["global"].iloc[0])

    def test_periodo_seco(self):
        y = self.y * 0
        x = entradas(y)
        for nombre in ["Lineal","Bosque"]:
            pred,p = estimar(nombre,"p1",x,y,x.tail(2))
            self.assertTrue((pred==0).all() and (p==0).all())
