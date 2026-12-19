"""Relaciones observadas en la rejilla local, sin imputación."""
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .eda import leer, locales, tabla

OUT = Path("parte2/relaciones")


def hora(s, lluvia=False):
    r = s.resample("h")
    return r.sum(min_count=60) if lluvia else r.mean().where(r.count() >= 54)


def ajustar(d):
    return d - d.groupby([d.index.month, d.index.hour]).transform("mean")


def angulo(a, b):
    return abs((a - b + 180) % 360 - 180)


def pares(x, y, k=0):
    return pd.concat([x, y.shift(-k)], axis=1).dropna()


def medidas(d):
    x, y = d.iloc[:, 0], d.iloc[:, 1]
    return [len(d), x.corr(y), x.corr(y, method="spearman")]


def intervalo(d, semilla=367):
    """Remuestrea días emparejados mediante sumas suficientes para Pearson."""
    x, y = d.to_numpy().T
    v = pd.DataFrame(np.column_stack([np.ones(len(x)), x, y, x*x, y*y, x*y]),
                     index=d.index).groupby(d.index.normalize()).sum().to_numpy()
    rng = np.random.default_rng(semilla)
    n, a, b, aa, bb, ab = v[rng.integers(len(v), size=(2000, len(v)))].sum(axis=1).T
    r = (n*ab-a*b) / np.sqrt((n*aa-a*a)*(n*bb-b*b))
    return [len(v), *np.quantile(r, [.025, .975])]


def main():
    m = locales(leer())
    w, p = m["367"], m["35"]
    d = pd.concat([hora(m[key][col], col in ("p1", "p2"))
                   for key, col in [("6004", "radiacion"), ("367", "t"),
                                    ("803", "nivel"), ("35", "p1"), ("35", "p2")]],
                  axis=1, join="inner")
    wet = p.loc[p.p1.gt(0) | p.p2.gt(0)]
    rows = [[label + " " + cols, *medidas(frame[cols.split()].dropna())]
            for label, frame, cols in [
                ("367", w, "t h"), ("367", w, "vv vv_max"),
                ("367", w, "t pr"), ("35", p, "p1 p2"),
                ("35_activos", wet, "p1 p2"), ("35_hora", d, "p1 p2")]]
    report = "# Estadísticos de D\n\n" + tabla("D1 · Pares", "Par n r ρ", rows)
    delta = angulo(w.dv, w.dv_max).where(w.vv > 0).dropna()
    report += tabla("D1 · Ángulo mínimo con viento", "n Mediana° P90°",
                    [[len(delta), delta.median(), delta.quantile(.9)]])
    rows = []
    for key, col in [("803", "nivel"), ("6004", "radiacion")]:
        f = m[key]
        for code, g in f.assign(salto=f[col].diff().abs()).groupby("calidad"):
            rows.append([key, int(code), g[col].count(), g[col].median(),
                         g.salto.count(), g.salto.median()])
    report += tabla("D1 · Calidad", "Serie Código n Mediana nΔ MedianaAbsΔ", rows)
    a = ajustar(d)
    rows, curves = [], []
    fig, axes = plt.subplots(3, 2, figsize=(10, 8), sharex=True, sharey=True)
    for ax, (x, y) in zip(axes.flat, combinations(d.columns[:4], 2)):
        for label, f in [("Original", d), ("Ajustada", a), ("Δ", d.diff())]:
            rows.append([x, y, label, *medidas(pares(f[x], f[y]))])
            if label == "Δ":
                continue
            points = [[x, y, label, k, *medidas(pares(f[x], f[y], k))]
                      for k in range(-6, 7)]
            curves.extend(points)
            ax.plot(range(-6, 7), [r[-2] for r in points], ".-", label=label)
        ax.set_title(f"{x}(t) · {y}(t + k)")
        ax.axhline(0, color="grey", lw=.7)
        ax.grid(alpha=.2)
    axes[0, 0].legend()
    fig.supxlabel("Desfase k (horas)")
    fig.supylabel("Pearson")
    fig.tight_layout()
    fig.savefig(OUT / "rezagos.png", dpi=150)
    plt.close(fig)
    report += tabla(f"D2–D4 · {len(d)} horas comunes", "X Y Serie n r ρ", rows)
    rows = []
    for x in ("p1", "p2"):
        for k in (0, 1, 2, 3):
            rows.append([x, k, *medidas(pares(d[x], d.nivel.diff(), k))])
    report += tabla("D2 · Lluvia y cambio de nivel", "Canal k n r ρ", rows)
    z = pares(a.radiacion, a.t, 1)
    z = z[z.index.hour.isin(range(7, 17))]
    rows = []
    for name, months in [("Exploración", [12, 1, 2]), ("Contraste", [3, 4]),
                         *[(str(i), [i]) for i in (12, 1, 2, 3, 4)]]:
        g = z[z.index.month.isin(months)]
        rows.append([name, *medidas(g), *intervalo(g)])
    report += tabla("D5 · Radiación y temperatura una hora después",
                    "Periodo n r ρ Días P2.5 P97.5", rows)
    report += tabla("Curvas completas", "X Y Serie k n r ρ", curves)
    (OUT / "resultados.md").write_text(report.rstrip()+"\n", encoding="utf8")


if __name__ == "__main__":
    main()
