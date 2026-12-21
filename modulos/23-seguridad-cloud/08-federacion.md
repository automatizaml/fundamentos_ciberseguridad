# Lección 08 — Federación OIDC de workloads: issuer, audience, subject y claims

[Índice](README.md) · [Anterior](07-sesiones.md) · [Siguiente](09-mfa-jit.md)

OIDC se apoya en OAuth y tokens firmados para afirmar identidad; en federación workload un proveedor valida un token de IdP y autoriza intercambio conforme a trust. Revisar issuer exacto, audience esperada, subject/contexto de repositorio/entorno, firma con claves de confianza, vigencia, algoritmos y otros claims soportados. En GitHub Actions el job requiere id-token: write para solicitar token OIDC; esto no otorga automáticamente permisos en cloud, que dependen del proveedor. No otorgarlo a jobs no confiables ni ampliar trust para cualquier repo. Claims válidos no prueban que el artefacto sea aprobado; aplica gate del módulo 22.

Ejemplo ficticio: issuer https://id.aula.invalid, audience deploy-aula, subject repo:aula/proyecto:environment:staging. Si cambio subject a otro ambiente aunque la firma sea válida, la trust policy debe denegar. Exp limita el tiempo durante el cual se acepta token/intercambio; puede haber riesgo de reuso hasta exp y condiciones distintas para token obtenido. No considerar jti como protección replay si no hay validación de un solo uso; nuestro fixture jti está fijo para identificar perfil, no implementa replay cache. Una política real verifica metadata/JWKS del issuer con TLS y rotación confiable y no obtiene clave de input no confiable.

El laboratorio firma bytes JSON estables con Ed25519 efímera; verify valida esquema cerrado, issuer/aud/sub exactos, iat<=now<exp, TTL<=300, fixture jti y firma. Alterar exp o usar clave distinta rechaza. No es JWT/JWS ni emite token interoperable; no red/claves externas. El módulo 20 estudia JWT y OIDC. Este ejercicio muestra separación entre integridad de claims y autorización de política. Para propia CI, prepara pruebas de token fixture válido y negativo de rama no aprobada con proveedor en staging; no activar workflow aquí.

## Práctica y evidencia

- [Laboratorio 06: federacion](laboratorios/06-federacion.md) · [Código](codigo/federacion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R613, R614, R615 en el [catálogo de fuentes](../../docs/referencias.md).
