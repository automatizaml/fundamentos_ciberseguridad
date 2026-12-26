# 38 · Arquitectura de ISO/IEC 27001: de contexto a mejora

**Competencia:** explicar los grandes grupos de requisitos y asociarlos a actividades de implementación y evidencias originales.

En la edición 2022, la parte de requisitos de sistema de gestión se organiza en grupos sobre contexto, liderazgo, planificación, apoyo, operación, evaluación de desempeño y mejora (habitualmente identificados como secciones 4–10). Esto no es una transcripción ni un checklist normativo; cada grupo se estudia con la pregunta de diseño correspondiente. El Anexo A es referencia de controles y no reemplaza requisitos de gestión.

## Lectura operativa

| Área conceptual | Pregunta | Ejemplo de implementación | Evidencia de actividad |
|---|---|---|---|
| contexto | ¿qué incluye SGSI y por qué? | mapa servicios, partes y alcance | revisión y cambios |
| liderazgo | ¿quién dirige y responde? | política, dueños, mandato | decisión y recursos |
| planificación | ¿qué puede desviar objetivos? | método, registro, objetivos | evaluación, tratamiento |
| apoyo | ¿cómo se sostienen capacidades? | formación, comunicación, documentos | competencias y control de versiones |
| operación | ¿se ejecuta lo planificado? | controles, cambios y proveedores | pruebas, registros y reevaluaciones |
| desempeño | ¿qué resultados produce? | métricas, auditoría interna, revisión | cobertura, hallazgos y actas |
| mejora | ¿qué hacemos ante fallo? | análisis causa, corrección, retest | hallazgos cerrados con evidencia |

No debes hacer un documento por fila si una evidencia integrada cumple finalidad. Tampoco inferir conformidad de la tabla; comparar texto oficial adquirido con alcance y resultados. Planificar sin ejecutar no acredita operación. Ejecutar sin medir no acredita eficacia. Mejorar no es borrar la versión vieja; requiere que la acción corrija la causa y se verifique.

## PDCA como lente pedagógica

Plan: contexto, riesgos, metas y controles. Do: recursos y operación. Check: medir, evaluar, auditar y revisar. Act: corrección, aprendizaje, nueva planificación. El ciclo PDCA es una manera de entender flujo, no afirma estructura literal de la norma. Las fases se solapan: mientras se opera, surgen cambios de riesgo que requieren planificación.

~~~mermaid
flowchart LR
 P[Planificar política y riesgos] --> D[Implementar y operar]
 D --> C[Medir, auditar y revisar]
 C --> A[Corregir y mejorar]
 A --> P
~~~

## Política y requisitos

Se distingue política de tratamiento: política establece dirección, reglas y responsabilidades; procedimiento describe cómo cumplir; evidencia demuestra ejecución. Si el alcance excluye un servicio, documenta por qué y cómo se gestionan interfaces. Una revisión de contexto considera relevancia de clima conforme enmienda 2024 y requisitos de partes interesadas. No asumas que la enmienda crea por sí misma un control técnico específico.

**Práctica:** crea una matriz de siete áreas con «diseño», «operación observada» y «pendiente». Identifica una fila con documento pero sin práctica y una con prueba sin dueño. Fuentes [ISO/IEC 27001](referencia/fuentes.md#r910) y [enmienda](referencia/fuentes.md#r911).
