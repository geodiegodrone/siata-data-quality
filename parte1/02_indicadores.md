# 1.3 Tres indicadores para decidir dónde intervenir

Las tres fichas usan registros de estación, catálogo de variables y calendario de operación. Se calculan por estación y variable cada hora cerrada y se recalculan diariamente. Para una red se suman numeradores y denominadores por variable y se informa también la peor estación para evitar que la frecuencia de muestreo oculte fallas locales. Si el denominador es cero se muestra «sin evaluación» y su causa. Los umbrales son propuestas iniciales para el tablero, sujetas a validación con operación y eventos históricos. No disparan por sí solos una alerta pública.

## I. Completitud temporal de la medición

**Pregunta.** ¿Qué fracción del periodo tiene alguna lectura disponible? C = 100 × D/E (%). E cuenta intervalos programados y D aquellos con al menos un número finito distinto de los centinelas del sensor. Una bandera de sospecha se conserva para el análisis de validez. El calendario debe incluir interrupciones imprevistas en el denominador.

**Semáforo y acción.** Aceptable ≥99 %, alerta desde 95 % hasta menos de 99 %, crítico por debajo de 95 %. A un minuto, en una hora se exige cobertura completa para verde y se toleran hasta tres ausencias en amarillo. Telemetría revisa reloj y cola de mensajes en amarillo. En crítico activa respaldo y recupera el búfer local. El porcentaje oculta huecos consecutivos, por lo que se acompaña con la mayor interrupción y se escala de inmediato si compromete el tiempo de reacción.

## II. Validez de dominio

**Pregunta.** ¿Cuántas lecturas disponibles cumplen el dominio documentado? V = 100 × R/N (%). N cuenta lecturas disponibles con unidad y regla confirmadas, una por intervalo tras resolver duplicados. R cuenta las que pasan el rango del catálogo. Por ejemplo, para humedad relativa convencional publicada en porcentaje se revisa [0,100]. Se reportan aparte los intervalos sin regla o con conflictos.

**Semáforo y acción.** Aceptable 100 %, alerta desde 99 % hasta menos de 100 %, crítico por debajo de 99 %. Un límite duro describe el contrato de publicación, por lo que incluso un incumplimiento amerita revisión. Más de una lectura por cada cien sugiere revisar sistemáticamente la conversión. Calidad de datos aísla lecturas y verifica unidades en amarillo. En crítico instrumentación contrasta con patrón y revisa configuración. Una unidad mal inferida introduce falsos positivos. El nivel negativo requiere conocer el cero local.

## III. Consistencia temporal

**Pregunta.** ¿La evolución entre instantes consecutivos es compatible con la dinámica de la variable? T = 100 × (P − S)/P (%). P cuenta pares disponibles, válidos y consecutivos a la cadencia prevista. S cuenta cambios absolutos superiores al límite de la variable y cadencia. Para ángulos se usa la menor distancia circular. Como límite provisional usaría el percentil 99,5 de cambios en un histórico previo revisado, estratificado por régimen y congelado antes de evaluar. Si el límite resulta cero por intermitencia, se requiere un límite instrumental documentado o se marca sin evaluación.

**Semáforo y acción.** Aceptable ≥99 %, alerta desde 97 % hasta menos de 99 %, crítico por debajo de 97 %. Se admite el doble de la tasa nominal de excedencias antes de alertar y seis veces antes del nivel crítico. Mostrar siempre P por la inestabilidad de ventanas pequeñas. El hidrólogo contrasta saltos con estaciones cercanas en amarillo y activa verificación operacional inmediata en crítico. Una creciente genuina puede exceder el histórico. Se conserva y marca el evento mientras se contrasta con evidencia independiente.

# 1.4 Implementación de completitud

[Función cobertura](../src/perfil.py) recibe una tabla iterable de codigo, fecha_hora, valor y calidad por variable. La calidad original se conserva sin suponer que el código 1 equivale a medición correcta. Se usa el intervalo [inicio, fin) y se cuenta una vez cada bloque con valor disponible. El primer instante debe coincidir con el origen del calendario. Para cambios de frecuencia se divide el periodo en tramos y se suman D y E antes de calcular el porcentaje. Un desplazamiento de reloj puede mover una lectura al bloque equivocado y requiere una revisión separada.

Para diciembre de 2025 a abril de 2026 se asume operación continua al minuto en la hora del archivo. El piranómetro cubre 214.823 de 217.440 intervalos (98,7964 %). Cada canal de lluvia cubre 217.433 (99,9968 %) al excluir −999. Son cifras del periodo y no sustituyen el semáforo horario. Reproducción y pruebas en el [README](../README.md).
