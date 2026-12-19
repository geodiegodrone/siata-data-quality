# D · Relaciones entre estaciones

[Tablas y curvas completas](resultados.md) · [Cálculo reproducible](../../src/relaciones.py) · [Pruebas](../../tests/test_relaciones.py)

## D1 · ¿Qué información comparten las columnas?

Se conserva la ventana propia de cada archivo para los pares por minuto. Se excluyen centinelas y ausencias por par. El identificador es constante y los códigos de calidad son categorías.

- **367.** Temperatura y humedad relativa varían en sentido opuesto (r = −0,948), compatible con el aumento de presión de vapor de saturación al calentarse el aire. La velocidad y su máximo comparten señal (r = 0,875). Para las direcciones se mide el arco menor con velocidad positiva, de modo que 359° y 1° distan 2°. La mediana es 12° y el percentil 90 alcanza 95°. La dirección de la ráfaga puede diferir considerablemente de la media.
- **35.** Entre p1 y p2, r pasa de 0,843 a 0,714 al restringir a los 3.119 minutos con algún canal positivo. Spearman cae de 0,600 a 0,242. Los ceros compartidos influyen en la concordancia. Al acumular por hora en la ventana común r alcanza 0,998. Ese resultado admite diferencias en el minuto de registro y también sesgos de escala. Por sí solo no acredita intercambiabilidad.
- **803.** La mediana de nivel con código 151 es 164,9 frente a 2,6 con código 1. Los saltos absolutos medianos respecto al minuto anterior son 0,1 y 0,2. El primer grupo destaca por su magnitud incluso con cambios pequeños.
- **6004.** Para el código 1583 la mediana de radiación es 1.153,8 y la del salto absoluto es 19,6. Ambas son cero con código 1, que incluye noches. En estas dos estaciones solo hay una magnitud física. Las etiquetas podrían derivarse de ella y por tanto no constituyen validación independiente.

## D2 · ¿Cómo se relacionan las estaciones y con qué desfase?

Tras [alinear los relojes](../eda/README.md) en America/Bogota hay 3.619 horas comunes. Para radiación, temperatura y nivel se exige al menos 90 % de minutos para calcular la media. Para la lluvia se suman únicamente horas completas, evitando subestimar acumulados. Se conservan extremos y códigos diversos, sin imputar. Se desplaza Y en la rejilla antes de excluir pares incompletos. Un k positivo compara X ahora con Y más tarde.

![Seis correlaciones cruzadas entre −6 y +6 horas](rezagos.png)

En las seis parejas de estaciones, la relación ajustada más marcada es radiación–temperatura a +1 h (r = 0,491 frente a 0,305 a −1 h). La ventana de seis horas explora respuestas intradiarias. Para lluvia de 35 frente al cambio horario de nivel de 803, |r| queda por debajo de 0,010 entre 0 y +3 h con ambos canales. Una respuesta localizada o más lenta podría quedar oculta. Sin coordenadas y delimitación de cuenca verificadas, la separación espacial puede desacoplar la lluvia medida de la que alimenta el cauce. No se puede inferir distancia ni tiempo de tránsito del pico de correlación.

## D3 · ¿Cuánto explica el ciclo compartido?

Se resta a cada variable su media del mismo mes y hora local. Como comprobación adicional se toman primeras diferencias de la serie original entre horas consecutivas.

A desfase cero, temperatura–nivel pasa de ρ = 0,409 a 0,052 tras el ajuste. Su asociación en rangos es sensible al ciclo común, aunque persiste cierta covariación en diferencias (ρ = 0,265). Radiación–temperatura conserva señal en los tres cálculos (r = 0,711, 0,428 y 0,480). El ajuste usa medias del propio periodo con fines descriptivos. No simula un pronóstico en tiempo real.

## D4 · ¿Cuándo conviene Spearman?

Pearson cuantifica asociación lineal y da mayor influencia a valores extremos. Spearman usa rangos medios en empates y permite detectar relaciones monótonas curvas. Es útil ante los regímenes de nivel de 803, donde temperatura–nivel presenta r = −0,017 pese a la asociación positiva en rangos. Con lluvia, los numerosos empates en cero limitan la discriminación, de ahí el contraste por minutos activos de D1.

## D5 · ¿Una hora más soleada de lo habitual precede a una hora más cálida?

La hipótesis de calentamiento superficial anticipa correlación positiva entre anomalías de radiación de 6004 de 07 a 16 h inclusive y temperatura de 367 una hora después. Se contrasta frente a r ≤ 0 con el mismo desfase en ambos periodos. El contraste se considera favorable si el límite inferior del intervalo bilateral del 95 % supera cero.

| Periodo | Pares | r | IC del 95 % | ρ |
|---|---:|---:|---:|---:|
| Diciembre–febrero | 879 | 0,602 | 0,525 a 0,667 | 0,581 |
| Marzo–abril | 592 | 0,537 | 0,396 a 0,653 | 0,476 |

Se remuestrean con reemplazo días completos de pares disponibles (2.000 réplicas, semilla 367, percentiles 2,5 y 97,5). Se mantiene la dependencia intradiaria y se condiciona a las medias estacionales estimadas. La persistencia entre días puede estrechar artificialmente el intervalo.

El contraste respalda la hipótesis en los 60 días con pares de marzo y abril. Los cinco meses muestran signo positivo, con r desde 0,358 en abril hasta 0,687 en enero. La nubosidad, la advección y la persistencia térmica pueden influir en ambas series. La evidencia permite hablar de asociación temporal, sin atribuir causalidad ni afirmar que una hora sea el único desfase plausible.
