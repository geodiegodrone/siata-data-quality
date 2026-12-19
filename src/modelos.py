"""Pronósticos horarios retrospectivos con parámetros congelados por mes."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .seleccion import optimizar
from .eda import leer, locales, tabla

OUT = Path("parte2/modelos")
CAMPOS = {"t": "367", "nivel": "803", "radiacion": "6004", "p1": "35"}
MODELOS = ["Base", "Lineal", "Bosque"]


def agregar(s):
    g = s.resample("h")
    if s.name == "p1":
        return g.sum(min_count=60)
    return g.mean().where(g.count() >= 54)


def horarios():
    m = locales(leer())
    return pd.concat([agregar(m[k][v]) for v,k in CAMPOS.items()], axis=1, join="inner")


def descomponer(y):
    # Diagnóstico retrospectivo, nunca entra en X.
    tendencia = y.rolling(25, center=True, min_periods=20).mean()
    perfil = (y - tendencia).groupby(y.index.hour).transform("mean")
    ciclo = perfil - perfil.mean()
    return tendencia, ciclo, y - tendencia - ciclo


def entradas(y):
    x = pd.DataFrame({f"lag{i}": y.shift(i) for i in (1,2,3,24,48)}, index=y.index)
    fase = y.index.hour * np.pi / 12
    for i in (1,2):
        x[f"sin{i}"] = np.sin(i*fase)
        x[f"cos{i}"] = np.cos(i*fase)
    return x


def estimar(nombre, variable, x, y, futuro):
    lluvia = variable == "p1"
    if nombre == "Base":
        if lluvia:
            return np.zeros(len(futuro)), np.zeros(len(futuro))
        return futuro["lag24" if variable == "radiacion" else "lag1"].to_numpy(), None
    params = dict(n_estimators=80, min_samples_leaf=5, random_state=42, n_jobs=1)
    if nombre == "Lineal":
        reg = make_pipeline(StandardScaler(), Ridge(alpha=10))
        clf = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    else:
        reg = RandomForestRegressor(**params)
        clf = RandomForestClassifier(**params)
    prob = None
    if lluvia:
        activo = y > 0
        if not activo.any():
            return np.zeros(len(futuro)), np.zeros(len(futuro))
        prob = (np.ones(len(futuro)) if activo.all() else
                clf.fit(x, activo).predict_proba(futuro)[:,1])
        x, y = x.loc[activo], y.loc[activo]
    pred = reg.fit(x,y).predict(futuro)
    if lluvia or variable == "radiacion":
        pred = pred.clip(min=0)
    return (pred * prob if lluvia else pred), prob


def radio(errores):
    n = len(errores)
    if n < 9:
        raise ValueError("Calibración insuficiente")
    return np.sort(np.abs(errores))[int(np.ceil(.9*(n+1)))-1]


def intervalos(f, previo, variable):
    q = radio(previo.error)
    f["global"] = f.error.abs() <= q
    f["radio"] = q
    if variable in ("radiacion", "p1"):
        def grupo(datos):
            if variable == "radiacion":
                return (datos.index.hour >= 7) & (datos.index.hour < 17)
            return datos.prob >= .1
        for grupo_id in (False, True):
            base = previo.loc[grupo(previo) == grupo_id, "error"]
            if len(base) >= 40:
                f.loc[grupo(f) == grupo_id, "radio"] = radio(base)
    f["inf"] = f.pred - f.radio
    if variable in ("radiacion", "p1"):
        f["inf"] = f.inf.clip(lower=0)
    f["sup"] = f.pred + f.radio
    f["cubre"] = f.real.between(f.inf, f.sup)
    return f


def validar(y, registro=None):
    x = entradas(y)
    elegible = x.notna().all(axis=1) & y.notna()
    resultados = []
    previos = {}
    for mes in (1,2,3,4):
        inicio = pd.Timestamp(2026,mes,1,tz=y.index.tz)
        train = elegible & (y.index < inicio)
        test = elegible & (y.index >= inicio) & (y.index < inicio + pd.offsets.MonthBegin())
        escala = y.loc[y.index < inicio].diff().abs().mean()
        if not escala > 0:
            raise ValueError("MASE sin escala")
        for nombre in MODELOS:
            if registro is None or nombre == "Base":
                pred, p = estimar(nombre,y.name,x[train],y[train],x[test])
            else:
                pred, p = optimizar(nombre,x[train],y[train],x[test],inicio,registro)
            f = pd.DataFrame({"real":y[test],"pred":pred,"modelo":nombre,"escala":escala,
                              "n_train":train.sum(),"variable":y.name})
            f["error"] = f.real - f.pred
            if p is not None:
                f["prob"] = p
            if mes > 1:
                resultados.append(intervalos(f,previos[nombre],y.name))
            previos[nombre] = f
    return pd.concat(resultados)


def metricas(f):
    return [len(f), f.error.abs().mean(), np.sqrt((f.error**2).mean()),
            (f.error.abs()/f.escala).mean(), 100*f["global"].mean(), 100*f.cubre.mean(), (f.sup-f.inf).mean()]


def informe(datos, pron):
    diag, resumen, mensual, lluvia, extremos = [], [], [], [], []
    for v,y in datos.items():
        _, ciclo, resid = descomponer(y)
        for m, g in y.groupby(y.index.month, sort=False):
            diag.append([v,m,g.size,g.count(),g.mean(),g.std(),g.autocorr(1),g.autocorr(24),
                         ciclo.max()-ciclo.min(),resid.loc[g.index].autocorr(24)])
        for nombre in MODELOS:
            f = pron[(pron.variable==v)&(pron.modelo==nombre)]
            resumen.append([v,nombre,*metricas(f)])
            for m,g in f.groupby(f.index.month):
                mensual.append([v,nombre,m,g.n_train.iloc[0],g.escala.iloc[0],*metricas(g)])
            if v == "p1":
                lluvia.append([nombre, (f.real>0).sum(), ((f.prob-(f.real>0).astype(float))**2).mean(),
                               f.loc[f.real>0,"error"].abs().mean(),100*f.loc[f.real>0,"global"].mean(),100*f.loc[f.real>0,"cubre"].mean()])
            if v != "p1":
                sel = {"t": f.real>25, "nivel": f.real>100,
                       "radiacion": (f.index.hour>=7)&(f.index.hour<17)}[v]
                extremos.append([v,nombre,*metricas(f[sel])])
    campos = "N MAE RMSE MASE Global_% Cobertura_% Ancho"
    texto = "# Evaluación a una hora · febrero a abril de 2026\n\n"
    texto += tabla("Evaluación conjunta","Variable Método "+campos,resumen)
    texto += tabla("Condiciones de interés","Variable Método "+campos,extremos)
    texto += tabla("Precipitación","Método Horas_con_lluvia Brier MAE_húmedo Global_húmeda_% Cobertura_húmeda_%",lluvia)
    texto += tabla("Detalle por mes","Variable Método Mes N_ajuste Escala "+campos,mensual)
    texto += tabla("Diagnóstico temporal","Variable Mes Horas Válidas Media DE r1 r24 Amplitud_diaria_global r24_residuo",diag)
    (OUT/"resultados.md").write_text(texto.rstrip()+"\n")


def graficas(datos, pron):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates

    nombres = ["Temperatura · °C", "Nivel · escala original", "Radiación · W/m²", "P1 · mm/h"]
    fig, axs = plt.subplots(4,3,figsize=(13,8), layout="constrained")
    for fila, (v,y), etiqueta in zip(axs,datos.items(),nombres):
        tendencia, ciclo, resid = descomponer(y)
        fila[0].plot(tendencia.resample("D").mean(),color="#006e69")
        fila[0].set_title(etiqueta,loc="left",weight="bold")
        fila[1].plot(ciclo.groupby(ciclo.index.hour).mean(),color="#b45712")
        fila[1].set_xticks([0,6,12,18,23])
        fila[2].plot(resid.resample("D").std(),color="#374e84")
        for ax in (fila[0],fila[2]):
            ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%y",tz=y.index.tz))
            ax.xaxis.set_major_locator(mdates.MonthLocator(tz=y.index.tz))
    for ax, titulo in zip(axs[-1],["Tendencia suavizada · media diaria","Componente por hora COT","Dispersión diaria del residuo"]):
        ax.set_xlabel(titulo)
    fig.suptitle("Descomposición aditiva · diciembre 2025 a abril 2026",weight="bold",fontsize=16)
    fig.savefig(OUT/"componentes.png",dpi=130)
    plt.close(fig)

    fig, axs = plt.subplots(2,2,figsize=(12,6),layout="constrained")
    for ax,v,nombre,metodo in zip(axs.flat,CAMPOS,nombres,["Lineal","Base","Bosque","Bosque"]):
        f = pron[(pron.variable==v)&(pron.modelo==metodo)]
        idx = pd.date_range("2026-03-11",periods=168,tz=datos.index.tz,freq="h")
        f = f.reindex(idx)
        ax.fill_between(idx,f.inf,f.sup,color="#a5d8da",label="Intervalo nominal 90 %")
        ax.plot(idx,f.pred,color="#00746b",label="Pronóstico")
        ax.plot(idx,f.real,color="#943c13",lw=1.2,label="Observado")
        ax.set_title(nombre+"  /  "+metodo,loc="left")
        ax.set_xticks(idx[::24],idx[::24].strftime("%d"))
        ax.grid(axis="y",alpha=.2)
    fig.suptitle("Una hora adelante · 11 a 17 de marzo de 2026 · COT",weight="bold",fontsize=15)
    axs.flat[0].legend(fontsize=8,ncol=3,loc="upper center",bbox_to_anchor=(1,-.1))
    fig.savefig(OUT/"pronosticos.png",dpi=130)
    plt.close(fig)


def diferencia(fijo, nuevo):
    """Bootstrap pareado de bloques móviles de 168 horas, incluidos huecos."""
    if not fijo.real.equals(nuevo.real):
        raise ValueError("Las muestras no son comparables")
    a = pd.concat([fijo.error**2,nuevo.error**2],axis=1).asfreq("h").to_numpy()
    bloques = np.lib.stride_tricks.sliding_window_view(a,168,axis=0)
    rng = np.random.default_rng(42)
    sel = rng.integers(len(bloques),size=(2000,int(np.ceil(len(a)/168))))
    suma = np.nansum(bloques,axis=2)[sel].sum(axis=1)
    n = np.isfinite(bloques).sum(axis=2)[sel].sum(axis=1)
    rmse = np.sqrt(suma/n)
    return np.quantile(rmse[:,1]-rmse[:,0],[.025,.975])


def auditoria(datos, pron, registro):
    campos = "Variable Mes Familia Etapa Parámetros N1 N2 N3 Pérdida1 Pérdida2 Pérdida3 Media Elegido"
    texto = "# Validación interna · pérdida cuadrática o Brier\n\n"
    texto += tabla("Ganadores por corte",campos,[r for r in registro if r[-1]])
    texto += tabla("Búsqueda completa",campos,registro)
    (OUT/"busqueda.md").write_text(texto.rstrip()+"\n")
    pares, agua = [], []
    for v,y in datos.items():
        anterior = validar(y)
        for modelo in MODELOS[1:]:
            a = anterior[anterior.modelo==modelo]
            b = pron[(pron.variable==v)&(pron.modelo==modelo)]
            ia, ib = metricas(a), metricas(b)
            pares.append([v,modelo,len(a),ia[1],ib[1],ia[2],ib[2],ib[2]-ia[2],*diferencia(a,b)])
            if v == "p1":
                for version,f in [("Fijo",a),("CV",b)]:
                    agua.append([modelo,version,((f.prob-(f.real>0).astype(float))**2).mean(),
                                 f.loc[f.real>0,"error"].abs().mean()])
    texto = "# Comparación externa pareada · febrero a abril\n\n"
    texto += tabla("Diferencia de RMSE (CV menos fijo) e intervalo de remuestreo al 95 %",
                   "Serie Familia N MAE_fijo MAE_CV RMSE_fijo RMSE_CV Diferencia P2.5 P97.5",pares)
    texto += tabla("Lluvia", "Familia Versión Brier MAE_húmedo",agua)
    (OUT/"comparacion.md").write_text(texto.rstrip()+"\n")


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    datos = horarios()
    registro = []
    pron = pd.concat([validar(y,registro) for _,y in datos.items()])
    auditoria(datos,pron,registro)
    informe(datos,pron)
    graficas(datos,pron)
    from .prevision_panel import guardar
    guardar(pron)
    return datos, pron


if __name__ == "__main__":
    main()
