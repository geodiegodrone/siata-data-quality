# Tarea C · Detección de anomalías por minuto

**Decisión operativa.** Conservar la observación y registrar por separado qué regla se activó, qué detectó el modelo y qué indicó la fuente. En nivel, la coincidencia de ambos detectores sirve para priorizar casos. En lluvia, las reglas captan más marcas de la fuente. Ningún método justifica borrar automáticamente un extremo.

[Resultados y matrices](resultados.md) · [Validación interna](busqueda.md) · [Catálogo derivado de episodios](eventos.json) · [Implementación](../../src/anomalias.py) · [Pruebas](../../tests/test_anomalias.py)

## C1. Reglas deterministas

Se utiliza la cuadrícula local de [A](../eda/README.md), incluida la conversión de 6004. Se compara el minuto actual con el anterior sin atravesar huecos. Una racha incluye el minuto actual, exige igualdad a la precisión registrada y se reinicia ante un cambio o ausencia.

| Estación | Dominio y coherencia | Salto absoluto por minuto | Persistencia |
|---|---|---|---|
| 367 | h fuera de [0,100], viento o p negativos, vv mayor que vv_max | h > 2,12 puntos de cambio, percentil 99,5 de diciembre | 60 minutos de h idéntica o 10 de p positiva constante |
| 803 | Nivel negativo señala referencia incierta, superior a 100 señala magnitud inusual | Mayor de 100 unidades | 60 minutos idénticos |
| 6004 | Negativo, positivo entre 20 y antes de 04 COT, o superior a 1.360 | Mayor de 800 unidades | 30 minutos idénticos positivos |
| 35 | Canal negativo o discrepancia absoluta de al menos un pulso de 0,254 | Mayor de 1 en cualquier canal | Al menos 5 minutos iguales positivos en un canal |

Los límites de signo, humedad y viento expresan restricciones bajo las unidades inferidas. Los demás son cortes exploratorios de priorización. En nivel, 100 separa magnitudes muy superiores al P95 de 11. En radiación, 800 representa un cambio comparable al máximo del perfil horario medio y 1.360 identifica la cola alta sin declarar imposibilidad física. El salto de lluvia requiere al menos cuatro pulsos. Se excluyen ceros persistentes de lluvia y radiación para evitar marcar tiempo seco o noche. La persistencia de humedad al 100 % admite saturación. Una bandera de fila puede responder a una variable distinta de la examinada.

## C2. Isolation Forest y validación temporal

Se ajusta un bosque por estación. El aislamiento mediante particiones aleatorias tiende a requerir menos divisiones para observaciones raras. Se usa el negativo de score_samples, de forma que mayor puntuación indica mayor rareza. El detector opera al recibir la lectura y no intenta predecirla.

- Predictores comunes sobre h, nivel, radiación o P1 según estación: valor, cambio absoluto, desviación absoluta frente a la mediana de los 60 minutos anteriores con al menos 30 válidos y racha limitada a 120, codificada como cero para valores cero.
- En 367 se agregan velocidad, temperatura, precipitación y repetición de lluvia positiva. En 6004 se añade el coseno de la hora diaria. En 35 se incluyen P2 y la discrepancia absoluta. El código original queda excluido de los predictores.
- Cuadrícula de 128 o 512 observaciones por árbol y tasas de cola de 0,1 %, 0,5 %, 1 %, 3 % y 10 %. Se mantienen 64 árboles y semilla 42. Cada umbral es el cuantil 1 menos la tasa en entrenamiento. La comparación estricta y los empates permiten que la proporción detectada difiera de la tasa.
- Ventana expansiva desde diciembre. Para marzo se validan sucesivamente 1–15 de enero, 16–31 de enero y febrero. Para abril se agrega marzo como cuarto pliegue ya observado. Cada ajuste usa solo fechas anteriores al pliegue. Se selecciona el máximo F1 acumulado sumando VP, FP y FN internos. En empate prevalece el primer candidato, con menor muestra y luego menor tasa. Se reajusta sobre toda la historia anterior al mes externo.
- El aislamiento es no supervisado. La elección de parámetros sí usa etiquetas débiles. Se publican 80 comparaciones internas acumuladas. Las reglas se formularon tras explorar estos archivos, de modo que el contraste externo del bosque es cronológico y la comparación global de reglas es retrospectiva.

## C3. Concordancia y desacuerdos

Para medir concordancia se adopta provisionalmente calidad distinta de 1 como positivo. Solo se comparan minutos evaluables por ambos métodos con etiqueta. Los huecos, centinelas y ventanas sin historia suficiente se separan de la matriz. Precisión = VP/(VP+FP), exhaustividad = VP/(VP+FN) y F1 = 2VP/(2VP+FP+FN). Los términos positivo y negativo se refieren a la codificación de origen. El desbalance hace poco informativa la exactitud global.

![Precisión y exhaustividad por estación y método](metricas.png)

| Estación | Positivos / evaluables | Precisión reglas / IF | Exhaustividad reglas / IF | F1 reglas / IF |
|---|---|---|---|---|
| 367 | 294 / 87.830 | 0,87 % / 2,34 % | 2,04 % / 82,65 % | 0,012 / 0,046 |
| 803 | 9.967 / 87.731 | 48,38 % / 49,95 % | 20,27 % / 25,55 % | 0,286 / 0,338 |
| 6004 | 797 / 85.594 | 85,45 % / 10,71 % | 5,90 % / 8,16 % | 0,110 / 0,093 |
| 35 | 50 / 87.838 | 6,51 % / 4,34 % | 100 % / 68 % | 0,122 / 0,082 |

**Casos de desacuerdo y decisión**

- **367.** El bosque identifica los 222 casos evaluables 1511, pero también 10.133 minutos de código 1. El máximo de la cuadrícula favorece una cola del 10 %. Con esa carga, usar IF para ordenar inspecciones y evitar avisos automáticos.
- **803.** La intersección logra 94,33 % de precisión y solo 13,68 % de exhaustividad. La unión sube a 32,15 % de exhaustividad y baja a 40,92 % de precisión. Conservar la unión como registro y priorizar la intersección sin silenciar el monitoreo del nivel. Ambos omiten 4.499 casos 1502.
- **6004.** Ambos omiten 618 de los 619 casos 1582. El grupo contiene radiaciones pequeñas que pueden parecer ordinarias. Las reglas tienen alta precisión para una fracción muy limitada de la señal.
- **35.** Las reglas detectan las 50 marcas 1511 y 1512, pero también 718 minutos de código 1. Un desfase entre pulsos de dos canales puede producir desacuerdos legítimos. El bosque pierde 16 casos 1512.

**Sensibilidad.** Al excluir el código 2 del cálculo externo solo cambia una observación de 803. En 35 las 2.944 filas con código 2 pertenecen a diciembre y no aportan evidencia externa sobre su semántica. La sensibilidad es limitada a estos meses. La [tabla completa](resultados.md) incluye matrices mensuales, cruce directo de detectores y soporte por código.

## C4. Clasificación de episodios relevantes

**Criterio de relevancia para C4.** Para priorizar la inspección se consideran relevantes las ausencias, los centinelas y los episodios con al menos una regla activada, con o sin coincidencia del modelo. Equivalen a las prioridades media y alta de C5. Los [1.977 episodios relevantes](../ingenieria/contraste.md) tienen una hipótesis operativa, con 1.172 de prioridad alta y 805 de prioridad media. La categoría orienta la verificación en campo y no acredita la causa. Los 6.070 episodios de prioridad baja se conservan para detectar recurrencias. Entre ellos hay 93 posibles eventos físicos y 5.977 indeterminados. Una prioridad baja no justifica borrar una lectura.

Un episodio agrupa minutos contiguos de la misma estación con idénticos motivos, hipótesis y prioridad. Un cambio de motivo divide una racha. El catálogo cubre marzo y abril en hora colombiana, incluso si falta la etiqueta original. Se detectaron 8.047 episodios. Las categorías describen hipótesis para decidir cómo tratar los datos. Los CSV no contienen diagnósticos de campo.

| Hipótesis | Evidencia y ejemplo COT | Tratamiento |
|---|---|---|
| Comunicación · 41 | Hueco de 1.752 minutos en 6004 desde el 8 de abril a las 05:41. El 25 de marzo a las 19:46 coinciden una ausencia en 367 y centinelas de 35. | Mantener ausencia explícita. La pérdida puede ocurrir en adquisición, enlace o exportación. |
| Configuración · 719 | En 803 hay 216 minutos de referencia negativa desde el 15 de abril a las 05:03. El signo depende del cero local. | Mantener escala e identificar referencia incierta. Los saltos se separan como sospecha instrumental. |
| Sensor · 530 | En 35 hay seis minutos de desacuerdo e IF desde el 29 de marzo a las 14:16. En 367 hay 16 minutos marcados tras persistencia, desde el 24 de marzo a las 06:59. | Separar canales y marcar rachas. Una diferencia de cuantización o resolución también puede explicarlas. |
| Evento físico posible · 780 | En 803 se mantienen 428 minutos con nivel alto e IF desde el 13 de marzo a las 04:15. La duración descarta un único pico aislado, pero admite tanto una creciente como un cambio instrumental sostenido. | Preservar el episodio y la magnitud. Suprimir extremos sesgaría máximos, tiempos de retorno y entrenamiento hacia condiciones ordinarias. |
| Indeterminada · 5.977 | Señal aislada del bosque sin evidencia suficiente para atribuir una de las cuatro causas. Todas son de prioridad baja. | Conservar como rareza estadística sin corrección automática. |

**Precedencia reproducible.** Hueco o centinela prevalecen. En 367, saturación o salto sugieren evento físico, persistencia sin saturación, pulso repetido o incoherencia sugieren sensor. En 803 un salto prevalece sobre el nivel alto o negativo. En 6004 el horario incompatible prevalece sobre una magnitud alta. En 35, si ambos canales son positivos se preserva la hipótesis física aunque difieran. Una discrepancia unilateral sugiere sensor y un salto sin discrepancia admite inicio o fin de lluvia. La confianza causal es limitada incluso con acuerdo de detectores.

## C5. Banderas propuestas y diccionario inferido

Conservar calidad original. Añadir campos separados para disponibilidad, motivos deterministas, detección IF, versión, hipótesis y prioridad. Estados propuestos: **NE** sin evaluación suficiente, **OK** controles aplicables superados, **OBS** singularidad estadística, **SOS** regla activada y **AUS** falta de observación o centinela. Precedencia AUS, SOS, NE, OBS, OK. Prioridad alta para ausencias, magnitud marcada como alto o coincidencia de detectores, media para otras reglas y baja para IF solo. La prioridad ordena revisión técnica, sin establecer una alerta pública.

Las siguientes asociaciones se derivan de [distribuciones por código](../eda/distribuciones.md) y [activaciones](resultados.md). Son específicas de cada red. No se deduce una estructura decimal universal.

| Estación | Código | Asociación observada y alcance |
|---|---|---|
| Todas | 1 | Categoría dominante y referencia operativa. Contiene negativos de nivel y discordancias de lluvia. |
| 803 y 35 | 2 | Categoría alternativa de significado incierto. En 35 se concentra en diciembre. |
| 367 | 154 | Humedad del 100 % en los 105 registros. Compatible con saturación. |
| 367 | 1511 | Los 508 registros tienen p de 0,01. Posible señal de pulso mínimo. |
| 367 | 1567 | Velocidad cero en 46 de 72. Asociación parcial con calma. |
| 803 | 151 y 251 | Medianas respectivas de 164,9 y 157,7. Asociación con niveles altos, sin diagnóstico exclusivo. |
| 803 | 1502 y 2502 | Medianas de 4,5 y 7. Hay solapamiento con 1. Origen indeterminado. |
| 803 | 1504 | Las 2.987 lecturas son negativas. El recíproco no se cumple. |
| 6004 | 1582 y 1583 | Medianas crudas 2,73 y 1.155,1. Asociación con señales bajas y altas respectivamente. Una colisión por minuto reduce en uno el soporte de 1583. |
| 35 | 1511 y 1512 | En los 43 casos 1511 solo P1 es positivo. En los 54 casos 1512 solo P2 es positivo. |
| 35 | 151 | Siete de nueve filas tienen centinelas en los dos canales. |
| 35 | 251 y 2512 | Una fila por código. Ambos canales positivos para 251 y solo P2 para 2512. Evidencia insuficiente para generalizar. |

Reproducción desde la raíz con el ZIP privado y las dependencias del [proyecto](../../README.md): ejecutar `python -m src.anomalias`. El catálogo guarda inicios con desplazamiento UTC, duraciones y clasificaciones derivadas, sin valores crudos.
