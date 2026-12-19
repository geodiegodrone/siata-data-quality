# 1.9 Auditoría del acceso público a datos de SIATA

**19 de diciembre de 2026 · Recorrido sin autenticación.** La prioridad es que quien encuentre una estación pueda identificar el producto correcto y saber cómo obtenerlo, incluso durante una interrupción.

**Método y alcance.** Se contrastó el HTML público del [geoportal](https://siata.gov.co/siata_nuevo/) y del [tutorial oficial](https://siata.gov.co/sitio_web/index.php/tutoriales#geoportal) con el acceso al [repositorio indicado en la prueba](https://datos.siata.gov.co/). Este último devolvió HTTP 503 por tiempo de espera del intermediario desde el entorno de revisión. Cloudflare identificó la salida de la conexión en Japón (JP). La ruta internacional o una restricción geográfica podrían haber afectado el acceso. El error también es compatible con un fallo del intermediario o del servicio. Sin una comparación simultánea desde Colombia, no se puede atribuir la dificultad a Japón ni afirmar que exista un bloqueo. No se verificaron el catálogo interno, la sesión registrada ni una descarga final. Los hallazgos se limitan a los enlaces, textos y acciones declarados en las páginas accesibles.

**Descubrimiento.** El tutorial permite reconstruir el recorrido de búsqueda por capa («Pluviométrica») o por nombre («Estación 60. Torre SIATA»). El apartado «8 Panel desplegable» indica dónde consultar gráficas y detalles. Conservaría ambas entradas para quien conoce una variable y para quien conoce un sitio. El punto de fricción aparece al pasar de visualizar a obtener la serie.

## a. ¿Qué cambiaría?

**H1 · Ciudadanía — acceso a históricos.** En el geoportal, buscar «Descargar información» en el código fuente. El enlace apunta a `#PaginaDeshabilitadaModal`, cuyo texto indica «Esta sección ha sido deshabilitada temporalmente». El aviso no ofrece una ruta de continuación. Mostrar el estado junto al enlace y ofrecer desde el aviso un canal alternativo verificado y la fecha de actualización. Así se evita que la consulta termine sin una acción disponible. **Fundamento:** FAIR A1, acceso mediante un protocolo definido.

**H2 · Investigación — interpretación temporal.** Buscar «Acumulado Último Día» y «Acumulado Últimas 72 Horas» en las capas del geoportal. La primera etiqueta admite dos interpretaciones, el día civil anterior o una ventana móvil. La diferencia puede cambiar la lluvia atribuida a una creciente nocturna. Confirmar la convención con el responsable y mostrar inicio, fin, zona horaria y unidad al lado de la capa. **Fundamento:** ISO 19115-1, extensión temporal, y FAIR R1, descripción suficiente para reutilizar.

## b. ¿Qué falta?

**H3 · Desarrollo — contrato de descarga.** En el tutorial, buscar «Detalles Menú Capas Geoportal» y luego «Descargar información». El texto identifica el producto histórico y un correo para datos adicionales. En ese apartado falta un ejemplo enlazado de estructura, versión, unidades, códigos de calidad, faltantes y licencia. Un desarrollador tendría que inferir cómo interpretar un archivo antes de integrarlo. Adjuntar una ficha legible por personas y máquinas con una muestra autorizada y un procedimiento reproducible de acceso. **Fundamento:** FAIR I1, R1.1 y R1.2, representación interoperable, licencia y procedencia.

<!-- salto -->

# 1.9 Prioridades de intervención

## c. ¿Qué sobra?

**H4 · Ciudadanía e investigación — instrucciones repetidas.** En el [tutorial](https://siata.gov.co/sitio_web/index.php/tutoriales#geoportal), «2 Usuarios» asocia el registro con el acceso a históricos y «Descargar información» vuelve a describir el servicio. La segunda descripción incluye un contacto que el aviso del [geoportal](https://siata.gov.co/siata_nuevo/) omite. Mantener por separado estas instrucciones puede inducir a registrarse para resolver una interrupción. Sustituir las copias por una ficha única que distinga requisitos de acceso, estado y contacto. Conservar la ayuda para buscar capas y estaciones. **Fundamento:** ISO/IEC 25012, consistencia y actualidad.

## d. Matriz de impacto frente a esfuerzo

El impacto es **alto** cuando se interrumpe el acceso o cambia la interpretación de una serie y **medio** cuando aumenta el trabajo de consulta o integración. El esfuerzo es **bajo** para cambios editoriales, **medio** si exige verificar semántica e interfaz y **alto** si requiere publicar y mantener un esquema versionado. Los plazos son metas acumuladas desde la aprobación.

| Prioridad y plazo | Impacto | Esfuerzo | Responsable y entrega |
|---------------------|-------------|-------------|-----------------------------------------------|
| 1 · H1 · 30 días | Alto | Bajo | Soporte web incorpora estado y alternativa comprobada. |
| 2 · H4 · 30 días | Medio | Bajo | Comunicaciones centraliza la guía y enlaza ambos puntos. |
| 3 · H2 · 90 días | Alto | Medio | Hidrología y SIG explicitan las ventanas de lluvia. |
| 4 · H3 · 180 días | Medio | Alto | Ingeniería y calidad publican el esquema y el ejemplo. |

**Pruebas de aceptación**

- **H1.** Durante una interrupción simulada, una persona identifica el siguiente paso desde el aviso sin volver al buscador.
- **H4.** Actualizar el estado una sola vez y comprobar que tutorial y geoportal remiten a la misma información sin perder el contacto.
- **H2.** Para una lluvia que cruza medianoche, dos analistas identifican los mismos minutos incluidos usando solo la ficha.
- **H3.** Un script interpreta la muestra según el esquema, distingue cero de faltante y recupera la versión y licencia aplicables.

**Cierre de la revisión.** Repetir la consulta directa desde otra conexión y contrastar la ficha con un archivo descargado antes de extender las conclusiones al repositorio. Si el catálogo ya ofrece el contrato descrito en H3, bastaría enlazarlo desde la guía.

[Principios FAIR y numeración de referencia](https://doi.org/10.1038/sdata.2016.18)
