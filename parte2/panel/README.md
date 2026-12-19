# F · Panel de calidad de la red

**[Abrir el dashboard interactivo](https://rawcdn.githack.com/geodiegodrone/siata-data-quality/4d7586a1439cedd4f976c309ff629f7d61d4d507/panel/index.html)**

Si aparece el aviso de contenido externo de raw.githack.com, seleccione **Open the page**. El tablero funciona sin registro ni instalación. La versión publicada corresponde a la [rama pública de distribución](https://github.com/geodiegodrone/siata-data-quality/tree/gh-pages) y usa únicamente resultados derivados.

[Boceto previo](boceto.md) · [Salud](salud.png) · [Series](serie.png) · [Episodios](../ingenieria/turno.png) · [Relaciones](../ingenieria/ciclo.png)

Desde la raíz del repositorio, con Python 3 y sin el ZIP privado, ejecutar un solo comando.

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory parte2
```

Abrir [el panel local](http://127.0.0.1:8000/panel/). Detener con Ctrl+C. El servidor expone solo la carpeta de resultados en la máquina local. No requiere cuentas, recursos externos ni entrenamiento durante la consulta.

## Recorrido de turno

1. **Salud.** El periodo inicial de enero a abril separa la calibración de diciembre. De las 12 variables, radiación presenta alerta de completitud. Los tres indicadores aplican [las fichas de 1.3](../../parte1/02_indicadores.md) a los conteos del rango, sin promediar porcentajes. Un minuto ausente en dos variables cuenta dos veces. El nivel carece de dominio confirmado. Seleccionar una variable conserva las fechas.
2. **Series.** La pestaña abre 803 del 12 al 16 de marzo. En el control horario, el 14 a las 18 h faltan 35 minutos. Observar los huecos, episodios de C y códigos de la fuente en franjas distintas. Los códigos y episodios aplican a la estación. Las flechas del teclado permiten consultar la hora exacta. Se conserva COT aun si el equipo se encuentra en Japón.
3. **Pronóstico.** Para las cuatro variables objetivo se muestra la evaluación externa a una hora de B. Temperatura usa Ridge, nivel repite la última observación y radiación y P1 usan los bosques de la evaluación ajustada. La banda se calibra con errores del mes anterior. El 90 % es un objetivo. En 803 se cubrieron 11 de 23 horas altas. Para las otras ocho series solo se muestran observaciones y marcas.
4. **Episodios.** Combinar estación, tipo, severidad y detección. La tabla conserva casos indeterminados para evitar diagnósticos forzados. El catálogo cubre marzo y abril.
5. **Relaciones.** Elegir pareja y medida. Cada punto muestra al pasar el cursor el desfase, coeficiente y número de pares. La línea continua retira el ciclo por mes y hora. La discontinua conserva la serie original.
6. **Ayuda.** Consultar diccionario, códigos inferidos, fecha de corte, unidades y restricciones de uso.

## Reproducción técnica

[El procesamiento horario](../../src/panel.py) reduce a 3.624 posiciones por serie los minutos de cada archivo. El navegador procesa agregados, el catálogo y las curvas de D. Las barras conservan los ceros de lluvia y los puntos de viento evitan unir direcciones a través del norte. El color se acompaña de texto, formas o posición.

Con el ZIP y las dependencias del [README](../../README.md), ejecutar `python -m src.reproducir` para reconstruir los insumos. Con las dependencias opcionales, `python -m src.informe` comprueba en Chromium las cinco vistas, los filtros, la hora colombiana desde Asia/Tokyo, el control de extremos y las dos páginas del PDF. Las capturas se regeneran al ejecutar esa prueba.
