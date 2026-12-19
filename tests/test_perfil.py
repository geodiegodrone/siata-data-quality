import unittest
from datetime import datetime, timedelta
from src.perfil import cobertura


class Cobertura(unittest.TestCase):
    def medir(self, datos, paso=60):
        inicio = datetime(2026, 1, 1)
        filas = [dict(codigo=c, fecha_hora=(inicio + timedelta(seconds=t)).isoformat(),
                      valor=v, calidad=151) for c, t, v in datos]
        return cobertura(filas, "35", inicio, inicio + timedelta(minutes=10), paso, {-999})

    def test_limites_y_duplicados(self):
        self.assertEqual(self.medir([(35, 0, 0), (35, 23, 2), (35, 600, 1),
                                     (35, -1, 2), (803, 120, 1)]), (1, 10, 10))

    def test_ausentes(self):
        self.assertEqual(self.medir([(35, i*60, v) for i, v in
                                     enumerate([-999, None, "", "nan", "inf"])]), (0, 10, 0))

    def test_cinco_minutos(self):
        self.assertEqual(self.medir([(35, 300, -1)], 300), (1, 2, 50))

    def test_periodo_incompleto(self):
        with self.assertRaises(ValueError):
            self.medir([], 180)
