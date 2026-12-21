# 40. CI/CD por etapas: tests, build, SBOM, scan, firma y admisión

[Índice](README.md) · [Anterior](39-runners.md) · [Siguiente](41-rollout.md)

**Objetivo observable:** explicar el mecanismo y sus límites; compara digest, source commit, builder, buildType y materiales.

CI comprueba integración de cambios, CD prepara o ejecuta release según política. No significa desplegar automáticamente todo merge. Diseño:
~~~text
PR -> pruebas/lint/contratos -> revisión -> commit protegido
   -> build aislado con inputs fijados -> D
   -> SBOM+scanner+VEX -> atestación+firma -> verify
   -> staging D -> salud/negativos/restore -> autorización
   -> promoción D -> métricas y rollback
~~~
En cada etapa define entradas, salida confiable, identidad, permisos, artefactos y condición de aborto. Un scanner bloqueante debe distinguir "hallazgos" de fallo del scanner o DB sin cobertura: ambos pueden impedir aprobación si evidencia obligatoria falta. Evita gate que permite deploy si job skipped o resultado no disponible. Conserva hashes y expiración de excepción; no copies datos productivos como test. La promoción debe recibir digest D, no resolver tag latest o hacer build nuevamente después de verify; si el destino usa otra arquitectura, verificar manifest de plataforma.

Ejemplo de promoción: build produce manifest SHA D1; prueba detecta que API intenta escribir /app y falla en read-only. Corrige código/config en commit nuevo (no quitar todo hardening), rebuild D2 y reevalúa, no reutilices SBOM D1. Firma D2 incluyendo procedencia correspondiente y prueba con perfil equivalente al de producción. Release aprobado requiere evidencia efectiva, retiro de imagen anterior conforme a retención y ruta de rollback. En anexo G, flujo conceptual no workflow activado. Se evaluó contrato de procedencia y firma local; CI, scanner, Cosign, registry y deployment no ejecutados.

## Consolidación práctica

Realiza el [laboratorio 23](laboratorios/23-procedencia.md) con [código original](codigo/procedencia.py). Cambiar source o builder falla aunque otros campos válidos; no firma por sí misma. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R584, R589, R593, en [referencias](../../docs/referencias.md).
