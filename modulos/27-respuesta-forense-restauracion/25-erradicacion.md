# 25. Erradicación y reconstrucción limpia: criterios de confianza

[Índice](README.md) · [Código relacionado](codigo/aprobacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Contención reduce impacto inmediato; erradicación elimina causa o condición que permite reaparición. No basta reiniciar y observar que alerta desaparece. Si causa es bug de autorización, corregir diseño/implementación y probar positivo/negativo por tenant. Si credential comprometida, identificar ámbito y plan de invalidación/rotación autorizado, dependencias y continuidad; no ejecutar en este curso. Si host no confiable, reconstrucción desde imagen/infra confiables puede ser preferible a limpieza parcial, preservando evidencia primero y verificando versión y cadena de suministro. No usar artefacto desconocido para reconstruir. M28 malware desde defensa sigue después; no malware real.

Plan: hipótesis de causa y evidencia, cambio correctivo versionado, origen confiable, prueba de mitigación, prueba que no rompe negocio, rollback. Evaluar alcance temporal: restaurar backup anterior al problema puede reintroducir vulnerabilidad y pérdida de datos legítimos; corregir condición antes de publicar. Revocar accesos de alcance autorizado requiere coordinar tokens/certificados y clientes, sin escribir secreto en expediente. No prometer erradicación completa cuando hay fuentes ciegas.

En aula, decidir sólo PROPUESTA con aprobación, scope, expiry, dependencies y rollback. No conectar a APIs ni ejecutar comandos de aislamiento o rotación. En un caso real, documentar qué control se validó, qué incertidumbre persiste y criterio para vigilancia reforzada. No tratar "sin alertas" como éxito si sensor ciego.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con aprobacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
