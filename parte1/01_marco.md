# 1.1 Calidad de un dato hidrometeorológico

## a. Aptitud para el uso

Una medición tiene calidad suficiente cuando permite tomar la decisión prevista con un riesgo de error aceptable. Un nivel de río recibido después de la creciente todavía puede servir para reconstruir el evento. Para avisar a la población aguas abajo, su utilidad depende del tiempo que quede para actuar.

Aplico el modelo de [ISO/IEC 25012:2008](https://www.iso.org/standard/35736.html) a cuatro preguntas operativas.

| Dimensión | Verificación | Consecuencia para la decisión |
|---|---|---|
| Exactitud | Comparar el nivel con una lectura independiente de escala, al mismo instante y con el mismo cero de referencia. | Un sesgo comparable al margen hasta el umbral obliga a corroborar la alerta. |
| Completitud | Contrastar minutos con medición disponible frente al calendario de operación. | Un hueco alrededor del pico impide certificar el máximo del evento. |
| Consistencia | Contrastar velocidad media y máxima para idéntica ventana y unidad. | Una media superior al máximo exige revisar ventanas, mapeo y sensor. |
| Actualidad | Comparar la hora de observación con el instante de decisión y el horizonte útil de respuesta. | Si se agota el margen operativo, activar una fuente alterna y comunicar la antigüedad. |

Los archivos contienen la hora de observación. Medir la latencia histórica de transmisión exigiría además la hora de recepción. Un código de calidad por sí solo tampoco acredita exactitud.

## b. Dato, instrumento y proceso

- **Dato.** Se evalúa cada observación con su valor, unidad, tiempo, ubicación y bandera. Un registro con un centinela conserva evidencia de transmisión, pero carece de una lectura utilizable.
- **Instrumento.** La exactitud describe la cercanía al valor verdadero. La calibración relaciona las indicaciones con referencias y su incertidumbre. La trazabilidad metrológica del resultado requiere una cadena documentada e ininterrumpida de calibraciones, cada una con su contribución a la incertidumbre. Para nivel también verificaría el cero local tras cada intervención.
- **Proceso.** Desde el reloj del registrador hasta la API, cada paso puede introducir errores. Conservaría el original, la versión de reglas, las conversiones, los tiempos de recepción y el historial de correcciones para reconstruir el producto publicado.

Referencia metrológica complementaria: [VIM, JCGM 200, apartados 2.13, 2.39 y 2.41](https://jcgm.bipm.org/vim/en/).

## c. Plausibilidad y corrección

Un cero de lluvia es plausible en un intervalo seco y también puede aparecer si el colector está obstruido durante una tormenta. Contrastar dos canales que comparten colector podría ocultar la misma falla. Revisaría radar, pluviómetros cercanos, mantenimiento y sincronización. La lluvia localizada limita la comparación espacial. Mientras se aclara el caso conservaría el cero con bandera de sospecha y evitaría usarlo como evidencia concluyente de tiempo seco.

# 1.2 Del registro al producto

| Aspecto | Crudo | Validado con metadatos | Para consumo del usuario |
|---|---|---|---|
| Definición | Mensaje o extracción original inmutable | Observación interpretada con reglas trazables | Producto diseñado para una decisión, por ejemplo lluvia horaria |
| Unidades y resolución | Escala y cadencia de origen | Unidad confirmada y tiempo normalizado, conservando precisión | Acumulado en mm por hora si se confirman incrementos en mm |
| Banderas | Código original sin reinterpretar | Código original y estado por regla, variable y versión | Estado resumido y cobertura con acceso al detalle |
| Metadatos mínimos | Identificador, marca temporal, fuente y esquema recibido | Agrega zona horaria, coordenadas, instrumento, unidad, calibración y linaje o indica qué falta | Agrega ventana, método, actualización, limitaciones y versión |
| Faltantes | Preservar huecos y centinelas | Diferenciar ausencia de fila, centinela y rechazo mediante motivos | Mostrar cobertura y suprimir el total si la ventana está incompleta bajo la política conservadora |
| Usuario típico | Operación de telemetría | Analista de calidad | Responsable de alertas o ciudadanía |
| Riesgo de mal uso | Sumar un centinela | Interpretar sospecha como error confirmado | Confundir una suma parcial con el total de lluvia |

**De crudo a validado.** Se añade interpretación sin sobrescribir la evidencia. En la estación 35 hay siete minutos con −999 en ambos canales aun cuando llegan todas las filas. El patrón y el dominio físico justifican tratarlo provisionalmente como centinela. Se conserva la marca temporal y se registra el motivo de ausencia en cada canal.

**De validado a producto.** Cambian el soporte temporal y el mensaje para el usuario. Si los valores son incrementos, se suma un canal validado por ventana, evitando contar dos veces la lluvia de canales redundantes. En una hora con datos faltantes se puede publicar la suma observada como parcial junto con la cobertura. Para alertamiento se mantiene visible la evidencia de lluvia intensa aunque falten minutos.

Evidencia reproducible en [el perfil de estaciones](../src/perfil.py). Las unidades y el significado de las banderas requieren confirmación del operador.

**Contraste cuantitativo para 1.1.** En la estación 367 las 217.397 lecturas de humedad caen en el rango convencional de 0 a 100 %. Aun así, faltan 43 de los 217.440 minutos previstos. La validez de dominio alcanza el 100 % y la completitud el 99,9802 %. Ninguna cifra permite descartar un sesgo de calibración. Para investigarlo compararía el sensor con una referencia trazable bajo condiciones equivalentes. Véanse los [cálculos y supuestos](02_indicadores.md).
