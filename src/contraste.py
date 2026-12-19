"""Verificación de la entrega pública sin ZIP ni dependencias de análisis."""
from collections import Counter
from datetime import datetime
import json
from math import isclose
from pathlib import Path
from statistics import mean

ROOT = Path("parte2")
PANEL = ROOT / "panel"
CASOS = {
    "t": ("367", "Lineal", "Temperatura > 25 °C", lambda h, y: y > 25),
    "nivel": ("803", "Base", "Nivel > 100", lambda h, y: y > 100),
    "radiacion": ("6004", "Bosque", "Radiación 07–16 h", lambda h, y: 7 <= h < 17),
    "p1": ("35", "Bosque", "Lluvia P1 > 0", lambda h, y: y > 0),
}


def comprobar(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def cargar(ruta):
    return json.loads(ruta.read_text(encoding="utf8"))


def alinear(red, variable, pron):
    d = red[CASOS[variable][0]]
    inicio = datetime.fromisoformat(d["inicio"])
    horas = d["variables"][variable]["horas"]
    for marca, valores in sorted(pron.items()):
        t = datetime.fromisoformat(marca)
        i, resto = divmod((t - inicio).total_seconds(), 3600)
        comprobar(not resto and 0 <= i < len(horas), f"Hora fuera de rejilla {marca}")
        y = horas[int(i)][0]
        a, p, b = (valores[k] for k in ("inf", "pred", "sup"))
        comprobar(y is not None and a <= p <= b, f"Intervalo o dato inválido {marca}")
        yield t, y, a, p, b


def medir(filas):
    comprobar(len(filas) > 0, "Serie vacía")
    debajo = sum(y < a for _, y, a, _, _ in filas)
    encima = sum(y > b for _, y, _, _, b in filas)
    n = len(filas)
    return (n, mean(abs(y-p) for _, y, _, p, _ in filas),
            100*(n-debajo-encima)/n, debajo, encima, len({t.date() for t, *_ in filas}))


def referencia(texto, grupo, prefijo):
    bloque = texto.split("## " + grupo + "\n", 1)[1].split("\n## ", 1)[0]
    filas = [[s.strip() for s in linea.split("|")[1:-1]]
             for linea in bloque.splitlines() if linea.startswith("|")]
    fila, = [f[len(prefijo):] for f in filas if f[:len(prefijo)] == prefijo]
    if grupo == "Precipitación":
        return int(fila[0]), float(fila[2]), float(fila[4])
    return int(fila[0]), float(fila[1]), float(fila[5])


def verificar_eventos(eventos):
    tipos = {"sensor", "evento físico", "configuración", "comunicación"}
    conteo = Counter()
    for e in eventos:
        s, tipo = e["severidad"], e["tipo"]
        comprobar(s in {"alta", "media", "baja"}, "Severidad desconocida")
        comprobar(tipo in tipos or (tipo == "indeterminada" and s == "baja"),
                  "Episodio relevante sin hipótesis")
        conteo[s, tipo] += 1
    return conteo


def informe():
    red = cargar(PANEL / "red.json")
    texto = (ROOT / "modelos/resultados.md").read_text(encoding="utf8")
    lineas = ["# Contraste del tablero con B y C", "",
              "Los dos últimos conteos indican horas con observación fuera del intervalo. "
              "Por encima significa que el límite superior subestimó la observación.", "",
              "| Serie | Horas | Días distintos | MAE | Cobertura % | Por debajo | Por encima |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for v, (_, modelo, nombre, filtro) in CASOS.items():
        total = list(alinear(red, v, cargar(PANEL / (v + ".json"))))
        tramo = [r for r in total if filtro(r[0].hour, r[1])]
        for etiqueta, filas, grupo in [
            (v + " · total", total, "Evaluación conjunta"),
            (nombre, tramo, "Precipitación" if v == "p1" else "Condiciones de interés")
        ]:
            n, mae, c, bajo, alto, dias = medir(filas)
            ref = referencia(texto, grupo, [modelo] if grupo == "Precipitación" else [v, modelo])
            comprobar(n == ref[0] and isclose(mae, ref[1], abs_tol=1e-5, rel_tol=1e-6)
                      and isclose(c, ref[2], abs_tol=1e-5), "Diferencia en " + etiqueta)
            lineas.append(f"| {etiqueta} | {n} | {dias} | {mae:.5f} | {c:.2f} | {bajo} | {alto} |")
    conteo = verificar_eventos(cargar(ROOT / "anomalias/eventos.json"))
    lineas += ["", "## Episodios por hipótesis", "",
               "| Tipo | Alta | Media | Baja |", "|---|---:|---:|---:|"]
    for tipo in sorted({t for _, t in conteo}):
        lineas.append(f"| {tipo} | {conteo['alta',tipo]} | {conteo['media',tipo]} | {conteo['baja',tipo]} |")
    return "\n".join(lineas) + "\n"


def verificar_publicacion():
    salida = informe()
    archivo = ROOT / "ingenieria/contraste.md"
    comprobar(archivo.read_text(encoding="utf8") == salida, "Contraste publicado desactualizado")
    return salida


if __name__ == "__main__":
    print(verificar_publicacion(), end="")
