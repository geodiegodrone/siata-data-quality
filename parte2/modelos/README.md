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

Ambos enfoques reciben la misma variable rezagada 1, 2, 3, 24 y 48 horas y seno y coseno del primer y segundo armónico diario. Se fijan los parámetros para la comparación y se omiten sensores externos para evitar dependencias de sincronización.

1. **Lineal.** Autorregresión con Ridge (penalización 10) sobre predictores estandarizados dentro del entrenamiento. La regularización reduce la inestabilidad entre rezagos correlacionados.
2. **Bosque.** Random Forest con 80 árboles, mínimo de cinco muestras por hoja y semilla 42. Permite interacciones no lineales entre hora y estado reciente, con capacidad limitada para extrapolar.
3. **Base ingenua.** Última hora para temperatura y nivel, misma hora del día previo para radiación y cero para lluvia.

En P1, cada candidato separa ocurrencia e intensidad. Regresión logística o bosque clasificador estima P(P1 > 0). Ridge o bosque regresor ajustado solo a horas húmedas estima la intensidad condicional. El producto es la cantidad esperada. Se truncan a cero las cantidades negativas de lluvia y radiación. En una historia totalmente seca se devuelve cero.

## B4. Validación de origen móvil

Cada hora avanza el origen y se actualizan los rezagos con observaciones ya cerradas. Al comenzar cada mes se reentrena con toda la historia anterior. Diciembre inicia el ajuste, enero genera errores de calibración y febrero, marzo y abril forman la evaluación secuencial. Por ejemplo, marzo utiliza parámetros ajustados hasta febrero y errores de febrero obtenidos con el ajuste anterior. Ningún rezago usa el propio objetivo. Una prueba altera el futuro y comprueba que predicciones, escala e intervalos hasta el corte permanecen idénticos.

MAE promedia errores absolutos y RMSE es la raíz del error cuadrático medio. MASE promedia cada error absoluto dividido por la media de diferencias absolutas horarias consecutivas del entrenamiento de su corte. Esta escala común de persistencia explica por qué la referencia puede diferir de 1. La comparación directa usa las mismas horas dentro de cada variable. Brier promedia el error cuadrático de la probabilidad frente al indicador de lluvia. Menor es mejor.

| Variable | N | MAE base / lineal / bosque | RMSE base / lineal / bosque | MASE base / lineal / bosque |
|---|---:|---|---|---|
| t | 2.131 | 0,754 / 0,436 / 0,435 | 1,101 / 0,721 / 0,723 | 1,020 / 0,590 / 0,589 |
| nivel | 2.113 | 2,333 / 2,532 / 3,085 | 17,527 / 16,506 / 17,614 | 1,117 / 1,198 / 1,471 |
| radiacion | 2.026 | 84,48 / 58,02 / 51,50 | 174,90 / 103,31 / 101,59 | 1,109 / 0,762 / 0,676 |
| p1 | 2.125 | 0,231 / 0,377 / 0,342 | 1,724 / 1,703 / 1,663 | 0,690 / 1,125 / 1,021 |

## B5. Incertidumbre y calibración

![Pronósticos a una hora e intervalos para la semana del episodio de marzo](pronosticos.png)

La figura ilustra una semana con cambios grandes en nivel. Las métricas incluyen todas las horas evaluables de los tres meses. Cada intervalo suma y resta al pronóstico el error absoluto ordenado de rango techo(0,90 × (n+1)) del mes previo. El límite inferior se restringe a cero para lluvia y radiación. Se comparan el radio global y una variante por grupos con al menos 40 errores previos, usando el global si faltan casos. Solo se emplean grupos conocidos al emitir el pronóstico.

| Serie y método | Cobertura global del intervalo elegido | Prueba de estrés |
|---|---:|---|
| t · Lineal | 90,85 % | En 124 horas sobre 25 °C cubre 71,77 %. |
| nivel · Base | 91,34 % | En 23 horas sobre 100 unidades cubre 47,83 %. |
| radiacion · Bosque | 90,67 % | Separar 07–17 COT del resto eleva cobertura en esa franja de 77,04 a 89,78 %. |
| p1 · Bosque | 88,75 % | Separar por probabilidad pronosticada inferior a 0,10 o desde 0,10 eleva cobertura en 186 horas húmedas de 45,70 a 54,30 %. |

Los cortes de estrés son descriptivos, sin carácter de umbral oficial. En precipitación se acepta una pérdida de cobertura total frente al 89,79 % global para cubrir más episodios húmedos. El ancho medio aumenta de forma útil solo si reduce omisiones relevantes. En radiación el ancho medio de la variante es 213,57 y el diurno 506,52. La dependencia temporal y el cambio de régimen impiden garantizar el 90 %. Se compararon estas variantes en el mismo periodo, por lo que la elección es exploratoria y carece de una evaluación externa independiente.

## B6. Decisión por uso

- **Temperatura.** Elegir Ridge por menor RMSE y sencillez ante la diferencia mínima de MAE con el bosque. Comunicar la menor cobertura en calor alto.
- **Nivel.** Mantener persistencia para seguimiento ordinario por menor MAE. Ridge reduce RMSE, pero no cubre ninguna de las 23 horas de nivel alto. Ante crecidas, priorizar observaciones y protocolo de vigilancia. Ni la persistencia ni la media horaria sirven como alerta autónoma.
- **Radiación.** Elegir bosque con calibración por franja. Reduce los tres errores frente a ambas alternativas. Nubosidad súbita y pérdidas de telemetría afectan su desempeño.
- **Precipitación.** Usar la probabilidad del bosque y presentar la cantidad como expectativa. El pronóstico cero gana en MAE global, pero pierde en Brier (0,0875 frente a 0,0596) y MAE húmedo (2,642 frente a 2,334). Los inicios súbitos de tormenta siguen mal cubiertos. Evitar interpretar un límite superior bajo como garantía de tiempo seco.

Reproducir con los [comandos del proyecto](../../README.md). Los datos originales y las predicciones individuales permanecen fuera de Git. Se publican resúmenes y figuras.
