# Calidad de series hidrometeorológicas | SIATA

¿Qué tan confiable es una medición para emitir una alerta? El análisis distingue la llegada de un registro, la disponibilidad de una medición y su aptitud para la decisión.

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
- [Auditoría de requisitos](AUDITORIA.md)
- [Uso de IA](MANIFIESTO_IA.md)

## Reproducción

Con Python 3.11 o posterior, guardar el ZIP original sin descomprimir en `data/datos_prueba_tecnica_SIATA.zip`. Ejecutar desde la raíz en un entorno virtual con el paquete de zonas horarias del sistema instalado.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m src.perfil
python -m src.indicadores
python -m src.control
python -m src.eda
python -m src.modelos
python -m src.anomalias
python -m src.relaciones
```

Los originales son de uso exclusivo de la evaluación. Se conservan fuera de Git. Los resultados se presentan agregados. Trabajo en curso.
