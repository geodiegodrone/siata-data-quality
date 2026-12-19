"""Perfil y comparación por minuto. Salidas exclusivamente agregadas."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

from .perfil import HUELLAS
from .reloj import colombia, comparar

OUT = Path("parte2/eda")
GRID = pd.date_range("2025-12-01", "2026-05-01", freq="min", inclusive="left")
MESES = GRID.to_period("M")
DIAS = GRID.normalize()
ANGLES = {"dv", "dv_max"}
RAIN = {"p", "p1", "p2"}


def leer(ruta="data/datos_prueba_tecnica_SIATA.zip"):
    series = {}
    with ZipFile(ruta) as z:
        for nombre in z.namelist():
            b = z.read(nombre)
            d = pd.read_csv(BytesIO(b), parse_dates=["fecha_hora"], index_col="fecha_hora")
            k = str(d.codigo.iloc[0])
            if k in series or not d.codigo.eq(int(k)).all() or not sha256(b).hexdigest().startswith(HUELLAS[k]):
                raise ValueError(f"Revisar identidad o integridad de {nombre}")
            series[k] = d
    if set(series) != set(HUELLAS):
        raise ValueError("Faltan estaciones")
    return series


def tabla(titulo, cabecera, filas):
    lineas = ["## " + titulo, "", "| " + " | ".join(cabecera.split()) + " |",
              "|" + "---|" * len(cabecera.split())]
    for fila in filas:
        assert len(fila) == len(cabecera.split())
        lineas.append("| " + " | ".join(f"{x:.7g}" if isinstance(x, float) else str(x)
                                         for x in fila) + " |")
    return "\n".join(lineas) + "\n\n"


def regular(d, grid=GRID):
    # Si dos lecturas comparten minuto, preferir la más cercana al inicio.
    x = d.sort_index(kind="stable").replace(-999, np.nan)
    x.index = x.index.floor("min")
    return x[~x.index.duplicated()].reindex(grid)


def huecos(mask):
    t = mask.index[mask].to_series()
    return t.groupby(t.diff().ne(pd.Timedelta(minutes=1)).cumsum()).agg(["min", "max", "size"])


def centro(s, clave):
    g = s.groupby(clave)
    if s.name in ANGLES:
        z = np.exp(1j * np.deg2rad(s)).groupby(clave).mean()
        return pd.Series(np.angle(z, deg=True) % 360, index=z.index).where(abs(z) > 1e-8)
    if s.name in RAIN:
        return 100 * s.gt(0).astype(float).where(s.notna()).groupby(clave).mean()
    return g.mean()


def resumen(s):
    return [s.count(), s.eq(0).sum(), s.lt(0).sum(), *s.quantile([0,.05,.25,.5,.75,.95,1])]


def locales(datos):
    """Devuelve todas las ventanas originales en COT con zona explícita."""
    salida = {}
    for k, d in datos.items():
        m = regular(d)
        m.index = colombia(m.index, k)
        salida[k] = m
    return salida


def analizar(datos):
    perfil, campos, faltas, grupos, distrib, calidad = [], [], [], [], [], []
    duraciones = []
    ciclos, tendencias, series = [], [], locales(datos)
    for k, d in datos.items():
        t = d.index
        m = series[k].tz_localize(None)
        reloj = m.index
        perfil.append([k, len(d), d.reset_index().duplicated().sum(),
                       t.duplicated().sum(), t.is_monotonic_increasing,
                       t.to_series().diff().iloc[1:].ne(pd.Timedelta(minutes=1)).sum(),
                       (t.second != 0).sum(), t.floor("min").duplicated().sum(),
                       len(GRID.difference(t))])
        for v, s in d.items():
            campos.append([k,v,s.dtype,s.min(),s.max(),s.isna().sum(),s.eq(-999).sum()])
        for etiq, mask in [("registro", m.codigo.isna()), ("medición", m.isna().any(axis=1))]:
            h = huecos(mask)
            duraciones.extend([k,etiq,int(minutos),int(n)] for minutos,n in h["size"].value_counts().sort_index().items())
            mayor = h.nlargest(1,"size")
            faltas.append([k,etiq,mask.sum(),100*(1-mask.mean()),len(h),
                           h["size"].median() if len(h) else 0,h["size"].max() if len(h) else 0,
                           str(mayor["min"].iloc[0])[:16] if len(h) else "—"])
            for eje, clave in [("hora",reloj.hour),("mes",reloj.to_period("M"))]:
                for periodo, sub in mask.groupby(clave):
                    grupos.append([k,etiq,eje,periodo,len(sub),sub.sum(),100*sub.mean()])
        for v in d.columns.drop(["codigo","calidad"]):
            s = d[v].replace(-999,np.nan)
            distrib.append([k,v,*resumen(s)])
            for q, sub in s.groupby(d.calidad):
                calidad.append([k,v,q,len(sub),100*len(sub)/len(d),*resumen(sub)])
            y = m[v].reindex(GRID)
            for eje, clave in [("hora", GRID.hour),("semana",GRID.dayofweek),
                               ("mes", MESES)]:
                ciclos.append([k,v,eje,*centro(y, clave).values])
            if v not in ANGLES:
                dias = centro(y, DIAS).where(y.groupby(DIAS).count() >= 1296).dropna()
                x = (pd.to_datetime(dias.index)-GRID[0]).days
                tendencias.append([k,v,len(dias),30*np.polyfit(x,dias,1)[0]])
    docs = {
        "perfil": tabla("Índice datetime64[ns]", "Est. Filas Duplicados Fecha_repetida Ordenado Δ≠60s Segundos≠0 Min_repetido Faltan_exactos",perfil)
        + tabla("Campos originales", "Est. Campo Tipo Mín Máx Nulos Centinelas",campos),
        "huecos": tabla("Minutos y rachas en hora colombiana sobre el soporte de cada archivo", "Est. Base Faltan Cobertura_% Rachas Mediana Máx Inicio_mayor",faltas)
        + tabla("Frecuencia de duraciones", "Est. Base Minutos Rachas",duraciones)
        + tabla("Minutos ausentes por periodo", "Est. Base Eje Periodo Esperados Faltan %",grupos),
        "distribuciones": tabla("Sin centinelas", "Est. Variable N Ceros Negativos Mín P05 P25 P50 P75 P95 Máx",distrib)
        + tabla("Distribución condicionada al código original", "Est. Variable Código Filas % N Ceros Negativos Mín P05 P25 P50 P75 P95 Máx",calidad),
        "ciclos": tabla("Pendiente por 30 días", "Est. Variable Días Pendiente",tendencias)
    }
    for eje, columnas in [("hora"," ".join(map(str,range(24)))),("semana","Lu Ma Mi Ju Vi Sá Do"),
                          ("mes","Dic Ene Feb Mar Abr")]:
        docs["ciclos"] += tabla(eje,"Est. Variable "+columnas,
                                [r[:2]+r[3:] for r in ciclos if r[2]==eje])
    for nombre, contenido in docs.items():
        (OUT / (nombre+".md")).write_text("# "+nombre.capitalize()+"\n\n"+contenido.rstrip()+"\n")
    return {k: m.tz_localize(None) for k,m in series.items()}


def contrastes(series):
    met, niv, sol, plu = (series[k] for k in ("367","803","6004","35"))
    ambos = plu[["p1","p2"]].dropna()
    dif = ambos.p1.ne(ambos.p2)
    saltos = niv.nivel.diff().abs()
    r = sol.radiacion
    noche = (GRID.hour >= 20) | (GRID.hour < 4)
    local = r
    r = local.tz_localize("America/Bogota").tz_convert("UTC").tz_localize(None)
    hourly = r.resample("h").mean().where(r.resample("h").count() >= 54)
    temp = met.t.resample("h").mean().where(met.t.resample("h").count() >= 54)
    hourly.index += pd.Timedelta(minutes=30)
    temp.index += pd.Timedelta(minutes=30)
    perfil = pd.DataFrame(comparar(hourly, temp), columns=["mes","ajuste","n","solar","temp","noche"])
    ganadores = perfil.loc[perfil.groupby("mes").solar.idxmax()]
    if not ganadores.ajuste.eq(-5).all():
        raise ValueError("La prueba solar mensual no respalda el ajuste de 6004")
    (OUT/"reloj.md").write_text("# Contraste mensual del reloj de 6004\n\n"+
        tabla("Máximo solar por mes","Mes Ajuste_h N r_solar r_temperatura Positivos_noche",
              ganadores.values.tolist())+
        tabla("Todos los candidatos","Mes Ajuste_h N r_solar r_temperatura Positivos_noche",
              perfil.values.tolist()).rstrip()+"\n")
    noche_alt = (local.index.hour >= 20) | (local.index.hour < 4)
    med = niv.nivel.groupby(DIAS).median()
    horas = ambos.resample("h").sum(min_count=60).dropna().round(6)
    activas = horas[horas.max(axis=1)>0]
    pruebas = [
        ("6004","horas pico locales por mes dic–abr", ", ".join(str(g.groupby(g.index.hour).mean().idxmax()) for _,g in local.reindex(GRID).groupby(MESES))),
        ("6004","minutos observados dentro de diciembre–abril",local.reindex(GRID).count()),
        ("6004","positivos 20–04 por código 1582 y 1583 en COT",int(((local>0)&noche_alt&sol.calidad.isin([1582,1583])).sum())),
        ("803","saltos >100 que sobreviven al sumar 10 al nivel", ((niv.nivel+10).diff().abs()>100).sum()),
        ("6004","días COT con al menos 90 % de minutos", (local.reindex(GRID).groupby(DIAS).count()>=1296).sum()),
        ("6004","minutos comunes de las cuatro estaciones",len(met.index.intersection(sol.index))),
        ("6004","minutos fuera del calendario local de diciembre a abril",len(sol.index.difference(GRID))),
        ("6004","minutos sin radiación en el borde inicial excluido",local.loc[local.index < GRID[0]].isna().sum()),
        ("803","saltos >100 en diciembre o marzo",((saltos>100)&GRID.month.isin([12,3])).sum()),
        ("35/367","coincidencias con desplazamientos −1, 0, +1 min",
         ", ".join(str((plu.p1.isna() & met.codigo.isna().shift(i,fill_value=False)).sum()) for i in [-1,0,1])),
        ("35","desacuerdos al mover P2 −1, 0, +1 min", ", ".join(str((plu.p1.ne(plu.p2.shift(i)) & plu.p1.notna() & plu.p2.shift(i).notna()).sum()) for i in [-1,0,1])) ,
        ("35","horas completas activas",len(activas)),
        ("35","horas completas activas con desacuerdo",activas.p1.ne(activas.p2).sum()),
        ("803","mediana diaria máxima",med.max()),
        ("803","días con mediana superior a 100",(med>100).sum()),
        ("803","pendiente mediana diaria por 30 días", 30*np.polyfit((med.index-GRID[0]).days,med,1)[0]),
        ("35","% desacuerdo sobre minutos activos",100*dif.sum()/(ambos.max(axis=1)>0).sum()),
        ("35","suma P1",ambos.p1.sum()),
        ("35","suma P2",ambos.p2.sum()),
        ("367","h fuera de [0,100]", (~met.h.dropna().between(0,100)).sum()),
        ("367","vv mayor que vv_max", (met.vv > met.vv_max).sum()),
        ("367","velocidades o p negativas", (met[["vv","vv_max","p"]]<0).any(axis=1).sum()),
        ("367","dirección fuera de [0,360]", ((met[["dv","dv_max"]]<0)|(met[["dv","dv_max"]]>360)).any(axis=1).sum()),
        ("367","dv_max igual a 360",met.dv_max.eq(360).sum()),
        ("803","salto absoluto >100 en un minuto", (saltos>100).sum()),
        ("803","salto >100 con código final 151", ((saltos>100)&niv.calidad.eq(151)).sum()),
        ("803","mediana de diciembre", niv.nivel.loc["2025-12"].median()),
        ("803","mediana de marzo", niv.nivel.loc["2026-03"].median()),
        ("6004","radiación negativa",(r<0).sum()),
        ("6004","positivos 20–04 reloj original", (r[noche]>0).sum()),
        ("6004","positivos 20–04 reloj menos cinco horas", (local[noche_alt]>0).sum()),
        ("6004","hora media máxima por mes (reloj original)", ", ".join(str(g.groupby(g.index.hour).mean().idxmax()) for _,g in r.groupby(MESES))),
        ("35","canales diferentes",dif.sum()),
        ("35","al menos un canal positivo",(ambos.max(axis=1)>0).sum()),
        ("35","diferentes con código 1", (dif & plu.calidad.loc[dif.index].eq(1)).sum()),
        ("35","filas fuera de múltiplos de 0,254", (~np.isclose(ambos/0.254,(ambos/0.254).round())).any(axis=1).sum()),
        ("35","diferencia absoluta entre sumas de canales",abs(ambos.p1.sum()-ambos.p2.sum())),
        ("35/367","ambos canales ausentes y hueco meteorológico", (plu.p1.isna() & plu.p2.isna() & met.codigo.isna()).sum()),
    ]
    (OUT/"contrastes.md").write_text(tabla("Controles de coherencia", "Est. Prueba Resultado", pruebas).rstrip()+"\n")


def figuras(series):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,
                         "axes.spines.left":False,"axes.edgecolor":"#c5d0d7",
                         "text.color":"#15344c","axes.labelcolor":"#15344c",
                         "xtick.color":"#435b69","ytick.color":"#435b69"})
    r = series["6004"].radiacion
    fig, ax = plt.subplots(figsize=(10,3.5),layout="constrained")
    for y, color, label in [(r.tz_localize("America/Bogota").tz_convert("UTC"),"#af531b","Reloj original"),
                             (r,"#006d70","Hora de Colombia")]:
        ax.plot(y.groupby(y.index.hour).mean(),label=label,color=color,marker="o")
    ax.set(xticks=range(0,24,2),xlabel="Hora",ylabel="Radiación media (W/m², inferida)")
    ax.set_title("6004   El máximo medio pasa de las 17 a las 12",loc="left",weight="bold")
    ax.grid(axis="y",color="#e4ebed")
    ax.legend(frameon=False)
    fig.savefig(OUT/"ajuste.png",dpi=145)
    plt.close(fig)

    fig, axs = plt.subplots(2,2,figsize=(11,6),layout="constrained")
    fig.suptitle("Ciclo diario  ·  hora de Colombia (UTC−5)",fontsize=17,weight="bold")
    for ax,(k,v,titulo) in zip(axs.flat,[("367","t","Temperatura · °C"),("6004","radiacion","Radiación · W/m²"),
                                        ("803","nivel","Nivel · unidad original"),("35","p1","P1 · % de minutos con lluvia")]):
        y = series[k][v].reindex(GRID)
        c = centro(y,GRID.hour)
        ax.set_title(k+"   "+titulo,loc="left",weight="bold")
        ax.bar(c.index,c,color="#126e75" if k!="6004" else "#c56722")
        ax.set_xticks([0,4,8,12,16,20,23])
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#e4ebed")
    fig.savefig(OUT/"horas.png",dpi=145)
    plt.close(fig)

    fig, axs = plt.subplots(1,2,figsize=(12,3.6),layout="constrained",width_ratios=[2,1])
    fig.suptitle("Minutos sin medición  ·  diciembre de 2025 a abril de 2026",fontsize=16,weight="bold")
    for ax, eje, labels, titulo in zip(axs,[GRID.hour,MESES],[range(24),["Dic","Ene","Feb","Mar","Abr"]],
                                     ["Hora de Colombia","Mes"]):
        a = np.array([s.isna().any(axis=1).reindex(GRID, fill_value=False).groupby(eje).sum() for s in series.values()])
        ax.imshow(np.log1p(a),aspect="auto",cmap="Blues",vmin=0,vmax=np.log1p(2000))
        ax.set_xticks(range(len(labels)),labels)
        ax.set_yticks(range(4),series.keys())
        ax.set_title(titulo,loc="left")
        for (i,j), n in np.ndenumerate(a):
            ax.text(j,i,str(n),ha="center",va="center",fontsize=8,color="white" if n>65 else "#123249")
    fig.supxlabel("Conteos por estación  ·  intensidad de color logarítmica",fontsize=10)
    fig.savefig(OUT/"faltantes.png",dpi=145)
    plt.close(fig)

    nivel = series["803"].nivel.resample("D")
    fig, ax = plt.subplots(figsize=(11,3.2),layout="constrained")
    ax.plot(nivel.mean(),label="Media diaria",color="#c56722",lw=2)
    ax.plot(nivel.median(),label="Mediana diaria",color="#126e75",lw=1.6)
    ax.legend(frameon=False)
    ax.set_title("803   Nivel registrado  ·  unidad original",loc="left",weight="bold")
    ax.set_xticks(pd.date_range("2025-12-01","2026-04-01",freq="MS"),["Dic 2025","Ene 2026","Feb","Mar","Abr"])
    ax.grid(axis="y",color="#e4ebed")
    fig.savefig(OUT/"nivel.png",dpi=145)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    originales = leer()
    print("Registros", sum(map(len, originales.values())))
    series = analizar(originales)
    contrastes(series)
    figuras(series)
