import unittest

import numpy as np
import pandas as pd

from src.modelos import entradas, diferencia
from src.seleccion import candidatos, pliegues, optimizar


class SeleccionTemporal(unittest.TestCase):
    def setUp(self):
        t = pd.date_range("2025-12-01", periods=800, freq="h", tz="America/Bogota")
        self.corte = t[744]
        self.y = pd.Series(np.cos(np.arange(len(t))/4)+20, index=t, name="t")

    def test_pliegues(self):
        idx = self.y.index[48:744].delete(400)
        partes = list(pliegues(idx,self.corte))
        self.assertEqual(len(partes),3)
        for a,b in partes:
            self.assertLess(idx[a].max(),idx[b].min())
            self.assertLess(idx[b].max(),self.corte)
        self.assertTrue((sum(b.astype(int) for _,b in partes)<=1).all())
        with self.assertRaises(ValueError):
            list(pliegues(self.y.index,self.corte))

    def test_futuro_no_cambia_seleccion(self):
        def ejecutar(y):
            x = entradas(y)
            log = []
            pred,_ = optimizar("Lineal",x.iloc[48:744],y.iloc[48:744],
                               x.iloc[744:745],self.corte,log)
            return log,pred.item()
        nueva = self.y.copy()
        nueva.iloc[744:] += 100
        original = ejecutar(self.y)
        self.assertEqual(original,ejecutar(nueva))
        log = original[0]
        self.assertEqual(len(log),6)
        self.assertEqual(min(r[-2] for r in log),next(r[-2] for r in log if r[-1]))

    def test_ambas_etapas(self):
        y = self.y.where(self.y>20.5,0).rename("p1")
        x = entradas(y)
        log = []
        pred,p = optimizar("Lineal",x.iloc[48:744],y.iloc[48:744],
                           x.iloc[744:],self.corte,log)
        self.assertEqual({r[3] for r in log if r[-1]}, {"ocurrencia","intensidad"})
        self.assertTrue(((p>=0)&(p<=1)).all() and (pred>=0).all())
        self.assertLess(sum(log[-1][5:8]),sum(log[0][5:8]))

    def test_inclusion_de_los_controles(self):
        self.assertIn({"C":1.}, candidatos("Lineal",True))
        self.assertIn({"alpha":10.}, candidatos("Lineal",False))
        for clf in (False,True):
            self.assertIn({"min_samples_leaf":5,"max_features":"sqrt" if clf else 1.},
                          candidatos("Bosque",clf))

    def test_bootstrap_pareado(self):
        f = pd.DataFrame({"real":self.y,"error":self.y-20})
        np.testing.assert_allclose(diferencia(f,f),0)
        with self.assertRaises(ValueError):
            diferencia(f,f.iloc[1:])
