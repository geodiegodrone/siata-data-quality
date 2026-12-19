# 1.5 Normas y estándares

| Estándar | Tema | Práctica propuesta para SIATA |
|---|---|---|
| DAMA-DMBOK 2 | Gobierno y dimensiones de calidad | Asignar a un responsable de la red de nivel la aprobación de las metas de completitud y consistencia y registrar quién resuelve cada incumplimiento. |
| ISO 8000 e ISO/IEC 25012 y 25024 | Modelo y medición de calidad | Versionar en el catálogo la ficha de completitud de cada variable con su definición, numerador, denominador, exclusiones y frecuencia de cálculo para comparar estaciones con distintas cadencias. |
| ISO 19115 y 19157 | Metadatos y calidad geoespacial | Publicar junto a cada ubicación de estación el sistema de referencia, la fecha y el método de levantamiento y el resultado de contrastar su posición con una referencia de mayor exactitud. |
| OMM n.º 8 y n.º 100 | Instrumentos y series climatológicas | Vincular cada cambio de sensor con su calibración y un análisis de continuidad de la serie que documente posibles rupturas antes de calcular tendencias. |
| OMM n.º 1131 y metadatos WIGOS | Gestión de calidad y estaciones | Abrir una acción correctiva ante una reubicación sin documentar y cerrarla tras verificar el historial de emplazamiento, instrumento y fecha de vigencia asociado al identificador de estación. |
| [FAIR](https://doi.org/10.1038/sdata.2016.18) | Acceso y reutilización | Registrar cada versión del producto autorizado en un catálogo indexable con identificador persistente, acceso por HTTPS, esquema interoperable, unidades, procedencia y licencia explícita. |

# 1.6 Cadena de control meteorológico

La estación 367 registra observaciones por minuto. Se interpreta h como humedad relativa en porcentaje y se supone que vv y vv_max representan media y máximo con la misma unidad y ventana. Estas hipótesis requieren confirmación con el catálogo del operador. Los umbrales siguientes son propuestas locales.

| Etapa | Prueba y umbral de activación | Bandera propuesta | Acción |
|---|---|---|---|
| 1. Formato e identidad | Fecha ISO ilegible, fuera del periodo o con segundos o microsegundos distintos de cero, o más de una fila para la misma estación y minuto exacto | FORMATO o DUPLICADO | Separar filas ambiguas y verificar reloj y retransmisiones antes de elegir una lectura. |
| 2. Disponibilidad | Cero filas en un minuto esperado, o humedad o componentes del viento sin número finito o iguales a −999 | HUECO, FALTA_H o FALTA_VIENTO | Revisar telemetría y distinguir pérdida de fila de pérdida de canal. |
| 3. Dominio | h menor que 0 o mayor que 100 bajo la convención de publicación adoptada | RANGO_H | Revisar escala y unidad, excluir solo esa humedad del cálculo temporal. |
| 4. Cambio temporal | Diferencia absoluta entre humedades válidas consecutivas mayor que 2,12 puntos porcentuales en un minuto | SALTO_H | Contrastar con lluvia, temperatura y estaciones cercanas antes de corregir. |
| 5. Persistencia | Al menos 60 lecturas válidas consecutivas idénticas a la precisión registrada | PERSISTE_H | Desde la lectura 60 revisar saturación, redondeo y estado del sensor. |
| 6. Coherencia interna | Media del viento superior al máximo de la misma ventana, con ambos valores disponibles | VIENTO | Revisar sincronización, unidades y definición del máximo. |

**Decisión por variable.** Se conserva el código original de calidad y se añaden motivos por regla, instante y versión. Una fila ilegible se identifica en el lote de origen. Los huecos, duplicados y valores ausentes o fuera de dominio interrumpen la comparación de humedad. El viento se evalúa independientemente cuando existe una fila única. Una regla sin insumos queda sin evaluar. Una observación puede acumular motivos y superar un control no certifica exactitud.

**Fundamento.** El límite de salto es el [percentil 99,5 de diciembre](02_indicadores.md), calculado antes del periodo de evaluación. La persistencia de una hora abre una revisión al cierre de una ventana operativa completa. El umbral depende de la resolución y debe contrastarse con bitácoras antes de automatizar decisiones. Aplicarlo a ceros de lluvia durante tiempo seco generaría falsas alarmas. La desigualdad del viento se deriva de la definición de máximo.

## Contraste con la estación 367

Entre enero y abril de 2026 se detectaron 32 minutos ausentes, 1.134 saltos de humedad y 293 minutos marcados por persistencia en 16 episodios. Se cuentan los minutos desde la lectura 60 de cada racha. En 135 de los minutos marcados la humedad fue del 100 %. La saturación atmosférica y el límite de la escala pueden producir esa meseta. Antes de atribuirla al instrumento se requiere corroboración independiente.

Las demás reglas produjeron cero marcas en este periodo. Las [pruebas de frontera](../tests/test_control.py) verifican también esas ramas. La suma de marcas no representa un total de fallas confirmadas.

**Reproducción.** Ejecutar los comandos del [README](../README.md) en orden. El [control](../src/control.py) procesa la extracción de la estación 367 y emite únicamente agregados. Diciembre queda reservado para calibración.
