import unittest
import numpy as np
import pandas as pd
from src.anomalias import construir, eventos, medidas, racha


class Anomalias(unittest.TestCase):
    def setUp(self):
        t = pd.date_range("2026-03-01",periods=120,freq="min",tz="America/Bogota")
        self.d = pd.DataFrame(dict(codigo=35,calidad=1,p1=0.,p2=0.),index=t)

    def test_ceros_lluvia_y_noche(self):
        self.assertFalse(construir("35",self.d)[1].any().any())
        self.assertFalse(construir("6004",self.d.assign(radiacion=0.))[1].any().any())

    def test_racha_y_hueco(self):
        self.assertEqual(racha(pd.Series([1,1,np.nan,1])).tolist(),[1,2,0,1])

    def test_pulso_y_discrepancia(self):
        d = self.d.copy()
        d.loc[d.index[:5],"p1"] = .254
        r = construir("35",d)[1]
        self.assertEqual(r.canales.sum(),5)
        self.assertEqual(r.fijo.sum(),1)

    def test_sin_etiqueta_ni_futuro(self):
        a = construir("35",self.d)[0]
        d = self.d.assign(calidad=1511)
        d.loc[d.index[60:],"p1"] = 5
        b = construir("35",d)[0]
        pd.testing.assert_frame_equal(a.iloc[:30],b.iloc[:30])
        self.assertNotIn("calidad",b)

    def test_metricas(self):
        self.assertEqual(medidas([1,0,1,0],[0,1,1,0]),[1,1,1,1,.5,.5,.5])

    def test_episodio(self):
        d = self.d.copy()
        d.iloc[50:53] = np.nan
        x,r = construir("35",d)
        e = eventos("35",d,r,pd.DataFrame(dict(bosque=False),index=x.index))
        self.assertEqual(e.minutos.tolist(),[3])
        self.assertEqual(e.tipo.tolist(),["comunicación"])

    def test_seleccion_no_usa_etiquetas_externas(self):
        from src.anomalias import detectar
        idx = pd.date_range("2025-12-01","2026-05-01",freq="h",inclusive="left",
                            tz="America/Bogota")
        d = pd.DataFrame(dict(nivel=np.sin(np.arange(len(idx))),calidad=1),index=idx)
        d.loc[d.nivel>.9,"calidad"] = 151
        original = detectar("803",d,[])[0]
        d.loc[idx.month==4,"calidad"] = 2
        modificado = detectar("803",d,[])[0]
        pd.testing.assert_frame_equal(original.drop(columns="calidad"),
                                      modificado.drop(columns="calidad"))
