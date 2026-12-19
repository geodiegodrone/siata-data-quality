# Tarea B · Pronóstico de la hora siguiente

**Decisión.** Usar regresión lineal regularizada para temperatura y bosque aleatorio para radiación. Conservar persistencia para el nivel ordinario y el bosque de dos etapas como apoyo para lluvia. Los resultados en condiciones críticas impiden utilizar estos pronósticos como disparadores autónomos de alertas.

[Resultados por mes, variable y método](resultados.md) · [Implementación](../../src/modelos.py) · [Pruebas](../../tests/test_modelos.py)

## B1. Variable, escala y tratamiento

El horizonte de una hora coincide con la agregación de calidad y permite comparar sensores con dinámicas distintas. Al inicio de la hora t se estima el intervalo [t, t+1 h) suponiendo disponible la hora anterior completa. No simula latencias de transmisión ni sustituye la vigilancia por minuto.

Se reutiliza la [preparación de A](../eda/README.md) sobre los cuatro archivos verificados. Se conserva el primer registro de cada minuto, se enmascara −999 y se trabaja en America/Bogota. La conversión de 6004 desde UTC se fijó con diciembre. La intersección de calendarios comprende desde el 1 de diciembre de 2025 a las 00 hasta el 30 de abril de 2026 a las 18, ambas horas incluidas. Se preservan los huecos. Si falta el objetivo o un rezago requerido, se excluye esa hora para los tres métodos y se informa N. Las métricas describen las horas evaluables, con posible sesgo si una falla coincide con tiempo extremo.

| Estación y variable | Motivo | Operación |
|---|---|---|
| 367 · t | Ciclo térmico regular para contrastar persistencia con hora solar | Media con al menos 54 minutos válidos de 60. |
| 803 · nivel | El costo de perder una creciente justifica evaluar extremos aparte | Media con el mismo mínimo. Conservar negativos y picos en escala de origen. La media puede atenuar el máximo instantáneo. |
| 6004 · radiacion | Permite medir la contribución de la estacionalidad diaria | Media con al menos 90 % de cobertura. Las ausencias largas quedan sin rellenar. |
| 35 · p1 | Canal principal por convención reproducible. Evita sumar canales posiblemente redundantes. | Suma de 60 incrementos disponibles. Una hora parcial queda ausente, pues omitir minutos podría subestimar el total. |

Las unidades °C, W/m² y mm por hora son inferidas. No se filtra por calidad ni se usa su código como predictor porque se desconoce cuándo fue asignado.

## B2. Descomposición, estacionariedad y memoria

![Tendencia, ciclo diario y dispersión residual](componentes.png)

Se descompone cada serie en tendencia, componente por hora y residuo. La tendencia usa una media centrada de 25 horas con al menos 20 observaciones. El ciclo promedia las desviaciones de la tendencia en cada hora y se centra en cero. El residuo se obtiene por diferencia. El gráfico resume la tendencia y la desviación estándar residual por día. Este diagnóstico retrospectivo usa el periodo completo y queda fuera del entrenamiento, escalado y calibración.

Se contrastan media, desviación estándar y correlaciones de Pearson a 1 y 24 horas por mes, manteniendo los huecos en su posición. Es un diagnóstico de estabilidad de momentos, sin afirmar estacionariedad estricta.

- **Temperatura.** r1 supera 0,92 cada mes. En abril r24 baja de 0,87 a 0,31 en los residuos. La amplitud diaria de 7,89 °C hace inadecuada una media constante a todas las horas.
- **Nivel.** La desviación estándar pasa de 58,09 en diciembre a 1,75 en enero y 50,71 en marzo. La memoria cambia por régimen y persiste estructura residual a 24 horas. Una estacionalidad fija ofrece poca protección ante saltos.
- **Radiación.** r24 se sitúa entre 0,84 y 0,90 y cae a 0,10–0,34 al retirar ciclo y tendencia. La alternancia día/noche cambia tanto la media como la dispersión.
- **Lluvia.** r24 permanece cerca de cero y r1 varía entre 0,10 y 0,35. La desviación estándar de abril casi duplica la de diciembre. Los episodios aislados dominan la variación y la descomposición aditiva sirve solo para diagnóstico.

## B3. Dos enfoques y referencia

Ambos enfoques reciben la misma variable rezagada 1, 2, 3, 24 y 48 horas y seno y coseno del primer y segundo armónico diario. Se ajustan los hiperparámetros con validación interna y se omiten sensores externos para evitar dependencias de sincronización.

1. **Lineal.** Autorregresión con Ridge sobre predictores estandarizados dentro del entrenamiento. La regularización reduce la inestabilidad entre rezagos correlacionados.
2. **Bosque.** Random Forest con 80 árboles, mínimo de muestras por hoja seleccionado en cada corte y semilla 42. Permite interacciones no lineales entre hora y estado reciente, con capacidad limitada para extrapolar.
3. **Base ingenua.** Última hora para temperatura y nivel, misma hora del día previo para radiación y cero para lluvia.

En P1, cada candidato separa ocurrencia e intensidad. Regresión logística o bosque clasificador estima P(P1 > 0). Ridge o bosque regresor ajustado solo a horas húmedas estima la intensidad condicional. El producto es la cantidad esperada. Se truncan a cero las cantidades negativas de lluvia y radiación. Con historial de ajuste seco se pronostica cero. Si faltan positivos en toda la validación interna, el ajuste de intensidad se detiene explícitamente.

## B4. Validación de origen móvil

### Validación cruzada temporal anidada

**Unidad de predicción.** Para estimar la hora t, los últimos datos admisibles pertenecen a t−1. Dentro de cada semana de validación se actualizan los rezagos al cerrar cada hora. El modelo permanece congelado durante la semana. La operación presupone disponibilidad inmediata al cierre. Con un retraso de telemetría habría que desplazar los predictores o aumentar la separación entre entrenamiento y evaluación.

**Selección interna.** Para cada inicio de mes M, se reserva una semana consecutiva en cada uno de tres pliegues. El entrenamiento comienza siempre en diciembre y termina justo antes de la semana reservada. Las fechas de corte se fijan sobre el calendario colombiano, incluso con horas faltantes. El escalado se aprende dentro de cada entrenamiento. La variable objetivo horaria no se solapa con la siguiente, por lo que se utiliza separación de cero horas.

| Pliegue | Fin exclusivo del ajuste | Validación semiabierta | Ejemplo para abril |
|---|---|---|---|
| 1 | M − 21 días | [M − 21, M − 14) | 11–17 de marzo |
| 2 | M − 14 días | [M − 14, M − 7) | 18–24 de marzo |
| 3 | M − 7 días | [M − 7, M) | 25–31 de marzo |

**Espacio de búsqueda exhaustiva.** Se incluyen los parámetros previos como candidatos y como controles externos fijos.

| Estimador | Valores explorados | Criterio interno |
|---|---|---|
| Ridge | α en 0,01 / 0,1 / 1 / 10 / 100 / 1.000 | Error cuadrático medio |
| Logística de ocurrencia | C en 0,001 / 0,01 / 0,1 / 1 / 10 / 100 | Brier |
| Bosque regresor | Hoja mínima 2, 5 o 15 × máximo de atributos raíz cuadrada o totalidad | Error cuadrático medio |
| Bosque clasificador | Misma cuadrícula de seis combinaciones | Brier |

La penalización controla la sensibilidad a rezagos correlacionados. En el bosque, el tamaño de hoja regula el suavizado y el número de atributos controla la diversidad de árboles. Se mantienen 80 árboles y semilla 42 para comparar configuraciones al mismo costo aproximado. En lluvia se selecciona el clasificador sobre todas las horas y el regresor sobre las húmedas. Así se distinguen los errores de ocurrencia e intensidad. El producto de ambas estimaciones se evalúa en la ventana externa. Esta estrategia no garantiza minimizar conjuntamente el error del producto.

La pérdida media agrupa todos los errores individuales de los tres pliegues, ponderando cada semana por sus horas evaluables. Un empate exacto se resuelve por orden de la cuadrícula. Se vuelve a ajustar la configuración elegida con toda la historia anterior a M. [Resultados de cada combinación, tamaños de muestra y ganadores](busqueda.md).

**Evaluación externa.** El procedimiento se ejecuta para enero (calibración inicial) y para febrero, marzo y abril (tres meses de prueba secuencial). Cada mes usa las decisiones y observaciones disponibles hasta ese momento. El radio se calcula con los errores externos del mes anterior, aunque hayan cambiado los parámetros. Esto reproduce la recalibración mensual y permite que un cambio de régimen deteriore la cobertura. En la selección de intensidad para enero hubo 8, 10 y 0 horas húmedas por semana. El tercer pliegue seco no aporta error de intensidad y se señala con un guion. Sí cuenta para evaluar ocurrencia. En los tres cortes de prueba todas las semanas aportaron positivos. Los tres meses de prueba ya se analizaron en la versión anterior, así que la comparación es retrospectiva y no constituye una prueba ciega independiente.

**Incertidumbre de la diferencia.** Se compara el RMSE ajustado menos el fijo en las mismas horas. Se remuestrean 2.000 veces bloques móviles completos de 168 horas con reemplazo y semilla 42, conservando emparejados los errores y huecos en su posición dentro del bloque. Se extraen suficientes semanas completas para cubrir la duración original y se informan los percentiles 2,5 y 97,5 de las diferencias. Un intervalo que incluye cero deja abierta la dirección de la mejora. El remuestreo aproxima dependencia semanal sin reentrenar modelos. Pocos meses, estacionalidad y extremos concentrados limitan su interpretación. [Comparación pareada](comparacion.md).

Cada hora avanza el origen y se actualizan los rezagos con observaciones ya cerradas. Al comenzar cada mes se reentrena con toda la historia anterior. Diciembre inicia el ajuste, enero genera errores de calibración y febrero, marzo y abril forman la evaluación secuencial. Por ejemplo, marzo utiliza parámetros ajustados hasta febrero y errores de febrero obtenidos con el ajuste anterior. Ningún rezago usa el propio objetivo. Una prueba altera el futuro y comprueba que predicciones, escala e intervalos hasta el corte permanecen idénticos.

MAE promedia errores absolutos y RMSE es la raíz del error cuadrático medio. MASE promedia cada error absoluto dividido por la media de diferencias absolutas horarias consecutivas del entrenamiento de su corte. Esta escala común de persistencia explica por qué la referencia puede diferir de 1. La comparación directa usa las mismas horas dentro de cada variable. Brier promedia el error cuadrático de la probabilidad frente al indicador de lluvia. Menor es mejor.

| Variable | N | MAE base / lineal / bosque | RMSE base / lineal / bosque | MASE base / lineal / bosque |
|---|---:|---|---|---|
| t | 2.131 | 0,754 / 0,430 / 0,434 | 1,101 / 0,718 / 0,721 | 1,020 / 0,582 / 0,586 |
| nivel | 2.113 | 2,333 / 2,533 / 3,643 | 17,527 / 16,507 / 19,682 | 1,117 / 1,199 / 1,761 |
| radiacion | 2.026 | 84,48 / 57,98 / 53,27 | 174,90 / 103,41 / 103,52 | 1,109 / 0,761 / 0,700 |
| p1 | 2.125 | 0,231 / 0,375 / 0,346 | 1,724 / 1,679 / 1,663 | 0,690 / 1,119 / 1,033 |

**¿Compensó la búsqueda?** En temperatura se redujo el RMSE de ambas familias, aunque los intervalos de la diferencia incluyen cero. En nivel la configuración previa del bosque fue mejor en la muestra. En radiación el bosque ajustado perdió 1,93 de RMSE frente al fijo (intervalo de la diferencia +0,10 a +4,97). En P1 el modelo lineal redujo el RMSE en 0,024 (intervalo −0,050 a −0,005), pero sin mejorar Brier. Esas dos diferencias son las únicas de ocho que excluyen cero en el remuestreo, sin corrección por comparaciones múltiples. El bosque fijo de radiación conserva ventaja como candidato operativo. Estos resultados desaconsejan sustituir el modelo vigente automáticamente cada mes.

## B5. Incertidumbre y calibración

![Pronósticos a una hora e intervalos para la semana del episodio de marzo](pronosticos.png)

La figura ilustra una semana con cambios grandes en nivel. Las métricas incluyen todas las horas evaluables de los tres meses. Cada intervalo suma y resta al pronóstico el error absoluto ordenado de rango techo(0,90 × (n+1)) del mes previo. El límite inferior se restringe a cero para lluvia y radiación. Se comparan el radio global y una variante por grupos con al menos 40 errores previos, usando el global si faltan casos. Solo se emplean grupos conocidos al emitir el pronóstico.

| Serie y método | Cobertura global del intervalo elegido | Prueba de estrés |
|---|---:|---|
| t · Lineal | 90,71 % | En 124 horas sobre 25 °C cubre 70,97 %. |
| nivel · Base | 91,34 % | En 23 horas sobre 100 unidades cubre 47,83 %. |
| radiacion · Bosque | 90,47 % | Separar 07–17 COT del resto eleva cobertura en esa franja de 75,84 a 89,18 %. |
| p1 · Bosque | 85,36 % | Separar por probabilidad pronosticada inferior a 0,10 o desde 0,10 eleva cobertura en 186 horas húmedas de 44,62 a 53,23 %. |

Los cortes de estrés son descriptivos, sin carácter de umbral oficial. En precipitación se acepta una pérdida de cobertura total frente al 90,64 % global para cubrir más episodios húmedos. El ancho medio aumenta de forma útil solo si reduce omisiones relevantes. En radiación el ancho medio de la variante es 214,69 y el diurno 509,28. La dependencia temporal y el cambio de régimen impiden garantizar el 90 %. Se compararon estas variantes en el mismo periodo, por lo que la elección es exploratoria y carece de una evaluación externa independiente.

### Qué ocurre al superar la banda

El [contraste reproducible](../ingenieria/contraste.md) distingue los errores por dirección. De 23 horas con nivel superior a 100, ocho quedaron por encima de la banda de persistencia y cuatro por debajo. Estas horas se concentran en solo cinco días. Tratarlas como 23 eventos independientes exageraría la evidencia. En P1, el bosque dejó 78 de las 186 horas húmedas por encima del límite superior y nueve por debajo. En consecuencia, una banda baja no descarta precipitación importante.

Los subconjuntos de nivel alto y lluvia se definen con la observación posterior, por lo que sirven para auditar fallos y no para seleccionar el intervalo al emitirlo. La estimación mensual usa solo datos previos, pero la elección final entre estrategias comparadas en los mismos meses es retrospectiva. Para habilitar un cambio operativo se propone congelar la estrategia antes de la siguiente temporada y medir por episodio las omisiones, las falsas alarmas y el ancho del intervalo frente al procedimiento vigente.

## B6. Decisión por uso

- **Temperatura.** Elegir Ridge por menor RMSE y sencillez ante la diferencia mínima de MAE con el bosque. Comunicar la menor cobertura en calor alto.
- **Nivel.** Mantener persistencia para seguimiento ordinario por menor MAE. Ridge reduce RMSE, pero no cubre ninguna de las 23 horas de nivel alto. Ante crecidas, priorizar observaciones y protocolo de vigilancia. Ni la persistencia ni la media horaria sirven como alerta autónoma.
- **Radiación.** Elegir bosque con calibración por franja. El bosque ajustado reduce MAE frente a Ridge con RMSE ligeramente mayor. Para operación se prefiere el bosque fijo de 80 árboles, hoja mínima 5 y todos los atributos, incluido en la búsqueda. Las figuras y métricas principales corresponden a la estrategia mensual ajustada. Nubosidad súbita y pérdidas de telemetría afectan su desempeño.
- **Precipitación.** Usar la probabilidad del bosque y presentar la cantidad como expectativa. El pronóstico cero gana en MAE global, pero pierde en Brier (0,0875 frente a 0,0601) y MAE húmedo (2,642 frente a 2,364). Los inicios súbitos de tormenta siguen mal cubiertos. Evitar interpretar un límite superior bajo como garantía de tiempo seco.

Reproducir con los [comandos del proyecto](../../README.md). Los datos originales y las predicciones individuales permanecen fuera de Git. Se publican resúmenes y figuras.
