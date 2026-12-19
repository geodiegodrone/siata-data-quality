import unittest
from datetime import datetime

from src.contraste import ROOT, alinear, informe, medir, verificar_eventos


class Contraste(unittest.TestCase):
    def test_publicacion(self):
        self.assertEqual(informe(), (ROOT / "ingenieria/contraste.md").read_text(encoding="utf8"))

    def test_prioridad_y_alcance(self):
        import json
        catalogo = json.loads((ROOT / "anomalias/eventos.json").read_text(encoding="utf8"))
        self.assertEqual(len(catalogo), 8047)
        for nivel, esperado in [("alta", 1172), ("media", 805), ("baja", 6070)]:
            self.assertEqual(sum(e["severidad"] == nivel for e in catalogo), esperado)
        self.assertTrue(all(e["motivo"] == "IF" for e in catalogo if e["severidad"] == "baja"))

    def test_extremos_inclusivos_y_dias(self):
        t = datetime(2026, 3, 1)
        filas = [(t.replace(hour=i), y, 1, 2, 3) for i, y in enumerate([0, 1, 3, 4])]
        self.assertEqual(medir(filas), (4, 1.5, 50, 1, 1, 1))

    def test_marca_anterior_no_indexa_el_final(self):
        red = {"803": {"inicio": "2026-01-01T00", "variables": {"nivel": {"horas": [[3]]}}}}
        pred = {"2025-12-31T23": {"inf": 1, "pred": 2, "sup": 3}}
        with self.assertRaisesRegex(ValueError, "rejilla"):
            list(alinear(red, "nivel", pred))

    def test_relevante_sin_hipotesis(self):
        for s in ("media", "alta"):
            with self.assertRaisesRegex(ValueError, "hipótesis"):
                verificar_eventos([{"severidad": s, "tipo": "indeterminada"}])
