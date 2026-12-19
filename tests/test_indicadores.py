import unittest
from datetime import datetime

from src.indicadores import cambios, dominio, estado


class Indicadores(unittest.TestCase):
    def test_dominio(self):
        for h in (0, 100):
            self.assertTrue(dominio(h, 0, 100))
        for h in (-1, 101, float("nan")):
            self.assertFalse(dominio(h, 0, 100))

    def test_ventana_corta(self):
        for indicador in "CVT":
            self.assertEqual(estado(0, 60, indicador), "aceptable")
            self.assertEqual(estado(1, 60, indicador), "alerta")
        self.assertEqual(estado(2, 60, "V"), "crítico")
        self.assertEqual(estado(2, 60, "T"), "crítico")
        self.assertEqual(estado(3, 60, "C"), "alerta")
        self.assertEqual(estado(4, 60, "C"), "crítico")

    def test_sin_base(self):
        for n in (0, 1):
            self.assertEqual(estado(0, n, "V"), "sin evaluación")

    def test_diario(self):
        self.assertEqual(estado(14, 1440, "V"), "alerta")
        self.assertEqual(estado(15, 1440, "V"), "crítico")

    def test_hueco_y_angulo(self):
        a, b, c = [datetime(2026, 1, 1, 0, m) for m in (0, 1, 3)]
        self.assertEqual(list(cambios({a: 359, b: 1, c: 40}, True)), [(b, 2)])
