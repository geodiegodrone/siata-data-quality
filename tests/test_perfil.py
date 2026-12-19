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

    def test_fecha_invalida(self):
        inicio = datetime(2026, 1, 1)
        with self.assertRaisesRegex(ValueError, "Fecha inválida"):
            cobertura([dict(codigo=35, fecha_hora="2026-02-31", valor=1)],
                      35, inicio, inicio + timedelta(minutes=1), 60)

    def test_utc_y_local(self):
        inicio = datetime(2026, 1, 1)
        filas = [dict(codigo=35, fecha_hora=t, valor=0) for t in
                 ("2026-01-01T05:00:00Z", "2026-01-01T00:00:00")]
        self.assertEqual(cobertura(filas, 35, inicio,
                                   inicio + timedelta(minutes=2), 60), (1, 2, 50))
