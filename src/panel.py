"""Productos horarios de F. Ninguna fila original se publica."""
import json
from math import ceil

import numpy as np
import pandas as pd

from .eda import ANGLES, RAIN, leer, locales
from .prevision_panel import OUT

DOMINIO = {"h": (0, 100), "t": (-273.15, np.inf), "pr": (0, np.inf),
           **{k: (0, 360) for k in ANGLES},
           **{k: (0, np.inf) for k in RAIN | {"vv", "vv_max", "radiacion"}}}


def agregar(s):
    g = s.resample("h")
    if s.name in RAIN:
        return g.sum(min_count=60)
    if s.name in ANGLES:
        a = np.deg2rad(s)
        x = np.cos(a).resample("h").mean()
        y = np.sin(a).resample("h").mean()
        media = np.rad2deg(np.arctan2(y, x)) % 360
        return media.where((g.count() >= 54) & (np.hypot(x, y) > 1e-8))
    return g.mean().where(g.count() >= 54)


def indicadores(s):
    valido = s.where(s.between(*DOMINIO.get(s.name, (-np.inf, np.inf))))
    salto = valido.diff().abs().round(8)
    if s.name in ANGLES:
        salto = abs((salto + 180) % 360 - 180)
    base = salto[s.index.month == 12].dropna().sort_values()
    limite = float(base.iloc[ceil(.995 * len(base))-1]) if len(base) else 0
    salto = valido.where(s.index.year == 2026).diff().abs().round(8)
    if s.name in ANGLES:
        salto = abs((salto + 180) % 360 - 180)
    if not limite:
        salto[:] = np.nan
    return limite, pd.DataFrame({
        "faltan": s.isna(), "invalidos": s.notna() & valido.isna(),
        "pares": salto.notna(), "saltos": salto > limite,
    }).astype(int).resample("h").sum()


def main():
    datos = {}
    for k, d in locales(leer()).items():
        flags = d.calidad.where(d.calidad.ne(1)).resample("h").apply(
            lambda v: ",".join(map(str, sorted(v.dropna().astype(int).unique()))))
        variables = {}
        for nombre, s in d.drop(columns=["codigo", "calidad"]).items():
            limite, f = indicadores(s)
            f.insert(0, "valor", agregar(s))
            variables[nombre] = dict(limite=limite, dominio=nombre in DOMINIO,
                                     horas=json.loads(f.to_json(orient="values", double_precision=5)))
        datos[k] = dict(inicio=d.index[0].strftime("%Y-%m-%dT%H"),
                        flags=flags.tolist(), variables=variables)
    (OUT / "red.json").write_text(json.dumps(datos, separators=(",", ":"), allow_nan=False))


if __name__ == "__main__":
    main()
