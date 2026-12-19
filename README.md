# Calidad de series hidrometeorológicas | SIATA

**[Abrir el dashboard interactivo](https://rawcdn.githack.com/geodiegodrone/siata-data-quality/4d7586a1439cedd4f976c309ff629f7d61d4d507/panel/index.html)**

Si aparece el aviso de contenido externo de raw.githack.com, seleccione **Open the page**. El tablero funciona sin registro ni instalación. La versión publicada corresponde a la [rama pública de distribución](https://github.com/geodiegodrone/siata-data-quality/tree/gh-pages) y usa únicamente resultados derivados.

¿Qué tan confiable es una medición para emitir una alerta? El análisis distingue la llegada de un registro, la disponibilidad de una medición y su aptitud para la decisión.

## Tres decisiones para el turno

| Prioridad | Evidencia | Acción |
|---|---|---|
| Vigilar el nivel de 803 | En 8 de 23 horas de nivel alto la lectura superó el límite superior del pronóstico de referencia. | Contrastar las lecturas con otra fuente y mantener la vigilancia directa. |
| Recuperar la telemetría | En 6004 faltaron 1.752 minutos seguidos pese a una cobertura global superior al 98 %. | Verificar el búfer de respaldo y alertar por duración del corte. |
| Evitar descartar lluvia en 35 | En 78 de 186 horas húmedas el acumulado P1 superó la banda del bosque. | Consultar las observaciones y contrastar los dos canales antes de comunicar tiempo seco. |

[Resumen ejecutivo de dos páginas](parte2/ingenieria/resumen.pdf) · [Contraste de pronósticos y episodios](parte2/ingenieria/contraste.md) · [Duración de los cortes](parte2/eda/huecos.md)

## Índice de la entrega

- [Marco conceptual y niveles de procesamiento](parte1/01_marco.md)
- [Indicadores de calidad](parte1/02_indicadores.md)
- [Normas y cadena de control](parte1/03_estandares.md)
- [Arquitectura híbrida y flujo Git](parte1/04_arquitectura.md)
- [Auditoría del acceso público](parte1/05_auditoria.md) · [Informe en dos páginas](parte1/05_auditoria.pdf)
- [Alerta temprana, referentes y riesgos adicionales](parte1/06_alertas.md)
- [Parte 2 · A1–A6 · Análisis exploratorio](parte2/eda/README.md)
- [Parte 2 · B1–B6 · Modelado y validación temporal](parte2/modelos/README.md)
- [Parte 2 · C1–C5 · Detección de anomalías](parte2/anomalias/README.md)
- [Parte 2 · D1–D5 · Correlaciones y relaciones](parte2/relaciones/README.md)
- [Parte 2 · E1–E6 · Ingeniería y producción](parte2/ingenieria/README.md) · [Resumen ejecutivo en PDF](parte2/ingenieria/resumen.pdf)
- [Parte 2 · F1–F7 · Panel interactivo](parte2/panel/README.md)
- [Auditoría de requisitos](AUDITORIA.md)
- [Uso de IA](MANIFIESTO_IA.md)

## Reproducción

Con Python 3.12 (probado en Linux con 3.12.14), guardar el ZIP original sin descomprimir en `data/datos_prueba_tecnica_SIATA.zip`. Ejecutar desde la raíz en un entorno virtual con el paquete de zonas horarias del sistema instalado.

```sh
python -m pip install -r requirements.txt
python -m src.reproducir
```

Para ejecutar etapas individuales en el mismo entorno se puede usar la siguiente secuencia.

```sh
python -m unittest discover -s tests -v
python -m src.perfil
python -m src.indicadores
python -m src.control
python -m src.eda
python -m src.modelos
python -m src.anomalias
python -m src.relaciones
python -m src.panel
```

Los originales son de uso exclusivo de la evaluación y se conservan fuera de Git. Para explorar las cinco vistas del tablero sin el ZIP, ejecutar desde la raíz y abrir [el panel local](http://127.0.0.1:8000/panel/).

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory parte2
```

Para verificar las cifras del tablero sin el ZIP, ejecutar `python -m src.contraste`. La comprobación utiliza únicamente la biblioteca estándar de Python y falla si detecta diferencias con los tamaños de muestra, errores absolutos medios o coberturas publicados en B, o si encuentra episodios relevantes sin hipótesis. La prueba de integración compara el resultado con la tabla versionada.

Para reconstruir el PDF con capturas, instalar las dependencias opcionales. Si Chromium ya está en el PATH, se puede omitir la instalación del navegador.

```sh
python -m pip install -r requirements-informe.txt
python -m playwright install chromium
python -m src.informe
```
