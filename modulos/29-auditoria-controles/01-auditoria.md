# 01. Qué significa auditar la seguridad

[Índice](README.md)

**Objetivo: distinguir auditoría, evaluación técnica, pentest y gestión de riesgo.**

## Desarrollo

Auditar no es buscar el máximo número de vulnerabilidades ni ejecutar herramientas contra un sistema. Es comparar evidencia respecto de criterios explícitos, con alcance, responsabilidad y método. Una evaluación técnica comprueba propiedades concretas (por ejemplo si dos identidades distintas pueden leer documentos ajenos). Una auditoría de gestión incluye políticas, roles, ejecución y mejora. Una prueba de penetración autorizada puede ser insumo, pero su objetivo y límites son diferentes. Esta unidad no realiza intrusiones ni evalúa activos reales.

Si el criterio es «un tenant sólo puede acceder a sus documentos», la evidencia relevante comprende diseño (identidad y RLS), implementación (código/config), operación (pruebas positivas y negativas) y periodo/version. Una declaración de desarrollador no sustituye prueba. Un HTTP 200 no certifica autorización; si el usuario no debía acceder, es falla. Un 403 esperado sí puede ser una prueba positiva del control de denegación, siempre que se demuestre que el caso era apropiado.

La actividad exige independencia suficiente y conflicto de interés declarado. En una pyme el mismo equipo puede desarrollar y evaluar; reconocer esta limitación y obtener revisión de otro responsable. Una conclusión se refiere a criterio/activo/fecha, no a seguridad absoluta.

## Práctica y referencias

Ejercicio: clasificar tres escenarios (inventario, revisión de acceso, gestión de recuperación) en criterio, evidencia y resultado. Referencia NIST 800-53A Rev5 y ISO 19011:2026 (página pública, no reproduce norma).

[Fuentes oficiales](referencia/fuentes.md).
