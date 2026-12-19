# Tarea A · Análisis exploratorio de las cuatro estaciones

**Decisión aplicada.** La estación 6004 se interpreta en UTC y se convierte a America/Bogota. Las estaciones 367, 803 y 35 conservan su hora civil como hora colombiana. Los indicadores de disponibilidad distinguen el intervalo de extracción de la ventana de comparación. Los valores de nivel se mantienen en unidades originales y cada canal de lluvia se analiza por separado.

## A1. Perfil y diccionario provisional

[Perfil de campos e índice](perfil.md) · [Código reproducible](../../src/eda.py)

Se verificaron los prefijos SHA-256 del enunciado antes del análisis. Son 866.979 filas entre diciembre de 2025 y abril de 2026. El calendario nominal, continuo y sin exclusiones por mantenimiento, contiene 217.440 minutos por estación. Los tiempos llegan sin zona horaria. A1 y A3 describen los valores originales. A2 usa el soporte de cada archivo convertido a Colombia. A4 agrupa por calendario colombiano de diciembre a abril.

| Estación | Interpretación propuesta | Evidencia y precaución |
|---|---|---|
| 367 | h humedad relativa (%), t temperatura (°C), pr presión (hPa), vv y vv_max velocidad media y máxima (m/s), dv y dv_max direcciones (°), p posible precipitación | Rangos y ciclo diario compatibles. Las unidades son inferidas. Se conserva dv_max como ángulo reportado y p en su escala original sin sumarlo a la estación 35. |
| 803 | nivel respecto a referencia instrumental | Escala y cero desconocidos. Conservar valores negativos y extremos para investigación. |
| 6004 | radiacion, posible irradiancia global (W/m²) | Conversión UTC a COT respaldada por el ciclo solar. La orientación y la calibración del instrumento no constan en el CSV. |
| 35 | p1 y p2, posibles incrementos en mm de dos canales | Cuantización compatible con 0,254 por pulso. Se evita la doble contabilización al mantener dos series independientes. |

En todos, codigo identifica la estación, fecha_hora ordena las lecturas y calidad es una categoría entera. Los archivos vienen ordenados, sin filas duplicadas, marcas idénticas ni nulos convencionales. En 35 hay siete pares −999. Se enmascaran como ausencias por su valor incompatible con lluvia y su repetición simultánea. El perfil conserva los rangos crudos. Las distribuciones excluyen esos centinelas y conservan los demás valores, incluso los sospechosos.

## A2. ¿Cuándo falta información?

[Duraciones y distribución por hora y mes](huecos.md). Un hueco es una racha de minutos consecutivos ausentes. Se distingue pérdida de fila de ausencia de al menos una medición. Se asigna cada observación al intervalo que comienza en su minuto y, ante colisión, se conserva la primera cronológicamente para el análisis temporal. No se interpola.

| Estación | Filas | Minutos sin medición | Rachas | Mayor duración | Mes con más ausencias |
|---|---:|---:|---:|---:|---|
| 367 | 217.397 | 43 | 22 | 4 min | Enero, 18 |
| 803 | 217.318 | 122 | 20 | 35 min | Marzo, 63 |
| 6004 | 214.824 | 2.617 | 207 | 1.752 min | Abril, 1.822 |
| 35 | 217.440 | 7 | 6 | 2 min | Enero, 6 |

![Minutos ausentes por hora y por mes](faltantes.png)

En 6004 hay 2.631 marcas exactas ausentes. De las 15 lecturas con segundos, 14 recuperan minutos distintos y una comparte minuto con otra lectura. El hueco mayor comienza el 8 de abril a las 05:41 COT. El conteo por minuto incluye la lectura del 9 de abril a las 10:53:20 COT en el minuto 10:53. Este criterio explica la diferencia con los 1.753 minutos del conteo estricto. La franja de las 08 concentra 221 ausencias y la de las 09, 222. En 803 predominan las 12 con 44 ausencias. Se cuentan los minutos afectados en cada franja, incluso cuando una racha cruza la hora.

## A3. Distribuciones y códigos

[Frecuencias, proporciones, ceros, negativos y cuantiles de cada variable por código](distribuciones.md). Cada porcentaje usa como denominador las filas de la estación. N cuenta valores disponibles dentro del grupo. Los códigos se interpretan como evidencia débil. Las frecuencias se repiten por variable y no deben sumarse entre ellas. Para ángulos, los cuantiles describen la codificación lineal y dependen del origen elegido.

- **367.** Medianas de humedad 86 %, temperatura 18,3 °C y presión 816,2 hPa. Con código 154 la temperatura se limita a 15,8–16,9 °C. Esto no identifica por sí mismo la variable que activó la bandera de fila.
- **803.** El nivel tiene mediana 2,7 y máximo 344,3. Los 2.987 casos 1504 son negativos, pero otros 7.325 negativos llevan código 1. La mediana del grupo 151 es 164,9 frente a 2,6 del grupo 1.
- **6004.** Los 109.189 ceros aparecen con código 1. Las medianas de 1582 y 1583 son 2,73 y 1.155,1 respectivamente. Ninguna lectura positiva con estas dos banderas cae entre las 20 y antes de las 04 COT. Se mantienen como categorías originales.
- **35.** El percentil 95 es cero en ambos canales. En los 43 casos 1511 solo P1 es positivo y en los 54 casos 1512 solo P2. El código 151 reúne nueve filas, siete con centinela. Un código único no basta para decidir qué descartar.

## A4. Ciclos, estacionalidad y tendencia

[Perfiles completos](ciclos.md). Se calcula la media por hora, día de semana y mes sobre minutos disponibles. Para p, p1 y p2 se informa porcentaje de minutos positivos, evitando confundir ocurrencia con intensidad. Para direcciones se promedian los vectores unitarios y se recupera el ángulo. Las direcciones opuestas pueden anularse y los vientos en calma dificultan interpretar la orientación.

![Ciclos medios de cuatro variables por hora colombiana](horas.png)

- **367.** La temperatura media pasa de 16,37 °C a las 06 a 24,18 °C a las 13. Las medias por día de semana varían mucho menos, entre 19,02 y 19,63 °C. Enero tiene mayor humedad media que diciembre.
- **6004.** El máximo medio ocurre a las 12 COT. La media de enero es 182,48 y la de marzo 240,60. Las ausencias diurnas pueden sesgar estas medias, especialmente en abril.
- **35.** P1 alcanza su mayor frecuencia a las 15. Los lunes presentan 1,53 % de minutos positivos y los sábados 0,57 %. Enero supera a marzo en ambos canales. Pocas tormentas pueden concentrarse en ciertos días por azar.
- **803.** El perfil medio alcanza su máximo a las 09. Los jueves promedian 12,39 frente a 6,29 los martes. La media de diciembre es 20,57 y su mediana apenas 2,40. Los 20 saltos mayores de 100 se concentran en diciembre y marzo. Se interpreta el perfil como descriptivo de estos cinco meses.

![Media y mediana diaria del nivel](nivel.png)

Se ajustó por mínimos cuadrados una recta sobre resúmenes diarios con al menos 90 % de minutos disponibles. La pendiente por 30 días es +0,13 °C en t, +12,21 en radiación, −0,042 puntos porcentuales en frecuencia de P1 y −3,13 en nivel. En nivel, usar medianas diarias da −4,47 porque tres días completos o parciales tienen medianas superiores a 100. Los episodios iniciales pesan mucho incluso bajo esa agregación. Se omite la pendiente lineal de los ángulos por la discontinuidad en el norte. Cinco meses permiten describir contrastes mensuales, sin establecer estacionalidad anual, efecto semanal estable ni tendencia climática.

## A5. Consistencia física e interna

[Controles y contraste de hipótesis](contrastes.md)

- **367.** No se observan humedades fuera de [0,100], velocidades negativas ni medias superiores al máximo. Hay 608 direcciones máximas de 360°, equivalentes a 0° para análisis circular.
- **803.** Hay 20 cambios absolutos superiores a 100 unidades entre minutos consecutivos, 15 terminan con código 151. El corte redondo explora saltos grandes frente al percentil 95 de nivel de 11. No es un límite hidráulico. Al sumar una constante de 10 unidades como prueba de sensibilidad persisten los 20 saltos. Se conservan los niveles y se separan sus cambios, invariantes a un cero fijo. El CSV no identifica si cambió la referencia durante la medición.
- **6004.** No hay radiaciones negativas. Los máximos medios mensuales se ubican a las 12, 12, 11, 12 y 12 COT respectivamente. Se aplicó la conversión descrita abajo.
- **35.** Ambas lecturas siguen múltiplos de 0,254. Difieren en 2.071 de 3.119 minutos con algún canal positivo (66,4 %), incluidos 1.969 desacuerdos con código 1. En 192 de 356 horas completas activas persisten diferencias. Las sumas sobre pares disponibles son 848,106 y 858,266 en unidades originales. Mover P2 un minuto atrás o adelante da 2.353 y 2.392 desacuerdos, frente a 2.071 sin moverlo. Se conserva la alineación original. La proximidad de los totales puede ocultar discrepancias relevantes para una alerta por minuto.
- **Comparación.** Los siete pares centinela de 35 coinciden con huecos de 367 según los relojes originales. Mover la máscara de huecos de 367 un minuto atrás, mantenerla o adelantarla produce 7, 7 y 2 coincidencias respectivamente. El empate impide identificar un desfase único. Se conserva el reloj y se clasifican como ausencias concurrentes sin atribución causal.

### Prueba del reloj de radiación

![Ciclo medio de 6004 antes y después de la conversión](ajuste.png)

**Método.** El [cálculo solar](../../src/reloj.py) usa las [ecuaciones aproximadas de NOAA](https://gml.noaa.gov/grad/solcalc/solareqns.PDF) para el seno de elevación solar con una referencia urbana aproximada de Medellín (6,25° N, 75,57° O), sin atribuir esas coordenadas a la estación. Se truncan los valores negativos del predictor a cero. Este patrón representa disponibilidad de luz, sin modelar nubosidad ni irradiancia absoluta.

Se compararon 24 desplazamientos enteros entre −12 y +11 horas, sin envolver los extremos. Se promediaron horas con al menos 54 minutos de radiación y temperatura, tomando el centro de cada hora para la geometría solar. Se usó el mismo conjunto de horas para todos los candidatos dentro de cada mes. El criterio fue maximizar la correlación de Pearson entre radiación y patrón solar. Diciembre seleccionó −5 y cada uno de los otros cuatro meses reprodujo ese máximo. El programa interrumpe la generación si algún mes contradice la decisión.

| Mes | Horas comunes | Sin ajuste | Con −5 h |
|---|---:|---:|---:|
| Dic | 596 | 0,036 | 0,926 |
| Ene | 562 | 0,081 | 0,886 |
| Feb | 648 | 0,062 | 0,891 |
| Mar | 696 | 0,067 | 0,904 |
| Abr | 630 | 0,081 | 0,917 |

**Comprobaciones.** En el soporte completo de 6004, los minutos positivos entre 20:00 y 03:59 pasan de 27.013 a cero. También dan cero las horas positivas entre las evaluadas cuyos dos extremos tienen elevación solar inferior a −6°. En los cinco meses la correlación simultánea con la temperatura de 367 mejora frente al reloj original. Con −4 h la correlación térmica es aún mayor, compatible con la respuesta diferida de la temperatura. Ajustar el reloj para maximizar esa relación borraría parte del posible rezago físico. Por eso manda la geometría solar. [Resultados de los 120 contrastes](reloj.md).

**Aplicación.** La función `locales(leer())` de [src.eda](../../src/eda.py) devuelve índices con zona explícita para los cruces. La interpretación UTC es una decisión analítica con respaldo empírico, no una certificación de la configuración del sensor. El ajuste mueve instantes completos sin interpolar ni reciclar minutos. El intervalo de 6004 abarca del 30 de noviembre a las 19:00 al 30 de abril a las 18:59 COT. De los 300 minutos de noviembre, uno carece de lectura. El mapa de diciembre a abril excluye ese minuto y cuenta 2.616 huecos y 214.524 lecturas en 217.140 minutos comunes de calendario. Las últimas cinco horas del 30 de abril están fuera de la extracción. La tabla A2 conserva las 2.617 ausencias sobre el soporte completo. Para la tendencia local de radiación pasan el filtro de cobertura 146 días.

## A6. Hallazgos priorizados

Se prioriza primero el riesgo para decisiones inmediatas, después la comparabilidad temporal y la continuidad histórica.

| Prioridad y problema | Evidencia | Impacto | Medida aplicada |
|---|---|---|---|
| 1 · Referencia de nivel | 20 saltos invariantes al cambio de cero | Sesgo al filtrar negativos | Se conservaron valores y diferencias sin recorte. |
| 2 · Divergencia de lluvia | 66,4 % de minutos activos y mayor desacuerdo al desplazar P2 | Sesgo en intensidad | Se mantuvieron ambos canales en su minuto original sin sumarlos. |
| 3 · Ausencias simultáneas | Siete coincidencias, con empate al mover la máscara | Pérdida de redundancia | Se excluyeron centinelas sin completar una estación con la otra. |
| 4 · Desfase de 6004 | Óptimo solar de −5 h en cinco meses | Rezagos artificiales | Se convirtió a COT conservando la fuente. |
| 5 · Interrupción de radiación | 1.752 minutos seguidos | Sesgo de medias | Se dejaron huecos sin imputar y se exigió 90 % diario para tendencia. |
