import unittest

from src.control import revisar, normalizar, datetime, MINUTO


class Control(unittest.TestCase):
    inicio = normalizar(datetime(2026, 1, 1))

    def fila(self, minuto, h=50, vv=1):
        return dict(fecha_hora=(self.inicio + minuto * MINUTO).isoformat(),
                    h=h, vv=vv, vv_max=1)

    def marcas(self, filas, n):
        return [flag for _, flag in revisar(filas, self.inicio, self.inicio + n * MINUTO)]

    def test_formato_y_conflicto(self):
        self.assertEqual(self.marcas([{}, self.fila(0), self.fila(0)], 2),
                         ["FORMATO", "DUPLICADO", "HUECO"])

    def test_limites_y_salto(self):
        self.assertEqual(self.marcas([self.fila(i, h) for i, h in
                                      enumerate([0, 2.12, 4.25, 101, 100])], 5),
                         ["SALTO_H", "RANGO_H"])

    def test_corte_por_ausencia(self):
        self.assertEqual(self.marcas([self.fila(0), self.fila(2, 99),
                                      self.fila(3, -999), self.fila(4, 1)], 5),
                         ["HUECO", "FALTA_H"])

    def test_persistencia(self):
        self.assertEqual(self.marcas([self.fila(i) for i in range(61)], 61),
                         ["PERSISTE_H"] * 2)

    def test_viento_independiente(self):
        self.assertEqual(self.marcas([self.fila(0, None, 2), self.fila(1, 50, None)], 2),
                         ["VIENTO", "FALTA_H", "FALTA_VIENTO"])

    def test_hueco_reinicia_persistencia(self):
        filas = [self.fila(i) for i in range(119) if i != 59]
        self.assertEqual(self.marcas(filas, 119), ["HUECO"])
        self.assertEqual(self.marcas([self.fila(i) for i in range(60)], 60),
                         ["PERSISTE_H"])
