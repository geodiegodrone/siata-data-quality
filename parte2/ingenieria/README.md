# E · Reproducibilidad, ingeniería y comunicación

[Resumen ejecutivo de dos páginas](resumen.pdf) · [Instrucciones](../../README.md) · [Manifiesto](../../MANIFIESTO_IA.md)

## E1–E3 · Cadena de custodia y reproducción

Desde la raíz, el [ejecutor](../../src/reproducir.py) compara el SHA-256 completo del ZIP con la referencia registrada, ejecuta las pruebas y los módulos en procesos separados y repite el control incluso ante una excepción. Un ZIP reempaquetado tendrá otra huella. Los originales se leen sin extraerlos ni escribir sobre ellos. El análisis comprueba además la identidad de cada estación y los prefijos SHA-256 de los cuatro CSV. El control detecta cambios respecto al ejemplar recibido, sin certificar al emisor.

| Etapa | Entrada y transformación | Evidencia |
|---|---|---|
| Perfil y reglas | Calendario, centinelas, dominio, saltos y rachas | Salida de consola y [pruebas](../../tests) |
| A | Minutos locales, cobertura y contraste solar | [Huecos](../eda/huecos.md) y [reloj](../eda/reloj.md) |
| B | Agregación horaria, selección temporal y evaluación posterior | [Cobertura general y condiciones de interés](../modelos/resultados.md) |
| C | Reglas y modelo sobre historia anterior al tramo evaluado | [Coincidencias en 803](../anomalias/resultados.md) y catálogo de episodios |
| D | Pares horarios y ajuste del ciclo | [Curvas e intervalos](../relaciones/resultados.md) |

Las tablas y figuras de A–D se regeneran en sus carpetas. En un clon limpio, ejecutar el análisis y comprobar con `git diff --exit-code -- parte2` y `git status --short`. La comparación binaria de imágenes requiere las mismas fuentes y bibliotecas. El PDF editorial se genera aparte, incorpora dos capturas automáticas y puede variar en metadatos. Si se cambia la muestra hay que adaptar la referencia, los periodos y el texto interpretativo.

## E4 · Producción en AWS

Mantendría la alerta por minuto y la cola de respaldo en el centro local, según la [arquitectura híbrida](../../parte1/04_arquitectura.md). Replicaría lotes cerrados en S3 privado con cifrado, versionado y retención protegida. Cada manifiesto incluiría estación, periodo UTC, reloj original, huella y versión de esquema. Una notificación a SQS iniciaría Step Functions. Una escritura condicional en DynamoDB reservaría cada combinación de huella y versión del proceso para evitar publicar dos veces el mismo lote.

Empaquetaría los módulos en una imagen de ECR probada en integración continua. AWS Batch ejecutaría validación, agregación y cálculo de indicadores por estación. Los lotes inválidos irían a cuarentena con motivo y trazabilidad. Los datos tardíos recalcularían las ventanas afectadas. Publicaría Parquet por estación y fecha en S3, con catálogo Glue, consultas Athena y permisos por rol. El tablero leería solo resultados aprobados.

CloudWatch avisaría al turno por retrasos, pérdida de cobertura o mensajes agotados tras los reintentos. Ciencia de datos evaluaría mensualmente los candidatos con pliegues temporales y revisaría por separado las horas extremas. El responsable de operación aprobaría cada promoción en paralelo y podría restaurar el manifiesto anterior. Probaría desconexión y recuperación antes de habilitar el servicio. Esta arquitectura es una propuesta de despliegue.
