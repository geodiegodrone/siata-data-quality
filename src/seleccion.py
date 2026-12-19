"""Selección interna con ventanas de calendario y entrenamiento expansivo."""
from itertools import product

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def candidatos(nombre, clasificar):
    if nombre == "Lineal":
        return ([{"C": c} for c in (.001,.01,.1,1.,10.,100.)] if clasificar else
                [{"alpha": a} for a in (.01,.1,1.,10.,100.,1000.)])
    return [dict(min_samples_leaf=h, max_features=f)
            for h,f in product((2,5,15), ("sqrt",1.0))]


def construir(nombre, clasificar, parametros):
    if nombre == "Lineal":
        modelo = LogisticRegression(max_iter=1000, **parametros) if clasificar else Ridge(**parametros)
        return make_pipeline(StandardScaler(), modelo)
    clase = RandomForestClassifier if clasificar else RandomForestRegressor
    return clase(n_estimators=80, random_state=42, n_jobs=1, **parametros)


def pliegues(indice, corte):
    if not indice.is_monotonic_increasing or not indice.is_unique or indice.max() >= corte:
        raise ValueError("Historial fuera de orden o posterior al corte")
    semana = pd.Timedelta(days=7)
    for i in (3,2,1):
        inicio = corte - i*semana
        train = indice < inicio
        val = (indice >= inicio) & (indice < inicio + semana)
        if not train.any() or not val.any():
            raise ValueError("Pliegue sin datos")
        yield train, val


def ajustar(nombre, etapa, par, x, y, futuro):
    clasificar = etapa == "ocurrencia"
    if clasificar and y.nunique() == 1:
        return np.full(len(futuro), float(y.iloc[0]))
    if y.empty:
        return np.zeros(len(futuro))
    modelo = construir(nombre, clasificar, par).fit(x,y)
    if clasificar:
        return modelo.predict_proba(futuro)[:,1]
    pred = modelo.predict(futuro)
    return pred.clip(min=0) if y.name in ("p1","radiacion") else pred


def buscar(nombre, etapa, x, y, corte, registro):
    opciones = candidatos(nombre, etapa=="ocurrencia")
    errores = [[] for _ in opciones]
    for train, val in pliegues(y.index,corte):
        if etapa=="intensidad":
            train &= y.gt(0).to_numpy()
            val &= y.gt(0).to_numpy()
        objetivo = y.gt(0).astype(float) if etapa=="ocurrencia" else y
        for par, perdidas in zip(opciones, errores):
            if not val.any():
                perdidas.append(np.array([]))
                continue
            pred = ajustar(nombre, etapa, par, x[train], objetivo[train], x[val])
            perdidas.append((objetivo[val].to_numpy()-pred)**2)
    if not any(len(a) for a in errores[0]):
        raise ValueError("Sin observaciones de intensidad para seleccionar")
    medias = [np.concatenate(e).mean() for e in errores]
    mejor = int(np.argmin(medias))
    for i,(par, folds) in enumerate(zip(opciones,errores)):
        registro.append([y.name,corte.month,nombre,etapa,
                         ", ".join(f"{k}={v}" for k,v in par.items()),
                         *[len(e) for e in folds],
                         *[float(e.mean()) if len(e) else "—" for e in folds],
                         medias[i], "sí" if i==mejor else ""])
    return opciones[mejor]


def optimizar(nombre, x, y, futuro, corte, registro):
    if y.name != "p1":
        par = buscar(nombre,"cantidad",x,y,corte,registro)
        return ajustar(nombre,"cantidad",par,x,y,futuro), None
    c = buscar(nombre,"ocurrencia",x,y,corte,registro)
    r = buscar(nombre,"intensidad",x,y,corte,registro)
    prob = ajustar(nombre,"ocurrencia",c,x,y.gt(0).astype(float),futuro)
    wet = y > 0
    intensidad = ajustar(nombre,"intensidad",r,x[wet],y[wet],futuro)
    return prob*intensidad,prob
