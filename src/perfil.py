"""Perfil agregado de los archivos de evaluación, en hora del archivo."""
import csv
import hashlib
import io
import math
from datetime import datetime, timedelta
from zipfile import ZipFile

HUELLAS = {"367": "be842695ed19", "803": "2599ff306a22",
           "6004": "f5ca2bdc6485", "35": "423eddaa1be6"}


def cobertura(filas, codigo, inicio, fin, segundos, centinelas=()):
    """Intervalos semiabiertos anclados en inicio. Una variable por llamada."""
    paso = timedelta(seconds=segundos)
    if segundos <= 0 or fin <= inicio or (fin - inicio) % paso:
        raise ValueError("Se requieren intervalos completos y positivos")
    esperados = (fin - inicio) // paso
    disponibles = set()
    for fila in filas:
        if str(fila["codigo"]) != str(codigo):
            continue
        fecha = datetime.fromisoformat(fila["fecha_hora"])
        if not inicio <= fecha < fin:
            continue
        try:
            valor = float(fila["valor"])
        except (TypeError, ValueError):
            continue
        if math.isfinite(valor) and valor not in centinelas:
            disponibles.add((fecha - inicio) // paso)
    return len(disponibles), esperados, 100 * len(disponibles) / esperados


def main():
    with ZipFile("data/datos_prueba_tecnica_SIATA.zip") as archivo:
        pendientes = HUELLAS.copy()
        for nombre in archivo.namelist():
            datos = archivo.read(nombre)
            lector = csv.DictReader(io.StringIO(datos.decode("utf-8-sig")))
            filas = list(lector)
            codigo = filas[0]["codigo"]
            if not hashlib.sha256(datos).hexdigest().startswith(pendientes.pop(codigo)):
                raise ValueError(f"Revisar integridad de {nombre}")
            print(codigo, len(filas), "filas")
            if codigo == "35":
                print("Centinelas simultáneos", sum(float(r["p1"]) == float(r["p2"]) == -999 for r in filas))
            for variable in lector.fieldnames:
                if variable in ("codigo", "fecha_hora", "calidad"):
                    continue
                serie = (dict(codigo=r["codigo"], fecha_hora=r["fecha_hora"],
                              valor=r[variable], calidad=r["calidad"]) for r in filas)
                n, total, pct = cobertura(serie, codigo, datetime(2025, 12, 1),
                                         datetime(2026, 5, 1), 60, {-999})
                print(f"{variable} {n}/{total} ({pct:.4f} %)")
        if pendientes:
            raise ValueError(f"Estaciones ausentes: {pendientes}")


if __name__ == "__main__":
    main()
