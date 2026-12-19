# Tarea A · Análisis exploratorio de las cuatro estaciones

**Antes de cruzar estaciones, verificar el reloj del piranómetro.** Al interpretar sus horas como UTC y convertirlas a Colombia, desaparecen las lecturas positivas de radiación en la ventana nocturna de control. Para el nivel, urge verificar la referencia del sensor y revisar los episodios de diciembre y marzo. En lluvia conviene conservar los dos canales por separado.

## A1. Perfil y diccionario provisional

[Perfil de campos e índice](perfil.md) · [Código reproducible](../../src/eda.py)

Se verificaron los prefijos SHA-256 del enunciado antes del análisis. Son 866.979 filas entre diciembre de 2025 y abril de 2026. El calendario nominal, continuo y sin exclusiones por mantenimiento, contiene 217.440 minutos por estación. Los tiempos llegan sin zona horaria. Se conservan los relojes de origen para comparar con cada archivo y se prueba por separado una hipótesis de desplazamiento.

| Estación | Interpretación propuesta | Evidencia y precaución |
|---|---|---|
| 367 | h humedad relativa (%), t temperatura (°C), pr presión (hPa), vv y vv_max velocidad media y máxima (m/s), dv y dv_max direcciones (°), p posible precipitación | Rangos y ciclo diario compatibles. Confirmar unidades, ventanas y si dv_max corresponde a la ráfaga. No convertir p sin ficha. |
| 803 | nivel respecto a referencia instrumental | Escala y cero desconocidos. Conservar valores negativos y extremos para investigación. |
| 6004 | radiacion, posible irradiancia global (W/m²) | Perfil diurno y ceros nocturnos bajo la hipótesis UTC. Confirmar orientación, reloj y calibración. |
| 35 | p1 y p2, posibles incrementos en mm de dos canales | Cuantización compatible con 0,254 por pulso. Confirmar tecnología y redundancia antes de consolidar. |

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

En 6004 hay 2.631 marcas exactas ausentes. De las 15 lecturas con segundos, 14 recuperan minutos distintos y una comparte minuto con otra lectura. El hueco mayor comienza el 8 de abril a las 10:41. El conteo por minuto incluye la lectura del 9 de abril a las 15:53:20 en el minuto 15:53. Este criterio explica la diferencia con los 1.753 minutos del conteo estricto. La franja de las 13 concentra 221 ausencias y la de las 14, 222. En 803 predominan las 12 con 44 ausencias. Se cuentan los minutos afectados en cada franja, incluso cuando una racha cruza la hora.

## A3. Distribuciones y códigos

[Frecuencias, proporciones, ceros, negativos y cuantiles de cada variable por código](distribuciones.md). Cada porcentaje usa como denominador las filas de la estación. N cuenta valores disponibles dentro del grupo. Los códigos se interpretan como evidencia débil. Las frecuencias se repiten por variable y no deben sumarse entre ellas. Para ángulos, los cuantiles describen la codificación lineal y dependen del origen elegido.

- **367.** Medianas de humedad 86 %, temperatura 18,3 °C y presión 816,2 hPa. Con código 154 la temperatura se limita a 15,8–16,9 °C. Esto no identifica por sí mismo la variable que activó la bandera de fila.
- **803.** El nivel tiene mediana 2,7 y máximo 344,3. Los 2.987 casos 1504 son negativos, pero otros 7.325 negativos llevan código 1. La mediana del grupo 151 es 164,9 frente a 2,6 del grupo 1.
- **6004.** Los 109.189 ceros aparecen con código 1. Las medianas de 1582 y 1583 son 2,73 y 1.155,1 respectivamente. Conviene revisar el horario antes de asignarles un significado.
- **35.** El percentil 95 es cero en ambos canales. En los 43 casos 1511 solo P1 es positivo y en los 54 casos 1512 solo P2. El código 151 reúne nueve filas, siete con centinela. Un código único no basta para decidir qué descartar.

## A4. Ciclos, estacionalidad y tendencia

[Perfiles completos](ciclos.md). Se calcula la media por hora, día de semana y mes sobre minutos disponibles. Para p, p1 y p2 se informa porcentaje de minutos positivos, evitando confundir ocurrencia con intensidad. Para direcciones se promedian los vectores unitarios y se recupera el ángulo. Las direcciones opuestas pueden anularse y los vientos en calma dificultan interpretar la orientación.

![Ciclos medios de cuatro variables por hora de archivo](horas.png)

- **367.** La temperatura media pasa de 16,37 °C a las 06 a 24,18 °C a las 13. Las medias por día de semana varían mucho menos, entre 19,02 y 19,63 °C. Enero tiene mayor humedad media que diciembre.
- **6004.** El máximo medio ocurre a las 17 del reloj original. La media de enero es 182,48 y la de marzo 240,60. Las ausencias diurnas pueden sesgar estas medias, especialmente en abril.
- **35.** P1 alcanza su mayor frecuencia a las 15. Los lunes presentan 1,53 % de minutos positivos y los sábados 0,57 %. Enero supera a marzo en ambos canales. Pocas tormentas pueden concentrarse en ciertos días por azar.
- **803.** El perfil medio alcanza su máximo a las 09. Los jueves promedian 12,39 frente a 6,29 los martes. La media de diciembre es 20,57 y su mediana apenas 2,40. Revisar episodios antes de asumir que el patrón se repite.

![Media y mediana diaria del nivel](nivel.png)

Se ajustó por mínimos cuadrados una recta sobre resúmenes diarios con al menos 90 % de minutos disponibles. La pendiente por 30 días es +0,13 °C en t, +12,22 en radiación, −0,042 puntos porcentuales en frecuencia de P1 y −3,13 en nivel. En nivel, usar medianas diarias da −4,47 porque tres días completos o parciales tienen medianas superiores a 100. Los episodios iniciales pesan mucho incluso bajo esa agregación. Se omite la pendiente lineal de los ángulos por la discontinuidad en el norte. Cinco meses permiten describir contrastes mensuales, sin establecer estacionalidad anual, efecto semanal estable ni tendencia climática.

## A5. Consistencia física e interna

[Controles y contraste de hipótesis](contrastes.md)

- **367.** No se observan humedades fuera de [0,100], velocidades negativas ni medias superiores al máximo. Hay 608 direcciones máximas de 360°, equivalentes a 0° para análisis circular.
- **803.** Hay 20 cambios absolutos superiores a 100 unidades entre minutos consecutivos, 15 terminan con código 151. El corte redondo explora saltos grandes frente al percentil 95 de nivel de 11. No es un límite hidráulico. Revisar curvas, datum y bitácoras.
- **6004.** No hay radiaciones negativas. El máximo horario mensual cae entre las 16 y 17. Entre las 20 y antes de las 04, franja conservadora de oscuridad en el Valle de Aburrá, hay 27.013 valores positivos. Al restar cinco horas quedan cero. Es compatible con un reloj UTC. Debe confirmarse con metadatos y no se desplaza la serie publicada.
- **35.** Ambas lecturas siguen múltiplos de 0,254. Difieren en 2.071 de 3.119 minutos con algún canal positivo (66,4 %), incluidos 1.969 desacuerdos con código 1. En 192 de 356 horas completas activas persisten diferencias. Las sumas sobre pares disponibles son 848,106 y 858,266 en unidades originales. La proximidad de los totales puede ocultar discrepancias relevantes para una alerta por minuto.
- **Comparación.** Los siete pares centinela de 35 coinciden con huecos de 367 según los relojes originales. Revisar relojes y registros de adquisición compartidos antes de atribuir una causa común.

## A6. Hallazgos priorizados

Se prioriza primero el riesgo para decisiones inmediatas, después la comparabilidad temporal y la continuidad histórica.

| Prioridad y problema | Evidencia | Impacto | Recomendación |
|---|---|---|---|
| 1 · Referencia de nivel incierta | 11.680 negativos y 20 saltos grandes | Descartar una creciente o emitir una falsa alarma | Hidrología contrasta datum, aforos y mantenimiento antes de filtrar. |
| 2 · Canales de lluvia divergentes | 66,4 % de minutos activos | Sesgo en intensidad y hora de inicio | Instrumentación verifica sincronía y calibración, sin sumar canales. |
| 3 · Ausencias simultáneas | Siete coincidencias 35–367 | Pérdida de redundancia durante eventos | Telemetría coteja energía, enlace y marcas de recepción. |
| 4 · Posible mezcla UTC/local | 27.013 positivos nocturnos pasan a cero bajo el ajuste | Rezagos espurios y pronósticos desalineados | Confirmar zona por estación antes del cruce y conservar hora original. |
| 5 · Interrupción de radiación | 1.752 minutos seguidos | Sesgo de energía diaria y entrenamiento | Recuperar búfer, señalar ventanas incompletas y evitar rellenar un día entero. |
