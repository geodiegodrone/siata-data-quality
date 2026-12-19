# Auditoría de cobertura · versión 1.1 del enunciado

El corte oficial es 80/100 por parte. Los pesos 40 % y 60 % no compensan una parte insuficiente. Objetivo interno por bloque ≥90 %. Para revisar cada literal se exige respuesta directa, evidencia o fundamento, aplicación operativa y límites explícitos. Un faltante abre una corrección. La revisión interna documenta cobertura y riesgos, sin atribuir calificaciones al evaluador.

| Literal | Evidencia revisada | Resultado y riesgo residual |
|---|---|---|
| 1.1 a | [Marco](parte1/01_marco.md), cuatro dimensiones ISO con decisión y verificación | 🟢 Cumple. La actualidad histórica exige tiempos de recepción. |
| 1.1 b | Marco, tres niveles de responsabilidad | 🟢 Cumple. Distingue exactitud, calibración y trazabilidad. |
| 1.1 c | Marco, colector obstruido | 🟢 Cumple. Considera falla común y variabilidad espacial. |
| 1.2 | Marco, siete filas por tres niveles y dos transiciones | 🟢 Cumple. Las unidades de lluvia siguen condicionadas al catálogo. |
| 1.3 I | [Fichas](parte1/02_indicadores.md), disponibilidad | 🟢 Cumple. Se contrastó conteo por filas con minutos disponibles. |
| 1.3 II | Fichas, dominio | 🟢 Cumple. Umbrales de la prueba, sin certificación operativa. |
| 1.3 III | Fichas, cambios temporales | 🟢 Cumple. Exige histórico de referencia y control de intermitencia. |
| 1.4 | [Código](src/perfil.py) y [pruebas](tests/test_perfil.py) | 🟢 Cumple. Once pruebas aprobadas y cuatro prefijos SHA-256 coincidentes. |

En 1.3 se revisaron para cada ficha dimensión, objetivo, fórmula, unidad, periodicidad, fuente, agregación, semáforo justificado, responsable, acción y sesgo. Se corrigió el riesgo de sobreestimar cobertura al contar registros repetidos dentro del minuto. El [manifiesto](MANIFIESTO_IA.md) identifica el alcance de la revisión asistida.

## Verificación complementaria de los bloques 2.1 y 2.2

| Control | Resultado | Evidencia |
|---|---|---|
| Ejemplo cuantitativo de aptitud para el uso | 🟢 Cumple | 367, validez completa y 43 minutos ausentes |
| Fichas independientes con los ocho campos | 🟢 Cumple | [Tablas I, II y III](parte1/02_indicadores.md) |
| Semáforos alcanzables y justificados | 🟢 Cumple | Pruebas de 60 y 1.440 observaciones y casos sin base |
| Comparación de umbrales | 🟢 Cumple | Tres percentiles con separación temporal y conteo de horas críticas |
| Fechas inválidas y zonas horarias | 🟢 Cumple | [Pruebas de rechazo y equivalencia UTC](tests/test_perfil.py) |
| Dominio, discontinuidad y viento circular | 🟢 Cumple | [Pruebas de indicadores](tests/test_indicadores.py) |

El verde acredita el requisito evaluado. La calibración en producción y la evaluación externa quedan fuera del alcance de esta revisión. Los resultados se reproducen con los comandos del README.

## Bloque 2.3 · Normas y estándares

| Control | Resultado | Evidencia |
|---|---|---|
| 1.5 DAMA-DMBOK 2 | 🟢 Cumple | Responsable y cierre de incidencias |
| 1.5 ISO 8000, 25012 y 25024 | 🟢 Cumple | Ficha reproducible por variable |
| 1.5 ISO 19115 y 19157 | 🟢 Cumple | Referencia espacial y contraste posicional |
| 1.5 OMM 8 y 100 | 🟢 Cumple | Calibración y continuidad |
| 1.5 OMM 1131 y WIGOS | 🟢 Cumple | Acción correctiva e historial de emplazamiento |
| 1.5 FAIR | 🟢 Cumple | Identificador, acceso, esquema y licencia |
| 1.6 Prueba, umbral y bandera por etapa | 🟢 Cumple | [Seis etapas](parte1/03_estandares.md) y [cinco pruebas nuevas](tests/test_control.py) |
| 1.6 Contraste empírico | 🟢 Cumple | [Estación 367](src/control.py), separación de calibración y evaluación |

## Bloque 2.4 · Arquitectura y repositorios

[Diseño y flujo Git](parte1/04_arquitectura.md) · [Diagrama](parte1/arquitectura.png)

| Literal | Revisión | Evidencia |
|---|---|---|
| 1.7 a | 🟢 Cumple | Tres modelos de servicio y tres de despliegue, elección razonada |
| b | 🟢 Cumple | Tres capas, formatos, particiones y contrato |
| c | 🟢 Cumple | Orquestación, claves, conflicto y reproceso por ventana |
| d | 🟢 Cumple | Seis componentes, sincronización y cortes de enlace o proveedor |
| e | 🟢 Cumple | Catálogo, reglas, linaje, API, roles, retención y tres pares RPO/RTO |
| f | 🟢 Cumple | Identidades, cifrado y marco colombiano |
| g | 🟢 Cumple | Escalamiento por cadencia y diagnóstico de enlace |
| h | 🟢 Cumple | Costos cualitativos, salida de datos y tres controles |
| i | 🟢 Cumple | Terraform, promoción, piloto y reversión |
| 1.8 | 🟢 Cumple | Cinco roles, siete prácticas y [caso de regresión](tests/test_control.py) |

La revisión acredita la cobertura del diseño. La infraestructura, las políticas de GitHub y las metas de recuperación son propuestas. El caso de regresión se ejecutó localmente.

## Bloque 2.5 · Acceso público

[Informe en Markdown](parte1/05_auditoria.md) · [PDF de dos páginas](parte1/05_auditoria.pdf)

| Literal | Revisión | Evidencia |
|---|---|---|
| 1.9 a | 🟢 Cumple | H1 y H2, aviso de descarga y semántica temporal |
| 1.9 b | 🟢 Cumple | H3, documentación de acceso para desarrolladores |
| 1.9 c | 🟢 Cumple | H4, instrucciones duplicadas y contacto |
| 1.9 d | 🟢 Cumple | Matriz de impacto y esfuerzo a 30, 90 y 180 días, responsables y pruebas de aceptación |
| Forma | 🟢 Cumple | Dos páginas, tres perfiles, rutas reproducibles y principio por hallazgo |

Alcance de la verificación documental limitado a las páginas públicas consultadas. La descarga efectiva desde datos.siata.gov.co queda sin verificar por HTTP 503 desde el entorno de revisión.

La salida de red se identificó en Japón. Sin una comparación simultánea desde Colombia, la causa geográfica permanece sin confirmar.

## Bloque 2.6 · [Alertas, referentes y vacíos](parte1/06_alertas.md)

| Literal | Revisión | Evidencia |
|---|---|---|
| 1.10 a–b | 🟢 Cumple | Objetivo 2027, cuatro pilares de la OMM y efecto directo o indirecto |
| 1.10 c | 🟢 Cumple | Nivel 803, error, ausencia, demora y pérdida de confianza |
| 1.10 d | 🟢 Cumple | Dos indicadores con fuentes y limitaciones y ejemplo de comunicación |
| 1.11 | 🟢 Cumple | IDEAM y NOAA, seis dimensiones, cuatro fuentes y tres prácticas con beneficio, esfuerzo y riesgo |
| 1.12 | 🟢 Cumple | Cuatro riesgos ordenados con acciones, responsables y verificación |

## Parte 2 · [Tarea A](parte2/eda/README.md)

| Literal | Revisión | Evidencia |
|---|---|---|
| A1 | 🟢 Cumple | [Tipos, rangos, ausencias, centinelas y regularidad](parte2/eda/perfil.md) |
| A2 | 🟢 Cumple | [Rachas, duración y minutos afectados por hora y mes](parte2/eda/huecos.md) |
| A3 | 🟢 Cumple | [Doce variables y distribución condicionada por calidad](parte2/eda/distribuciones.md) |
| A4 | 🟢 Cumple | [Perfiles horarios, semanales, mensuales y pendientes](parte2/eda/ciclos.md), límites de inferencia estacional |
| A5 | 🟢 Cumple | [Reglas físicas, relaciones internas y sensibilidad al reloj](parte2/eda/contrastes.md) |
| A6 | 🟢 Cumple | Cinco hallazgos con evidencia, impacto y acción en el informe |

🟢 Ajuste aplicado a 6004. [Prueba solar mensual](parte2/eda/reloj.md) y [pruebas de zona, límites e integración](tests/test_reloj.py). Se conservan originales y se limita la comparación al soporte común. Las unidades sin ficha se identifican como inferidas.

## Parte 2 · [Tarea B](parte2/modelos/README.md)

| Literal | Revisión | Evidencia |
|---|---|---|
| B1 | 🟢 Cumple | Cuatro elecciones justificadas, agregación y faltantes por variable |
| B2 | 🟢 Cumple | [Descomposición](parte2/modelos/componentes.png), momentos mensuales y autocorrelación |
| B3 | 🟢 Cumple | [Dos familias y modelo de lluvia en dos etapas](src/modelos.py) |
| B4 | 🟢 Cumple | [Métricas mensuales y conjuntas](parte2/modelos/resultados.md) y [prueba temporal](tests/test_modelos.py) |
| B5 | 🟢 Cumple | [Intervalos](parte2/modelos/pronosticos.png), ancho y cobertura global y condicionada |
| B6 | 🟢 Cumple | Decisión y límites por uso para cuatro variables |
| B · Selección temporal | 🟢 Cumple | [Cuadrículas y tres pliegues por corte](parte2/modelos/busqueda.md), incluyendo ambas etapas de lluvia |
| B · Comparación externa | 🟢 Cumple | [Control fijo y remuestreo por semana](parte2/modelos/comparacion.md), [pruebas de separación temporal](tests/test_seleccion.py) |

La evaluación documenta subcobertura en situaciones críticas. Cumplir el análisis no acredita seguridad operativa.

## Parte 2 · [Tarea C](parte2/anomalias/README.md)

| Literal | Resultado | Evidencia |
|---|---|---|
| C1 | 🟢 Cumple | [Reglas](src/anomalias.py) de rango, salto, persistencia y coherencia |
| C2 | 🟢 Cumple | [Búsqueda temporal](parte2/anomalias/busqueda.md) por estación para Isolation Forest |
| C3 | 🟢 Cumple | [Matrices](parte2/anomalias/resultados.md), precisión, exhaustividad, F1, intersección, unión y sensibilidad al código 2 |
| C4 | 🟢 Cumple | [Episodios](parte2/anomalias/eventos.json), cuatro hipótesis de triaje y preservación de extremos |
| C5 | 🟢 Cumple | Diccionario por red, estados, motivos y prioridad diferenciados |

[Pruebas](tests/test_anomalias.py) de reglas, métricas, episodios y separación temporal. La clasificación es inferencial. Los indicadores miden acuerdo con la fuente, sin acreditar causalidad física ni aptitud para alertamiento autónomo.

## Parte 2 · [Tarea D](parte2/relaciones/README.md)

| Literal | Estado | Evidencia |
|---|---|---|
| D1 | 🟢 Cumple | [Pares internos, ángulos y grupos de calidad](parte2/relaciones/resultados.md) en cuatro archivos |
| D2 | 🟢 Cumple | [Seis curvas](parte2/relaciones/rezagos.png), cobertura horaria, desfases y limitaciones espaciales |
| D3 | 🟢 Cumple | Comparación original, ajuste por mes y hora y primeras diferencias |
| D4 | 🟢 Cumple | Pearson y Spearman con análisis de empates y extremos |
| D5 | 🟢 Cumple | Contraste diurno por periodos e intervalos por bloques diarios |

[Pruebas](tests/test_relaciones.py) de cobertura, dirección circular, desfases con ausencias, ciclo y remuestreo. Dos ejecuciones produjeron tablas y figura idénticas por SHA-256.

## Parte 2 · [Tarea E](parte2/ingenieria/README.md)

| Literal | Estado | Evidencia |
|---|---|---|
| E1 | 🟢 Cumple | [Instrucciones](README.md), historial Git y versiones fijadas en [requirements.txt](requirements.txt) |
| E2 | 🟢 Cumple | [Módulos](src) y [58 pruebas](tests), incluidas reglas de calidad y casos límite |
| E3 | 🟢 Cumple | [Verificación del ZIP](src/reproducir.py), originales excluidos de Git y salidas derivadas versionadas |
| E4 | 🟢 Cumple | [Propuesta breve en AWS](parte2/ingenieria/README.md#e4--producción-en-aws) con operación local, recuperación y promoción controlada |
| E5 | 🟢 Cumple | [Resumen de dos páginas](parte2/ingenieria/resumen.pdf) con dos capturas funcionales, hallazgos y responsables |
| E6 | 🟢 Cumple | [Declaración de uso](MANIFIESTO_IA.md), decisiones, correcciones y alcance de las verificaciones |

El análisis de A–D se ejecutó desde un clon limpio con Python 3.12.14. El control anterior y posterior del ZIP coincidió. Las pruebas de las vistas incluidas en el PDF se ejecutan por separado con [Playwright](src/informe.py).

## Parte 2 · [Tarea F](parte2/panel/README.md)

| Literal | Estado | Evidencia |
|---|---|---|
| F1 | 🟢 Cumple | [Boceto](parte2/panel/boceto.md) previo a la implementación, audiencia y jerarquía |
| F2 | 🟢 Cumple | [Salud](parte2/panel/salud.png), 12 variables, tres indicadores, umbrales, denominadores y estados |
| F3 | 🟢 Cumple | [Series](parte2/panel/serie.png), filtros, marcas separadas e intervalos para las cuatro variables de B |
| F4 | 🟢 Cumple | [Episodios](parte2/ingenieria/turno.png) paginados con filtros por estación, tipo, detección y severidad |
| F5 | 🟢 Cumple | [Seis parejas](parte2/ingenieria/ciclo.png) con dos medidas, 13 desfases y ajuste del ciclo |
| F6 | 🟢 Cumple | [Ayuda](parte2/panel/panel.js) con unidades, banderas, fuente, corte y limitaciones |
| F7 | 🟢 Cumple | [Inicio local](parte2/panel/README.md) con un comando sin datos crudos |

[Pruebas de agregación](tests/test_panel.py) y [navegación en Chromium](src/informe.py). La auditoría evalúa el funcionamiento del semáforo, por lo que una alerta real del sensor se conserva en pantalla.

## Ponderación y cobertura

| Parte | Puntos posibles | Alcance | Estado |
|---|---:|---|---|
| 1 | 15 | 1.1 a–c y 1.2 | 🟢 Revisado |
| 1 | 20 | 1.3 y 1.4 | 🟢 Revisado |
| 1 | 10 | 1.5 y 1.6 | 🟢 Revisado |
| 1 | 15 | 1.7 a–i, tabla y 1.8 | 🟢 Revisado |
| 1 | 15 | 1.9 a–d con evidencias, máximo dos páginas | 🟢 Revisado en geoportal y tutorial |
| 1 | 25 | 1.10 a–d, 1.11 y 1.12 | 🟢 Revisado |
| 2 | 15 | A1–A6 | 🟢 Revisado |
| 2 | 20 | B1–B6 por archivo | 🟢 Revisado |
| 2 | 15 | C1–C5 | 🟢 Revisado |
| 2 | 10 | D1–D5 | 🟢 Revisado |
| 2 | 20 | E1–E6 | 🟢 Revisado |
| 2 | 20 | F1–F7 y diseño | 🟢 Revisado |

## Cierre por criterio de la sección 4.2

| Criterio | Evidencia de aceptación interna | Alcance |
|---|---|---|
| 🟢 Rigor técnico | [Contraste de horas extremas](parte2/ingenieria/contraste.md) y [criterio de relevancia de C4](parte2/anomalias/README.md) | Los subconjuntos definidos con observaciones posteriores sirven para diagnóstico. Una hipótesis de causa requiere validación de campo. |
| 🟢 Sustento y reproducibilidad | [Pruebas](tests) y [reconstrucción de métricas](src/contraste.py) desde las salidas del tablero | Reproducción completa con el ZIP original. La verificación de productos públicos funciona sin él. |
| 🟢 Comunicación | [Decisiones de turno](README.md), [resumen ejecutivo](parte2/ingenieria/resumen.pdf) y [panel](parte2/panel/README.md) | Se comprobó la navegación de las cinco vistas, la hora colombiana desde Asia/Tokyo y las dos páginas de cada informe. |

La revisión acredita cobertura y consistencia de la entrega. La nota depende del equipo evaluador. El corte de 80 puntos se aplica a cada parte por separado.

### Comprobación pública de 1.9 · 19 de diciembre de 2026

Se repitieron las solicitudes GET sin autenticación siguiendo redirecciones. Las líneas identifican las respuestas HTML de esta consulta y pueden variar en otras versiones. Para reproducir la búsqueda se puede usar el texto indicado sobre el código fuente.

| Recurso | Respuesta y evidencia |
|---|---|
| [Geoportal](https://siata.gov.co/siata_nuevo/) | HTTP 200. Líneas 171–172 del enlace «Descargar información» con destino `#PaginaDeshabilitadaModal` y 2740 con el aviso de deshabilitación temporal. Líneas 595 y 611 con «Acumulado Último Día» y «Acumulado Últimas 72 Horas». |
| [Tutorial](https://siata.gov.co/sitio_web/index.php/tutoriales) | HTTP 200. Líneas 554–555 de «2 Usuarios» sobre acceso a históricos y 616–617 de «Descargar información» con el canal de contacto. |
| [Datos](https://datos.siata.gov.co/) | HTTP 503. El intermediario informó `connection timeout`. La prueba documenta el acceso desde este entorno, sin demostrar una caída general, un bloqueo geográfico ni una descarga satisfactoria. |
