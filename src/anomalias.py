"""Detección al recibir el minuto. Etiquetas de origen solo para selección y evaluación."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

from .eda import locales, leer, tabla

OUT = Path("parte2/anomalias")
INICIOS = ("2026-01-01","2026-01-16","2026-02-01","2026-03-01","2026-04-01","2026-05-01")
TASAS = (.001,.005,.01,.03,.10)


def racha(s):
    return s.groupby(s.ne(s.shift()).cumsum()).cumcount().add(1).where(s.notna(),0)


def construir(k,d):
    x = pd.DataFrame(index=d.index)
    r = pd.DataFrame(index=d.index)
    hora = d.index.hour
    if k=="367":
        s = d.h
        r["rango"] = (s<0)|(s>100)|(d.vv<0)|(d.vv_max<0)|(d.p<0)
        r["viento"] = d.vv>d.vv_max
        r["salto"] = s.diff().abs().round(8)>2.12
        r["fijo"] = racha(s)>=60
        r["pulso"] = (racha(d.p)>=10)&(d.p>0)
        x["viento"], x["lluvia"], x["temp"] = d.vv,d.p,d.t
        x["repeticion_p"] = racha(d.p).where(d.p>0,0)
    elif k=="803":
        s = d.nivel
        r["referencia"] = s<0
        r["salto"] = s.diff().abs()>100
        r["fijo"] = racha(s)>=60
        r["alto"] = s>100
    elif k=="6004":
        s = d.radiacion
        r["rango"] = s<0
        r["reloj"] = (s>0)&((hora>=20)|(hora<4))
        r["salto"] = s.diff().abs()>800
        r["fijo"] = (racha(s)>=30)&(s>0)
        r["alto"] = s>1360
        x["ciclo"] = np.cos(hora*np.pi/12)
    elif k=="35":
        s = d.p1
        r["rango"] = (s<0)|(d.p2<0)
        r["canales"] = (s-d.p2).abs().round(4)>=.254
        r["fijo"] = ((racha(s)>=5)&(s>0))|((racha(d.p2)>=5)&(d.p2>0))
        r["salto"] = (d[["p1","p2"]].diff().abs()>1).any(axis=1)
        x["p2"],x["dif"] = d.p2,(s-d.p2).abs()
    x["valor"] = s
    x["cambio"] = s.diff().abs()
    x["desvio"] = (s-s.shift().rolling(60,min_periods=30).median()).abs()
    x["racha"] = racha(s).clip(upper=120).where(s!=0,0)
    return x.dropna(),r


def medidas(y,p):
    y,p = np.asarray(y,bool),np.asarray(p,bool)
    tp,fp,fn,tn = [(a&b).sum() for a,b in ((y,p),(~y,p),(y,~p),(~y,~p))]
    return [tp,fp,fn,tn,tp/(tp+fp) if tp+fp else np.nan,
            tp/(tp+fn) if tp+fn else np.nan,2*tp/max(1,2*tp+fp+fn)]


def detectar(k,d,registro):
    x,r = construir(k,d)
    q = d.calidad.loc[x.index]
    y = q.ne(1)
    fechas = pd.DatetimeIndex(INICIOS,tz=x.index.tz)
    candidatos = [(n,t) for n in (128,512) for t in TASAS]
    historial = {par:[] for par in candidatos}
    partes = []
    for j,(a,b) in enumerate(zip(fechas,fechas[1:])):
        train = x.loc[(x.index>=pd.Timestamp("2025-12-01",tz=x.index.tz))&(x.index<a)]
        val = x.loc[(x.index>=a)&(x.index<b)]
        if j>=3:
            for par,pares in historial.items():
                vp,fp,fn = np.array(pares).sum(axis=0)
                registro.append([k,a.month,*par,len(pares),vp,fp,fn,2*vp/max(1,2*vp+fp+fn)])
            mejor = max(registro[-len(candidatos):],key=lambda z:z[-1])
            elegido = tuple(mejor[2:4])
        for n in (128,512):
            modelo = IsolationForest(n_estimators=64,max_samples=n,random_state=42,n_jobs=1)
            modelo.fit(train)
            ref = -modelo.score_samples(train)
            score = -modelo.score_samples(val)
            for tasa in TASAS:
                umbral = np.quantile(ref,1-tasa)
                p = score>umbral
                historial[n,tasa].append(medidas(y.loc[val.index],p)[:3])
                if j>=3 and (n,tasa)==elegido:
                    partes.append(pd.DataFrame(dict(regla=r.loc[val.index].any(axis=1),
                        bosque=p,calidad=q.loc[val.index],umbral=umbral,n=n,tasa=tasa)))
    return pd.concat(partes),r


def eventos(k,d,r,f):
    """Una fila por racha de idéntica evidencia, incluidas pérdidas sin etiqueta."""
    a = d.index >= pd.Timestamp("2026-03-01",tz=d.index.tz)
    d,r = d.loc[a],r.loc[a]
    bosque = f.bosque.reindex(d.index,fill_value=False)
    causa = pd.Series("",index=d.index)
    for v in r.columns:
        causa += np.where(r[v],v+" ","")
    causa += np.where(bosque,"IF","")
    causa = causa.str.strip()
    hueco = d.codigo.isna()
    cent = d.codigo.notna() & d.drop(columns=["codigo","calidad"]).isna().any(axis=1)
    causa[hueco] = "hueco"
    causa[cent] = "centinela"
    alto = r.get("alto",False)
    # Hipótesis de triaje. Las causas externas no se observan en los archivos.
    tipo = pd.Series("indeterminada",index=d.index)
    tipo[r.fijo] = "sensor"
    if k=="367":
        tipo[d.h.eq(100)|r.salto] = "evento físico"
        tipo[r.pulso|r.viento|r.rango] = "sensor"
    if k=="35":
        tipo[r.salto] = "evento físico"
        tipo[r.canales] = "sensor"
        tipo[(d.p1>0)&(d.p2>0)] = "evento físico"
    if k=="6004":
        tipo[r.alto|r.salto] = "evento físico"
        tipo[r.reloj] = "configuración"
    if k=="803":
        tipo[r.alto] = "evento físico"
        tipo[r.referencia] = "configuración"
        tipo[r.salto] = "sensor"
    tipo[cent|hueco] = "comunicación"
    severidad = pd.Series("baja",index=d.index)
    severidad[r.any(axis=1)] = "media"
    severidad[(r.any(axis=1)&bosque)|hueco|cent|alto] = "alta"
    z = pd.DataFrame(dict(motivo=causa,tipo=tipo,severidad=severidad))
    z["inicio"] = z.index
    grupos = z.motivo.ne(z.motivo.shift())|tipo.ne(tipo.shift())|severidad.ne(severidad.shift())
    e = z.groupby(grupos.cumsum()).agg(inicio=("inicio","first"),minutos=("inicio","size"),
        motivo=("motivo","first"),tipo=("tipo","first"),severidad=("severidad","first"))
    e["estacion"] = k
    return e[e.motivo.ne("")]


def documentar(datos,ajustes):
    cruces = []
    cv, matriz, contraste, codigos, detalle, eventos_lista, pruebas = [],[],[],[],[],[],[]
    for k,d in datos.items():
        f,r,reg = ajustes[k]
        cv.extend(reg)
        eventos_lista.append(eventos(k,d,r,f))
        for col in r:
            pruebas.append([k,col,r[col].sum(),r.loc[f.index,col].sum()])
        for codigo, sub in d.groupby("calidad"):
            codigos.append([k,int(codigo),len(sub),r.loc[sub.index].any(axis=1).sum(),
                            len(f[f.calidad==codigo])])
        for periodo,g in [("Mar",f[f.index.month==3]),("Abr",f[f.index.month==4]),("Total",f)]:
            y = g.calidad.ne(1)
            for m,p in [("Reglas",g.regla),("IF",g.bosque),("Ambos",g.regla&g.bosque),
                        ("Unión",g.regla|g.bosque)]:
                matriz.append([k,periodo,m,len(g),y.sum(),*medidas(y,p)])
                if periodo=="Total":
                    mask = g.calidad.ne(2)
                    detalle.append([k,m,mask.sum(),*medidas(y[mask],p[mask])])
            if periodo!="Total":
                contraste.append([k,periodo,g.n.iloc[0],g.tasa.iloc[0],g.umbral.iloc[0],
                                  (g.regla&g.bosque).sum(),(g.regla&~g.bosque).sum(),
                                  (~g.regla&g.bosque).sum(),(~g.regla&~g.bosque).sum()])
        for codigo,g in f.groupby("calidad"):
            cod = [k,int(codigo),len(g),(g.regla&g.bosque).sum(),(g.regla&~g.bosque).sum(),
                   (~g.regla&g.bosque).sum(),(~g.regla&~g.bosque).sum()]
            cruces.append(cod)
    e = pd.concat(eventos_lista,ignore_index=True)
    e["inicio"] = e.inicio.map(lambda t:t.isoformat())
    assert not ((e.tipo=="indeterminada") & (e.severidad!="baja")).any()
    e.to_json(OUT/"eventos.json",orient="records",date_format="iso",force_ascii=False)
    resumen = e.groupby(["estacion","tipo"]).minutos.agg(["size","sum","max"]).reset_index()
    top = e.sort_values("minutos",ascending=False).groupby(["estacion","tipo"]).head(1)
    campos = "VP FP FN VN Precisión Exhaustividad F1"
    texto = "# Resultados · marzo y abril de 2026\n\n"
    texto += tabla("Comparación principal","Est. Periodo Método N Positivos "+campos,matriz)
    texto += tabla("Acuerdo y configuración elegida","Est. Mes Muestra Tasa Corte Ambos Solo_reglas Solo_IF Ninguno",contraste)
    texto += tabla("Desacuerdos por código","Est. Código N Ambos Solo_reglas Solo_IF Ninguno",cruces)
    texto += tabla("Sensibilidad sin código 2","Est. Método N "+campos,detalle)
    conteos = e.groupby(["tipo","severidad"]).minutos.agg(["size","sum"]).reset_index()
    texto += tabla("Prioridad por hipótesis","Hipótesis Prioridad Episodios Minutos",conteos.values.tolist())
    texto += tabla("Triaje de episodios","Est. Hipótesis Episodios Minutos Máximo",resumen.values.tolist())
    texto += tabla("Racha más larga por hipótesis y estación","Inicio_COT Minutos Motivos Hipótesis Prioridad Est.",top.values.tolist())
    texto += tabla("Activaciones por regla","Est. Regla Archivo_completo Muestra_externa",pruebas)
    texto += tabla("Soporte por código","Est. Código N_total Reglas_total N_externo",codigos)
    (OUT/"resultados.md").write_text(texto.rstrip()+"\n")
    (OUT/"busqueda.md").write_text(tabla("Validación interna acumulada",
        "Est. Mes_externo Muestra Tasa Pliegues VP FP FN F1",cv).rstrip()+"\n")
    grafico(matriz)
    return e


def grafico(matriz):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig,axs = plt.subplots(1,2,figsize=(11,5),layout="constrained")
    for ax,m,titulo in zip(axs,[-3,-2],["Precisión","Exhaustividad"]):
        for j,(nombre,color) in enumerate(zip(["Reglas","IF","Ambos","Unión"],
                                              ["#17677c","#ca5615","#493778","#4d7945"])):
            filas = [f for f in matriz if f[1]=="Total" and f[2]==nombre]
            y = np.arange(len(filas))*5+j
            valores = np.array([r[m] for r in filas])*100
            ax.barh(y,valores,color=color,label=nombre)
            for pos,v in zip(y,valores):
                ax.text(v+1,pos,f"{v:.1f}",va="center",fontsize=8)
        ax.set_yticks(np.arange(len(filas))*5+1.5,[r[0] for r in filas])
        ax.invert_yaxis()
        ax.set_xlim(0,113)
        ax.set_title(titulo+" (%)",loc="left")
        ax.spines[["right","top"]].set_visible(False)
    axs[0].legend(loc="upper center",bbox_to_anchor=(1,-.07),ncol=4,fontsize=9)
    fig.suptitle("Concordancia con códigos distintos de 1 · marzo y abril de 2026",weight="bold")
    fig.savefig(OUT/"metricas.png",dpi=145)
    plt.close(fig)


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    datos = locales(leer())
    ajustes = {}
    for k,d in datos.items():
        reg = []
        f,r = detectar(k,d,reg)
        ajustes[k] = f,r,reg
    documentar(datos,ajustes)


if __name__=="__main__":
    main()
