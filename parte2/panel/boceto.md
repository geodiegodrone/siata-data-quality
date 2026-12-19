# F1 · Boceto para el coordinador de turno

Primero identificar qué estación necesita atención, después localizar el intervalo y decidir si escalarlo. Separar las observaciones de las inferencias y mantener hora colombiana visible.

```
Red SIATA                        corte · zona · ayuda
Salud     Series     Episodios     Relaciones
──────────────────────────────────────────────────────
Pregunta operativa                    filtros locales
Resultado principal                   alcance temporal
──────────────────────────────────────────────────────
Salud       estación × variable · tres estados con texto
Series      observación · intervalo · huecos y banderas
Episodios   inicio · duración · tipo · origen · gravedad
Relaciones  curva por desfase · ajuste del ciclo diario
──────────────────────────────────────────────────────
Interpretación · límites · acción del turno
```

¿Dónde faltan datos? ¿Coincide el cambio con una bandera? ¿Qué episodios requieren inspección? ¿Persiste la asociación al retirar la hora del día? La navegación separa estas preguntas para que el operador vea una decisión por pantalla.
