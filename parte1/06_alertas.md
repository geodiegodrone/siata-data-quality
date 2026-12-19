# 1.10 Early Warnings for All

## a y b. Objetivo y efecto de la calidad en los cuatro pilares

La [iniciativa de Naciones Unidas descrita por la OMM](https://wmo.int/activities/early-warnings-all) busca que, al finalizar 2027, toda persona esté protegida frente a peligros meteorológicos, hidrológicos y climáticos mediante sistemas de alerta temprana multiamenaza centrados en las personas.

| Pilar | Incidencia de la calidad de los datos de SIATA |
|---|---|
| 1. Conocimiento del riesgo de desastres | Directa. Una serie que pierde sistemáticamente los picos subestima la amenaza al construir curvas de frecuencia. Para estimar riesgo hay que incorporar exposición y vulnerabilidad. |
| 2. Detección, observación, monitoreo, análisis y pronóstico | Directa. El nivel, su tendencia y su antigüedad condicionan la detección de una creciente y el tiempo disponible para anticiparla. |
| 3. Difusión y comunicación de alertas | Directa sobre el contenido. Una estación mal georreferenciada puede dirigir un aviso al territorio equivocado. La entrega también depende de los canales. |
| 4. Preparación y capacidad de respuesta | Indirecta a través de la confianza y el tiempo de reacción. La capacidad de actuar también depende de rutas, protocolos y simulacros comunitarios. |

## c. Qué sucede cuando falla un dato crítico

En la estación 803, el [perfil del nivel](../src/perfil.py) cuenta 217.318 minutos disponibles de 217.440 esperados. Quedan 122 minutos sin lectura. Su impacto depende de si coinciden con el ascenso del agua. Los escenarios siguientes ilustran riesgos y no atribuyen alertas reales a la estación.

- **Error.** Un desplazamiento del cero del sensor puede simular que el nivel supera el umbral. Si se emite una falsa alarma, la repetición puede erosionar la confianza. Verificar la referencia y contrastar con estaciones vecinas y lluvia antes de descartar un pico.
- **Ausencia.** Repetir el último nivel estable durante un hueco oculta el ascenso y puede omitir una alerta. Marcar el dato como ausente y activar vigilancia con fuentes alternas.
- **Retraso.** Una lectura alta que llega después del pico puede activar una alerta tardía. Separar tiempo observado y recibido, recalcular el margen de acción y avisar al operador de la pérdida de actualidad.

## d. Indicadores y comunicación de incertidumbre

| Indicador | Cálculo y fuente | Interpretación y acción |
|---|---|---|
| Confiabilidad de avisos emitidos | 100 × avisos confirmados / avisos con verificación cerrada. Cruzar bitácora de emisión con incidentes corroborados independientemente por gestión del riesgo, por cuenca, peligro y ventana predefinida. | Consolidar mensualmente por severidad. Agrupar actualizaciones del mismo aviso. Publicar casos pendientes y revisar falsas alarmas. Puede mejorar artificialmente si se emiten pocos avisos, por eso se contrasta con eventos omitidos. |
| Oportunidad de protección | 100 × eventos con primer aviso recibido con anticipación suficiente / eventos confirmados que requerían aviso. Comparar la hora del impacto con el acuse de recepción del canal local y el tiempo mínimo de respuesta acordado en simulacros por zona. | Evaluar tras cada evento y consolidar mensualmente. Incluir omisiones y entregas sin constancia como oportunidad no demostrada. Auditar por separado fallas de registro y demoras de transmisión. Un acuse del canal no acredita que toda la población recibió el mensaje. |

Mostrar conteos y marcar «sin evaluación» si el denominador es cero. Los CSV permiten estudiar la calidad del insumo. Para calcular estos indicadores hacen falta registros de incidentes y de entrega.

**Ejemplo ficticio de comunicación al operador**

> Cuenca en vigilancia · Estación 803. Última lectura a las 14:05, hora de Colombia. A las 14:12 llevamos siete minutos sin actualización. El nivel actual y su tendencia son inciertos. Mantenga el protocolo de vigilancia y confirme con el equipo de campo. Próxima actualización a las 14:17, incluso si persiste la interrupción.

# 1.11 Referentes nacionales e internacionales

Se comparan productos de observación de precipitación por estación. La escala diaria de NOAA permite estudiar trazabilidad histórica, pero sería insuficiente para decidir alertas por minuto.

| Aspecto | Colombia · IDEAM, Precipitación [1] | Internacional · NOAA/NCEI, GHCN-Daily v3 [2–4] |
|---|---|---|
| Publicación y acceso | Datos Abiertos Colombia publica registros de lluvia cada diez minutos y expone la ficha en JSON. | NCEI ofrece archivos diarios por estación y documentación de descarga masiva. |
| Documentación y banderas | La descripción menciona controles básicos y posibles correcciones. Las columnas publicadas en la ficha consultada no identifican una bandera de calidad por lectura. | El formato .dly separa medición, calidad y fuente. QFLAG I indica fallo de consistencia interna y K señala una racha o valor frecuente. |
| Metadatos | Códigos de estación y sensor, fecha, unidad, municipio, zona hidrográfica y coordenadas. | Inventario por estación y variable con años de cobertura, ubicación y elevación en el catálogo de estaciones. |
| Incertidumbre | La ficha advierte que los datos carecen de validación definitiva y recomienda comprobaciones adicionales según el uso. | QFLAG vacío indica que no falló ningún control aplicado. No cuantifica error instrumental. NCEI advierte que no garantiza exactitud ni completitud. |
| Gobernanza | IDEAM es la entidad responsable identificada en la ficha. La plataforma nacional difunde el conjunto e identifica su procedencia. | NCEI integra fuentes, reprocesa y documenta controles del producto versionado. |
| Licencias y reutilización | La ficha declara CC BY-SA 4.0. Atribuir y compartir las adaptaciones bajo términos compatibles, atendiendo también a los avisos de uso. | La ficha v3 solicita citar DOI, subconjunto y fecha de consulta y documenta límites de responsabilidad. No identifica allí una licencia Creative Commons equivalente. Verificar condiciones de las fuentes antes de redistribuir. |

## Tres prácticas transferibles

| Práctica | Beneficio | Esfuerzo | Riesgo y mitigación |
|---|---|---|---|
| 1. Separar calidad, método de medición y origen como en GHCN-Daily. | Distinguir un salto sospechoso de un cambio de fuente. | Medio, ampliar el esquema. | Romper lectores actuales. Conservar el código original y versionar la API. |
| 2. Publicar una ficha de estación y sensor con unidad y zona hidrográfica como IDEAM, agregando vigencia. | Evitar combinar estaciones reubicadas o unidades incompatibles. | Bajo si existe inventario. | Metadatos obsoletos. Actualizarlos en cada intervención con responsable identificado. |
| 3. Identificar cada corte histórico con versión, cita y estado de revisión, siguiendo el versionado de NOAA y las advertencias de IDEAM. | Reproducir estudios y distinguir controles automáticos de validación final. | Medio, mantener manifiestos y revisiones. | Usuarios con copias superadas. Enlazar correcciones desde cada versión. |

**Fuentes consultadas**

1. [IDEAM, ficha oficial de Precipitación, campos description, columns, attribution y license](https://www.datos.gov.co/api/views/s54a-sgyg).
2. [NCEI, producto y controles de GHCN-Daily](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily).
3. [NOAA, diccionario de formatos, inventarios y QFLAG](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt).
4. [NCEI, ficha C00861, versión 3 y condiciones de uso](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncdc:C00861).

# 1.12 Riesgos adicionales y acciones

Priorizar primero pérdidas de observación que pueden afectar simultáneamente a una población durante una emergencia y después sesgos que se acumulan en el histórico. Son hipótesis para investigar en SIATA. Las cuatro extracciones no permiten estimar su alcance.

| Prioridad | Vacío específico y consecuencia | Acción, responsable y verificación |
|---|---|---|
| 1 · Crítica | Dependencia física común. Dos estaciones de respaldo podrían compartir alimentación o antena y fallar juntas durante una tormenta. | Telecomunicaciones traza dependencias y ensaya la pérdida de cada recurso compartido. Verificar si cada cuenca crítica conserva una observación independiente. |
| 2 · Alta | Equidad territorial. Un promedio de red favorable puede ocultar barrios vulnerables sin tiempo suficiente para actuar. | Gestión del riesgo cruza zonas expuestas y tiempos de viaje de crecientes con cobertura efectiva. Priorizar el primer piloto en la zona con menor margen y medirlo de nuevo. |
| 3 · Alta | Sesgo de supervivencia. Excluir estaciones retiradas puede borrar del análisis los emplazamientos más expuestos a daños. | Climatología reconstruye el inventario histórico con motivos de retiro y compara extremos para la red activa y la red histórica por periodo comparable. |
| 4 · Media | Pérdida de conocimiento local. Reportes comunitarios de desbordamiento sin correspondencia instrumental pueden quedar fuera de la revisión. | Enlace comunitario registra reportes con consentimiento y ubicación aproximada, contrasta evidencia y devuelve el resultado. Revisar casos sin cierre y evitar que un reporte aislado reemplace la medición. |
