# Uso de IA y alcance de la verificación

Se utilizó ChatGPT con Codex para interpretar la rúbrica, explorar los cuatro archivos, preparar el repositorio, redactar el marco conceptual y proponer indicadores, código y pruebas. El objetivo fue contrastar las respuestas con evidencia reproducible y detectar omisiones. Al revisar el conteo de filas se distinguieron los registros fuera del minuto exacto de los minutos realmente cubiertos. Se evitó atribuir automáticamente una causa a las coincidencias entre estaciones.

El candidato definió el trabajo por literal y pidió contrastar el efecto de la ubicación de acceso, resolver el desfase horario con evidencia y exigir búsqueda de hiperparámetros y validación cruzada temporal. Esas decisiones ampliaron el alcance inicial. El asistente hizo las ejecuciones, la redacción, la edición del repositorio y las comprobaciones automatizadas para facilitar la repetición de los cálculos. No se atribuye al candidato una reproducción manual independiente. La interpretación que defienda en entrevista y la decisión de entrega son responsabilidad del candidato.

## Iteraciones y correcciones

En la segunda revisión se utilizó Codex para probar fechas y ventanas pequeñas, comparar tres percentiles de humedad y actualizar las fichas con evidencia. Se corrigió la clasificación de un único incumplimiento en una hora y el tratamiento de empates en diferencias decimales.

Para 1.5 y 1.6 se utilizó Codex en la redacción y en la implementación de controles y pruebas. El contraste con la humedad al 100 % motivó distinguir persistencia de falla confirmada.

En 1.7 y 1.8 se utilizó Codex para comparar dependencias de la operación local y la nube, generar el diagrama y redactar el flujo Git. Se añadió una prueba de regresión para la interrupción de rachas. Las metas de recuperación son supuestos de diseño.

Para 1.9 Codex contrastó el HTML del geoportal y del tutorial, preparó la matriz y verificó la paginación. El error de conexión al repositorio se registró como límite de la revisión y se excluyó de la priorización.

En la revisión de 1.9 se documentó la ubicación de salida de la conexión como posible factor sin atribuirle causalidad. En 1.10–1.12 Codex consultó las fuentes de OMM, IDEAM y NOAA, estructuró la comparación y propuso indicadores y riesgos. Se distinguieron indicadores que exigen bitácoras externas de resultados calculables con los CSV.

Para A1–A6 se utilizó Codex para programar y ejecutar el análisis, preparar tablas y figuras, revisar conteos y redactar interpretaciones. Se corrigió la identificación de las horas con más ausencias al contrastar el texto con la tabla. Se mantuvo el horario registrado para no imponer una zona sin metadatos.

En la ampliación de A, Codex implementó el contraste de 24 desplazamientos por mes, convirtió 6004 a hora colombiana, probó límites temporales y regeneró las figuras. El contraste solar reemplaza la decisión preliminar de conservar el reloj sin ajuste para el análisis. Los archivos de entrada permanecen intactos.

En B se utilizó Codex para implementar la agregación, descomposición, evaluación secuencial y pruebas. La baja cobertura en lluvia y radiación motivó comparar calibraciones por grupos. Se conservaron resultados desfavorables y referencias ingenuas para explicitar límites operativos.

En la segunda versión de B, Codex implementó la búsqueda por pliegues temporales, el remuestreo por bloques y las pruebas de selección. Se mantuvo la versión anterior como control y se documentaron también los casos en que el ajuste degradó el desempeño.

En C se utilizó Codex para implementar reglas, ajustar Isolation Forest, contrastar códigos y generar el catálogo derivado. Se evitó asignar una causa física a las rarezas estadísticas sin evidencia adicional y se comprobó que cambiar las etiquetas de abril no alterara las detecciones de ese mes.

En D se utilizó Codex para calcular correlaciones, generar las curvas de desfase y contrastar la hipótesis térmica mediante remuestreo por días. Se verificaron las pruebas y la reproducibilidad de las tablas y la figura.

En E, Codex preparó la propuesta de producción, el control de integridad y el resumen para coordinación. Se priorizó la pérdida de cobertura del nivel en horas altas porque el promedio general podía inducir a una decisión insegura. Para obtener las capturas se adelantaron el boceto y las vistas de episodios y relaciones de F. Se comprobaron filtros, paginación y cambio de medida en Chromium, y se inspeccionaron ambas páginas del PDF.

En F, Codex integró los indicadores, series, pronósticos y ayuda. La comparación visual detectó que el resumen contaba como críticas todas las etiquetas por una coincidencia parcial de texto. Se corrigió el conteo y se incorporó una prueba de regresión. El aumento de altura de las capturas exigió reajustar el PDF y comprobar automáticamente su extensión. La simulación de zona Asia/Tokyo verificó que el hueco de marzo se presentara en hora colombiana.

En la revisión final, Codex volvió a consultar las páginas públicas de SIATA y contrastó las tablas del informe con los archivos horarios del tablero. Se distinguieron las lecturas que superaron el límite superior de aquellas que quedaron por debajo del inferior. También se precisó la definición de episodio relevante y se añadieron controles de regresión. Las verificaciones automatizadas se ejecutaron en el entorno de trabajo del asistente.
