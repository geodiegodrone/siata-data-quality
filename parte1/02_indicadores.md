# 1.3 Indicadores de calidad

Se adoptan completitud y consistencia de [ISO/IEC 25012](https://www.iso.org/standard/35736.html) y validez de DAMA-DMBOK 2, capítulo 13. Los límites son propuestas operativas propias. Se distinguen las observaciones ausentes, las disponibles fuera de dominio y los cambios sospechosos entre observaciones válidas.

## Regla común de decisión

En cada ficha se cuentan f fallos sobre n oportunidades. El máximo aceptable es A = piso(n × a/100). El máximo en alerta es B = máximo(A + 1, piso(n × b/100)). Se clasifica como aceptable si f ≤ A, alerta si A < f ≤ B y crítico si f > B. Con menos de dos oportunidades se muestra «sin evaluación» y se amplía la ventana. Al faltar toda la telemetría se sigue evaluando completitud contra el calendario. Mostrar siempre n y las ausencias, incluso si los otros indicadores no se pueden evaluar.

El mínimo de un caso en alerta evita saltar directamente al estado crítico por redondeo. En 60 minutos, una incidencia equivale a 1,67 %. Para validez, el límite porcentual de 1 % por sí solo dejaría la alerta vacía. En un día completo se admiten hasta 14 incidencias en alerta y la 15.ª activa revisión crítica. El color dirige la revisión técnica. Una alerta a la población exige el protocolo operativo correspondiente.

## I. Completitud temporal

| Campo | Especificación |
|---|---|
| Dimensión y objetivo | Completitud. ¿Qué proporción del calendario tiene medición disponible? |
| Fórmula | C = 100 D/E. E son intervalos programados y D los que contienen al menos un valor finito sin centinela. n = E y f = E − D. |
| Unidad y periodicidad | Porcentaje por hora cerrada y recálculo diario. |
| Fuente y agregación | Telemetría y calendario por estación y variable. Las caídas imprevistas permanecen en E. |
| Semáforo y fundamento | a = 1, b = 5. En 60 minutos se exige continuidad para verde, se revisan de una a tres ausencias y se escala desde cuatro. Se propone limitar la pérdida tolerable a un minuto de cada veinte mientras operación define su margen de reacción. |
| Responsable y acción | Telemetría comprueba reloj y cola en alerta. En crítico activa respaldo y recupera el búfer. En verde mantiene seguimiento. |
| Sesgo y mitigación | El porcentaje oculta huecos consecutivos. Revisar también el hueco máximo y escalar si agota el tiempo de respuesta. |
| Evidencia | Estación 35, por canal, 217.433/217.440 = 99,9968 % tras excluir siete centinelas. |

## II. Validez de dominio

| Campo | Especificación |
|---|---|
| Dimensión y objetivo | Validez. ¿Cuántas mediciones disponibles respetan el dominio físico documentado? |
| Fórmula | V = 100 R/N. N son lecturas con regla aplicable y R las que cumplen sus límites inclusivos. n = N y f = N − R. |
| Unidad y periodicidad | Porcentaje por hora cerrada y recálculo diario. |
| Fuente y agregación | Lecturas y catálogo de unidades por estación y variable. Resolver duplicados antes de evaluar y registrar conflictos aparte. |
| Semáforo y fundamento | a = 0, b = 1. Cada violación de un límite duro exige revisión. Se distingue el caso aislado de la repetición, con una tolerancia provisional de un caso por cien y el ajuste para ventanas cortas. |
| Responsable y acción | Calidad mantiene seguimiento en verde y verifica unidades y aísla lecturas en alerta. En crítico instrumentación contrasta con patrón y revisa configuración. |
| Sesgo y mitigación | Verificar unidad y referencia antes de usar en producción. Un nivel negativo puede ser legítimo. Sin regla aplicable informar la exclusión. |
| Evidencia | Bajo el supuesto de humedad relativa en %, 217.397/217.397 observaciones de la estación 367 cumplen [0,100]. El archivo permite verificar el cálculo, pero carece de fallos de dominio para estimar la sensibilidad a errores reales. |

## III. Consistencia temporal

| Campo | Especificación |
|---|---|
| Dimensión y objetivo | Consistencia. ¿Son compatibles los cambios sucesivos con la dinámica histórica? |
| Fórmula | T = 100 (P − S)/P. P cuenta pares válidos consecutivos a la cadencia nominal y S los cambios absolutos estrictamente superiores al umbral. n = P y f = S. Se asigna cada par al instante final. |
| Unidad y periodicidad | Porcentaje por hora cerrada y recálculo diario. |
| Fuente y agregación | Serie validada e histórico anterior por estación, variable y cadencia. Para viento usar la distancia angular mínima. |
| Semáforo y fundamento | a = 1, b = 3. Con el percentil 99,5 se espera aproximadamente 0,5 % de excedencias en condiciones estables. Revisar al superar dos veces esa tasa y escalar al superar seis, con ajuste discreto. Son criterios de priorización, sin asumir independencia entre minutos. |
| Responsable y acción | Hidrología mantiene seguimiento en verde, contrasta estaciones cercanas en alerta y verifica inmediatamente eventos críticos antes de descartar una creciente. |
| Sesgo y mitigación | El régimen puede cambiar. Estratificar con más historia. Si la intermitencia da un límite cero, usar un límite instrumental documentado o dejar sin evaluación. |
| Evidencia | Humedad 367, enero a abril de 2026. Con 1.134 excedencias sobre 172.751 pares se obtiene 99,3436 %. |

Para la red se suman numeradores y denominadores por variable y se informa también la peor estación para visibilizar las de menor frecuencia. Los ejemplos de periodo completo ilustran las fórmulas. Para decidir se recalcula cada ventana.

### Sensibilidad del umbral de humedad

En diciembre de 2025 se ordenaron 44.622 cambios absolutos entre minutos contiguos y se tomó el rango superior entero de q × 44.622, contando desde uno. Se congeló cada límite antes de evaluar enero–abril. Se redondean las diferencias a ocho decimales para evitar que la representación binaria altere los empates. No se cruzan huecos ni la frontera de calibración.

| Percentil | Límite en puntos porcentuales por minuto | Excedencias | T | Horas críticas |
|---|---:|---:|---:|---:|
| 99 | 1,76 | 2.153 | 98,7537 % | 466 |
| 99,5 | 2,12 | 1.134 | 99,3436 % | 246 |
| 99,9 | 3,18 | 234 | 99,8645 % | 44 |

Se conserva 99,5 como punto de partida intermedio. El extremo inferior aumenta la carga de revisión y el superior omite cambios moderados. Las horas críticas indican excedencias agrupadas. Para elegir el límite operativo se requiere contrastarlas con bitácoras de mantenimiento y eventos reales. Un solo mes de referencia limita la representación estacional.

# 1.4 Implementación de completitud

[Función cobertura](../src/perfil.py) recibe una tabla iterable de codigo, fecha_hora, valor y calidad por variable. La calidad original se conserva sin suponer que el código 1 equivale a medición correcta. Se usa el intervalo [inicio, fin) y se cuenta una vez cada bloque con valor disponible. El primer instante debe coincidir con el origen del calendario. Para cambios de frecuencia se divide el periodo en tramos y se suman D y E antes de calcular el porcentaje. Un desplazamiento de reloj puede mover una lectura al bloque equivocado y requiere una revisión separada.

Para diciembre de 2025 a abril de 2026 se asume operación continua al minuto en la hora del archivo. El piranómetro cubre 214.823 de 217.440 intervalos (98,7964 %). Cada canal de lluvia cubre 217.433 (99,9968 %) al excluir −999. Son cifras del periodo y no sustituyen el semáforo horario. Reproducción y pruebas en el [README](../README.md).


Las fechas sin desplazamiento se interpretan provisionalmente en America/Bogota. Las fechas con desplazamiento se convierten a esa zona antes de agrupar. Un formato ilegible detiene el cálculo con la estación identificada para evitar pérdidas silenciosas. La variable calidad se conserva como contexto para análisis posterior. Los indicadores y el análisis de sensibilidad se reproducen con [este módulo](../src/indicadores.py).
