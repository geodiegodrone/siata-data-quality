"""Conversión de instantes y prueba solar. Coordenadas de referencia, no del sensor."""
import numpy as np
import pandas as pd

ZONA = "America/Bogota"


def colombia(indice, estacion):
    if indice.tz is None:
        indice = indice.tz_localize("UTC" if str(estacion) == "6004" else ZONA)
    return indice.tz_convert(ZONA)


def solar(t, lat=6.25, lon=-75.57):
    """Seno de elevación solar geométrica. Aproximación NOAA, tiempo civil COT."""
    hora = t.hour.to_numpy() + t.minute.to_numpy()/60
    g = 2*np.pi/365 * (t.dayofyear.to_numpy()-1 + (hora-12)/24)
    c, s = np.cos, np.sin
    e = 229.18*(.000075+.001868*c(g)-.032077*s(g)-.014615*c(2*g)-.040849*s(2*g))
    d = (.006918-.399912*c(g)+.070257*s(g)-.006758*c(2*g)+.000907*s(2*g)
         -.002697*c(3*g)+.00148*s(3*g))
    a = np.deg2rad(15*hora + e/4 + lon + 75 - 180)
    phi = np.deg2rad(lat)
    return s(phi)*s(d)+c(phi)*c(d)*c(a)


def comparar(r, temperatura):
    """Horas enteras, mismo soporte en todos los candidatos y sin circular datos."""
    x = pd.concat({i: r.shift(i) for i in range(-12,12)}, axis=1)
    x["t"] = temperatura
    x = x.dropna()
    elev = solar(x.index)
    x["sol"] = elev.clip(min=0)
    borde = pd.Timedelta(minutes=30)
    x["noche"] = np.maximum(solar(x.index-borde), solar(x.index+borde)) < np.sin(np.deg2rad(-6))
    for mes, g in x.groupby(x.index.to_period("M")):
        for i in range(-12,12):
            yield [str(mes), i, len(g), g[i].corr(g.sol), g[i].corr(g.t),
                   int(((g[i]>0) & g.noche).sum())]
