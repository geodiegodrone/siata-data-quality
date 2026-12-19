"""Control por minuto para la estación 367. Solo se publican recuentos."""
import csv
import io
from collections import Counter
from datetime import datetime
from math import isfinite
from zipfile import ZipFile

from .indicadores import MINUTO, dominio
from .perfil import normalizar


def numero(valor):
    try:
        x = float(valor)
    except (ValueError, TypeError):
        return None
    return x if isfinite(x) and x != -999 else None


def revisar(filas, inicio, fin):
    """Una estación, horario local, ventana [inicio, fin)."""
    muestras = {}
    for fila in filas:
        try:
            t = normalizar(datetime.fromisoformat(fila["fecha_hora"]))
        except (KeyError, TypeError, ValueError):
            yield None, "FORMATO"
            continue
        if not inicio <= t < fin or t.second or t.microsecond:
            yield t, "FORMATO"
        elif t in muestras:
            muestras[t] = None
        else:
            muestras[t] = tuple(numero(fila.get(k)) for k in ("h", "vv", "vv_max"))

    anterior = None
    racha = 0
    t = inicio
    while t < fin:
        h = None
        if t not in muestras:
            yield t, "HUECO"
        elif muestras[t] is None:
            yield t, "DUPLICADO"
        else:
            h, media, maxima = muestras[t]
            if media is None or maxima is None:
                yield t, "FALTA_VIENTO"
            elif media > maxima:
                yield t, "VIENTO"
            if h is None:
                yield t, "FALTA_H"
            elif not dominio(h, 0, 100):
                yield t, "RANGO_H"
                h = None
            elif anterior is not None and round(abs(h - anterior), 8) > 2.12:
                yield t, "SALTO_H"
        racha = 0 if h is None else (racha + 1 if h == anterior else 1)
        if racha >= 60:
            yield t, "PERSISTE_H"
        anterior = h
        t += MINUTO


if __name__ == "__main__":
    inicio = normalizar(datetime(2026, 1, 1))
    fin = normalizar(datetime(2026, 5, 1))
    with ZipFile("data/datos_prueba_tecnica_SIATA.zip") as z:
        nombre = next(n for n in z.namelist() if "meteorologica_367" in n)
        filas = csv.DictReader(io.TextIOWrapper(z.open(nombre)))
        periodo = [f for f in filas if not f["fecha_hora"].startswith("2025-12-")]
        marcas = list(revisar(periodo, inicio, fin))
        print(Counter(flag for _, flag in marcas))
        persistentes = {t for t, flag in marcas if flag == "PERSISTE_H"}
        saturadas = {normalizar(datetime.fromisoformat(f["fecha_hora"]))
                     for f in periodo if numero(f["h"]) == 100}
        print("Persistencia a 100 %", len(persistentes & saturadas))
        print("Inicios de persistencia", sum(t - MINUTO not in persistentes
                                             for t in persistentes))
