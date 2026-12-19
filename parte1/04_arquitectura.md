# 1.7 Arquitectura híbrida para SIATA

**Decisión operativa.** Si el enlace a AWS falla durante una creciente, el equipo de turno debe seguir recibiendo niveles y emitiendo avisos. El centro local procesa cada minuto y publica por canales independientes. AWS conserva la historia, repite las validaciones y sirve consultas que pueden tolerar retrasos. Es una propuesta de diseño para la prueba.

![La cola local alimenta en paralelo la alerta y la copia histórica en AWS](arquitectura.png)

[Fuente del diagrama](arquitectura.dot) · Regenerar desde la raíz con `dot -Gdpi=125 -Tpng parte1/arquitectura.dot -o parte1/arquitectura.png`.

## a. Servicios y despliegue

Con **IaaS** se arriendan máquinas y redes y el equipo mantiene el sistema operativo, como en EC2. Con **PaaS** el proveedor gestiona el entorno de ejecución y SIATA mantiene el código, por ejemplo los trabajos de Glue. Con **SaaS** se consume una aplicación gestionada como GitHub para revisar reglas. Priorizaría servicios administrados en el histórico para reducir mantenimiento y conservaría el control del entorno crítico local.

La nube pública ofrece capacidad compartida bajo aislamiento lógico. La privada dedica recursos a una organización y exige operarlos o contratarlos. El despliegue híbrido integra la plataforma privada local con AWS pública. Su costo adicional es mantener dos entornos sincronizados. Lo justifican la independencia del enlace para alertar y la demanda variable de consultas históricas.

## b. Almacenamiento

| Capa | Organización y contrato |
|---|---|
| Crudo | S3 privado con versionado y retención protegida. Preservar bytes originales por red y fecha UTC de recepción. El manifiesto guarda huella, origen, secuencia, hora observada y hora recibida. |
| Validado | Tablas Iceberg con archivos Parquet comprimidos por red y día UTC de observación, ordenados por estación y tiempo. Guardar valor original y normalizado, unidad, código de origen, motivos por regla y revisión. Compactar archivos pequeños. |
| Producto | Agregados horarios y diarios en Parquet por variable y mes, con cobertura, fecha de corte y versión. Ofrecer JSON paginado y descargas CSV autorizadas con diccionario. Mostrar hora de Colombia al usuario. |

La partición por día facilita reconstruir un episodio. Evitar una partición por estación y minuto reduce la proliferación de archivos. Los CSV de la evaluación permanecen fuera del repositorio público.

## c. Orquestación y reprocesamiento

1. El receptor confirma a la estación tras escritura duradera replicada. El motor local evalúa reglas y modelo a cada llegada. En paralelo, un proceso agrupa mensajes por red y sube lotes cada cinco minutos. Escribe el manifiesto al final.
2. EventBridge recibe la creación del manifiesto e inicia Step Functions. El flujo verifica huellas y esquema, separa errores y ejecuta Glue para normalizar y aplicar las [reglas](03_estandares.md). Una conciliación horaria detecta manifiestos sin procesar. Tras reintentos agotados se registra el lote en una cola de incidencias.
3. Identificar la observación por estación, sensor, variable, instante UTC y secuencia de origen. Repetir el mismo identificador y contenido conserva una sola versión lógica. Un contenido diferente para la misma clave queda en revisión hasta autorizar una corrección. Un MERGE transaccional en Iceberg incorpora la revisión y versión de reglas. Reintentar conflictos de escritura desde la última instantánea.
4. Un dato tardío obliga a reconstruir las ventanas afectadas, incluidos los pares contiguos y las rachas hasta su siguiente ruptura. Recalcular el agregado completo y actualizar el puntero de publicación tras validar conteos. El reproceso histórico no tiene permisos para disparar avisos.

**Prueba de aceptación propuesta.** Reenviar dos veces el mismo lote debe dejar idénticos conteos y productos. Restaurar un minuto previamente ausente debe cambiar la cobertura una sola vez y reconstruir la continuidad sin repetir una alerta.

## d. Distribución y continuidad

| Componente | On-premise | Nube | Justificación |
|---|---|---|---|
| Adquisición y búfer | Registro en estación y cola replicada en el centro | Recepción de lotes en S3 | Aceptar observaciones durante cortes |
| Crudos históricos | Cola pendiente y copia reciente | Archivo maestro protegido y réplica | Ampliar retención sin saturar el disco local |
| Validación y control | Pruebas por minuto | Revisión histórica y espacial | Combinar reacción inmediata y contexto |
| Repositorio de calidad | Copia local firmada del catálogo, reglas y banderas | Versiones, indicadores y linaje | Seguir operando con la última versión aprobada |
| API y datos abiertos | Consola y boletín de contingencia | API Gateway, Lambda y descargas por CloudFront | Aislar la demanda pública de la sala de operación |
| Modelos y alertas críticas | Inferencia, decisión humana y radio de respaldo | Entrenamiento y evaluación histórica | Evitar dependencia remota al emitir avisos |

**Corte de enlace o proveedor.** Dos nodos locales en dominios eléctricos distintos, con alimentación de respaldo, mantienen recepción y evaluación. La conmutación requiere un testigo local independiente y exclusión del emisor anterior para evitar dos emisores activos. Si se pierde el cuórum, el operador asume la emisión manual. La consola, autenticación de emergencia y radio funcionan sin AWS. Ante pérdida de telemetría de una estación se informa antigüedad y se contrasta con fuentes vecinas.

Dimensionar el búfer para 72 horas de tráfico pico más margen de 30 %, multiplicando bytes por segundo por la duración y por 1,3 antes de replicar. Al 80 % activar almacenamiento auxiliar y escalar al turno. Superar la capacidad total implica riesgo de pérdida. Al volver el enlace, priorizar tráfico vivo, reenviar pendientes por secuencia y liberar espacio solo tras verificar la copia remota. El portal muestra el último corte disponible cuando sigue accesible. Ante caída total del proveedor se comunica por los canales locales.

## e. Repositorio de calidad y recuperación

Glue Data Catalog registra esquemas y particiones. Un diccionario versionado relaciona cada variable con unidad, resolución, cadencia, centinelas y vigencia. Se separan banderas originales, inferidas y propias. Cada ejecución enlaza lote, versión del sensor, commit de reglas, imagen de ejecución, instantánea validada y producto. Las [fichas de calidad](02_indicadores.md) alimentan indicadores por estación y variable con numerador y denominador.

El rol de ingesta solo escribe originales. Calidad consulta originales y propone revisiones. Una identidad de despliegue publica versiones aprobadas. La API lee únicamente productos autorizados y devuelve unidad, cobertura, banderas, versión y hora de corte. El catálogo abierto incluye licencia y enlaces estables.

| Servicio y escenario | RPO, pérdida máxima objetivo | RTO, tiempo objetivo de recuperación | Mecanismo |
|---|---|---|---|
| Alerta local, pérdida de un nodo | 0 para mensajes confirmados | 2 minutos | Réplica síncrona y nodo en espera |
| Histórico, pérdida regional con enlace activo | 1 hora | 8 horas | Réplica entre regiones y reenvío local |
| Catálogo y portal, pérdida regional | 1 hora | 4 horas | Copias horarias de metadatos, productos replicados y entorno reconstruible |

Metas propuestas para acordar con operación. La réplica asíncrona puede exceder el objetivo. Vigilar el retraso y conservar lotes locales hasta confirmar réplica. El RPO local no cubre la pérdida simultánea del centro y las estaciones. Recuperar primero el último producto coherente y después el histórico completo.

Como política inicial sujeta a las tablas de retención institucionales, conservar crudos y reglas asociadas diez años, productos regenerables un año y copias diarias aisladas en otra cuenta por 90 días. Separar administración y borrado. Cada trimestre restaurar una muestra en aislamiento, verificar huellas y linaje, cronometrar recuperación y documentar desvíos.

## f. Seguridad y cumplimiento colombiano

Federar identidades con MFA, usar credenciales temporales por servicio y limitar permisos por capa y prefijo. Autenticar estaciones con certificados individuales revocables, cifrar transporte con TLS y almacenamiento con claves KMS separadas. Registrar cambios y accesos sensibles en CloudTrail, habilitando eventos de datos para los objetos críticos.

Separar mediciones ambientales de contactos, direcciones IP y bitácoras identificables. Para datos personales aplicar Ley 1581 de 2012 y Decreto 1074 de 2015, documentando finalidad, autorización cuando proceda, derechos del titular y eliminación al vencer la finalidad. Antes de replicar fuera del país revisar si existe transferencia o transmisión internacional y sus requisitos contractuales y legales. Para información pública evaluar apertura y excepciones conforme a Ley 1712 de 2014 cuando aplique. Publicar solo campos aprobados.

## g. Observabilidad

Un monitor local compara el último mensaje con la cadencia programada. Tras tres intervalos perdidos avisa a telemetría y tras cinco escala al turno por radio. Si una estación crítica está en vigilancia de creciente, activar revisión desde la primera ausencia. Distinguir caída de estación de caída de enlace contrastando recepción local y último lote remoto. Agrupar incidencias por enlace para evitar avisos duplicados.

CloudWatch registra antigüedad del último producto, cola, errores y retraso de réplica. Vigilar completitud, validez y consistencia por variable. Comparar la hora de recepción con la observación para medir latencia en producción. Esa medición exige instrumentación adicional a los CSV.

## h. Costos

La operación local tiene costo fijo alto por redundancia, energía y guardias. En AWS el archivo crece con la retención, el cómputo aumenta durante reprocesos y las descargas masivas pueden dominar el costo de salida. Incluir solicitudes, replicación entre regiones y transferencia a Internet en el presupuesto por producto.

1. Mover crudos fríos a archivo tras 90 días, conservando accesibles los datos necesarios para cumplir el RTO y presupuestando restauraciones.
2. Compactar Parquet y limitar lecturas a particiones afectadas para reducir bytes procesados y tiempo de Glue.
3. Distribuir agregados comprimidos y cacheables, paginar la API y limitar consultas abusivas. Medir por separado tráfico de origen y salida de CDN al usuario, que sigue siendo facturable.

## i. Infraestructura como código y despliegue

Terraform define redes, roles, almacenamiento, colas y alarmas con estado remoto cifrado y bloqueado por entorno. En cada solicitud de cambio, CI valida formato, plan y políticas de acceso. Tras integrar, desplegar automáticamente en pruebas con OIDC y contrastar reglas nuevas y vigentes sobre el mismo lote. Bloquear la promoción ante pérdida de registros o diferencias sin explicar.

Con aprobación operativa, distribuir un artefacto firmado a un grupo piloto local en paralelo sin emitir avisos. Comparar resultados antes de activar y ampliar. Si falla, volver a la versión previa de reglas e imagen y conservar el historial. Un centro desconectado mantiene su versión y registra su identificador en cada resultado.

# 1.8 Flujo Git para cinco personas

**Responsabilidades.** Dos personas desarrollan reglas, una especialista en hidrometeorología verifica su significado físico, otra mantiene los datos y las pruebas de regresión y la quinta coordina despliegues y recuperación. Rotar la guardia y documentar suplencias. Quien escribe el cambio queda excluido de su aprobación.

1. **Ramas.** Mantener main protegida y desplegable, sin escritura directa ni cambios forzados. Abrir una incidencia con hipótesis, sensor y aceptación. Usar ramas breves como `fix/42-salto-humedad` y eliminarlas tras integrar. Un arreglo urgente parte de la versión desplegada, pasa los mismos controles y se incorpora a main.
2. **Commits.** Seguir Conventional Commits con tipo, ámbito y propósito, por ejemplo `fix(humedad): interrumpir la racha cuando falta un minuto`. Separar cambios de reglas, pruebas y documentación cuando sean independientes.
3. **Revisión.** La solicitud de cambio enlaza incidencia, justificación física, conteos antes y después, casos de desacuerdo y plan de reversión. Para reglas críticas exigir dos aprobaciones independientes, una de dominio y otra de ingeniería, con responsables definidos en CODEOWNERS y control adicional por rol. Una nueva modificación invalida revisiones previas.
4. **CI.** GitHub Actions ejecutaría en un entorno limpio `python -m unittest discover -s tests -v`, análisis estático y detección de secretos y archivos prohibidos. En infraestructura aislada, tras revisar el código, comparar una extracción autorizada con la versión vigente. Bloquear integración ante fallos, cambios inesperados de banderas o pérdida de eventos extremos. Los trabajos de contribuciones externas no reciben secretos ni datos internos.
5. **Versiones.** Etiquetar versiones inmutables con SemVer. MAJOR cambia el significado de banderas o rompe contratos, MINOR incorpora una regla compatible y PATCH corrige una implementación manteniendo el contrato. Versionar también parámetros y vigencia. Guardar en cada ejecución etiqueta, commit, huella de configuración e identificador de entrada. Si se revierte, preservar productos previos y emitir una revisión identificable.
6. **Datos y secretos.** Almacenar grandes extracciones en S3 privado versionado. En Git conservar manifiestos autorizados con huellas y código de reproducción. Excluir originales incluso de Git LFS, salidas de notebooks y artefactos de CI. Usar Secrets Manager y roles temporales mediante OIDC. Ante exposición, revocar, rotar y auditar antes de sanear el historial.
7. **README.** Incluir objetivo y audiencia, estructura, requisitos y versiones, instalación, acceso autorizado y ruta de datos, verificación de integridad, comandos para pruebas, análisis y tablero, salidas esperadas, convenciones horarias, diccionario, limitaciones, licencia y procedimiento para contribuir y reportar incidentes.

**Ejemplo de aceptación.** Para el cambio de persistencia, insertar una ausencia entre dos tramos inferiores a 60 lecturas iguales. El resultado esperado es un hueco y ninguna marca de persistencia. La revisión debe comprobar también que una racha continua sí activa la marca al minuto 60. La comparación protege frente a una falsa alarma por unir observaciones discontinuas.

## Referencias técnicas

[AWS, recuperación ante desastres](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-workloads-on-aws.html) · [Iceberg, escrituras con Spark](https://iceberg.apache.org/docs/latest/spark-writes/) · [GitHub, ramas protegidas](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) · [SemVer](https://semver.org/lang/es/) · [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/).
