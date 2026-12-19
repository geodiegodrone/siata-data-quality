"""Evaluación temporal de humedad relativa. Solo se imprimen agregados."""
import csv
import io
from collections import defaultdict
from datetime import datetime, timedelta
from math import ceil, isfinite
from zipfile import ZipFile

from .perfil import normalizar

MINUTO = timedelta(minutes=1)


def dominio(valor, minimo, maximo):
    return isfinite(valor) and minimo <= valor <= maximo


def cambios(serie, circular=False):
    for fecha, valor in serie.items():
        anterior = fecha - MINUTO
        if anterior in serie:
            salto = round(abs(valor - serie[anterior]), 8)
            yield fecha, abs((salto + 180) % 360 - 180) if circular else salto


def estado(fallos, total, indicador):
    if not 0 <= fallos <= total:
        raise ValueError("Conteos incompatibles")
    if total < 2:
        return "sin evaluación"
    verde, alerta = {"C": (1, 5), "V": (0, 1), "T": (1, 3)}[indicador]
    tolerancia = total * verde // 100
    if fallos <= tolerancia:
        return "aceptable"
    if fallos <= max(tolerancia + 1, total * alerta // 100):
        return "alerta"
    return "crítico"


def main():
    with ZipFile("data/datos_prueba_tecnica_SIATA.zip") as z:
        nombre = next(n for n in z.namelist() if "meteorologica_367" in n)
        serie = {}
        for fila in csv.DictReader(io.TextIOWrapper(z.open(nombre))):
            fecha = normalizar(datetime.fromisoformat(fila["fecha_hora"]))
            if fecha in serie or fecha.second or fecha.microsecond:
                raise ValueError("Revisar alineación de humedad")
            h = float(fila["h"])
            if isfinite(h) and h != -999:
                serie[fecha] = h
    corte = normalizar(datetime(2026, 1, 1))
    validos = {t: h for t, h in serie.items() if dominio(h, 0, 100)}
    print("Humedad válida", len(validos), "de", len(serie))
    base = sorted(s for t, s in cambios(validos) if t < corte)
    prueba = list(cambios({t: h for t, h in validos.items() if t >= corte}))
    for q in (0.99, 0.995, 0.999):
        limite = base[ceil(q * len(base)) - 1]
        horas = defaultdict(list)
        for t, salto in prueba:
            horas[t.replace(minute=0)].append(salto > limite)
        fallos = sum(sum(v) for v in horas.values())
        criticas = sum(estado(sum(v), len(v), "T") == "crítico" for v in horas.values())
        print(q, limite, len(base), len(prueba), fallos, 100*(1-fallos/len(prueba)), criticas)


if __name__ == "__main__":
    main()
