# Evaluación — 100 puntos

[Índice](README.md) · [Soluciones](soluciones.md)

Resolver en el entorno de aula con los fixtures originales. Entregar código o resultados reproducibles, revisión de arquitectura y justificación de cada estado. No consultar destinos externos ni usar cuentas, datos o secretos reales.

| Competencia | Puntos | Criterio |
|---|---:|---|
| DFD y flujo de datos (A/B) | 15 | 11 nodos, 10 aristas, 9 cruces; identificar autoridad y finalidad, y probar una selección denegada |
| STRIDE y riesgo (C/D) | 15 | Hipótesis vinculada a flujo, consecuencia, propietario y control; matriz 3×3 e incertidumbre |
| Trazabilidad (E) | 10 | Denominador 10 y estados explícitos, no confundir pruebas con cobertura |
| Fronteras web (F–H) | 15 | Diferenciar origen y autorización, proxy confiable y DTO; tres casos negativos |
| Contexto, segmentos y HTTP (I–K) | 10 | Revocación, arista mínima y evidencia HTTP local 200/404 |
| Baseline, AST, SCA y SBOM (L–O) | 15 | Cuatro tipos de evidencia sin extrapolaciones; caso de base de avisos ausente |
| Build, procedencia y CI (P–R) | 10 | ZIP reproducible, identidad y límites de procedencia; permisos mínimos |
| Gate, canary e integrador (S–U) | 10 | Gate correcto, candidato distinto rechazado; muestra, aislamiento y recuperación |

La prueba se considera completa con 70 puntos como pauta didáctica, no habilitación profesional. Un resultado que marque como liberado el candidato sin procedencia auténtica y controles suficientes no cumple el último bloque, aunque el código esté verde. Entregar el informe de plantilla 08 con observaciones verificadas y pendientes.
