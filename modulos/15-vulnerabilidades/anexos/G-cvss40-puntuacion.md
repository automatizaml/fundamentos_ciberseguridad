# Anexo G — Catálogo de comandos y oráculos para CVSS 4.0

[Índice](../README.md) · [Lección 21](../21-cvss40-puntuacion.md) · [Laboratorios R y S](../laboratorios/R-puntuacion.md)

## Comandos reproducibles

Ejecutar en la raíz del módulo. DATOS apunta al directorio externo preparado según R. El contraste Node requiere además S; no se ejecuta sobre sistemas reales ni se consultan feeds.

| Comando | Propósito |
|---|---|
| `python3 --version` | Versión del intérprete |
| `node --version` | Versión del oráculo opcional |
| `git hash-object "$DATOS/cvss_lookup.js"` | Identidad de tabla de puntuación |
| `git hash-object "$DATOS/max_composed.js"` | Identidad de máximos |
| `git hash-object "$DATOS/max_severity.js"` | Identidad de profundidades |
| `git hash-object "$DATOS/cvss_score.js"` | Identidad del algoritmo de referencia, solo S |
| `python3 -B codigo/cvss40.py` | Parser y clase sin scoring |
| `python3 -B codigo/cvss40_puntuacion.py --datos "$DATOS"` | Traza de grupos y puntuación |
| `python3 -B codigo/cvss40_validacion.py --datos "$DATOS"` | 23 oráculos esperados |
| `python3 -B -m unittest discover -s tests -p test_cvss40_puntuacion.py -v` | 22 pruebas unitarias nuevas |
| `python3 -B -m unittest discover -s tests -q` | Suite completa: 171 |
| `python3 -B codigo/cvss40_contraste.py --datos "$DATOS"` | Contraste de 116.998 vectores, solo S |

## Oráculos de regresión

Los vectores completos y la revisión se encuentran en [fixture JSON](../fixtures/cvss40_referencia.json). Afirmar correspondencia con la referencia de FIRST fijada, no con la puntuación de una vulnerabilidad real.

| Caso | MacroVector | Score |
|---|---|---:|
| faq_base | `001200` | 8.7 |
| faq_amenaza_ambiente | `001200` | 8.7 |
| faq_efectivo | `001200` | 8.7 |
| ejemplo_15_13 | `001211` | 7.0 |
| base_15_13 | `001200` | 8.8 |
| sin_impactos | `002201` | 0.0 |
| suplemental | `001200` | 8.8 |
| amenaza_x | `001200` | 8.8 |
| amenaza_a | `001200` | 8.8 |
| amenaza_p | `001210` | 7.8 |
| amenaza_u | `001220` | 6.7 |
| requisito_h | `001200` | 8.8 |
| requisito_m | `001201` | 8.0 |
| requisito_l | `001201` | 7.9 |
| safety_si | `001000` | 9.7 |
| safety_sa | `001000` | 9.7 |
| ambiente_mav_l | `101200` | 7.0 |
| ambiente_mpr_h | `101200` | 7.0 |
| maximo | `000000` | 10.0 |
| base_alto | `000100` | 10.0 |
| perfil_fisico | `212221` | 0.1 |
| ambiente_impacto_nulo | `002201` | 0.0 |
| frontera_binaria | `101100` | 8.5 |

## Recetas adicionales de diagnóstico

- Si no coincide el hash: revisar revisión, formato Raw y finales de línea; no relajar verificación.
- Si no coincide MacroVector: revisar parser, métricas modificadas, defaults y EQ; no corregir el número manualmente.
- Si coincide MacroVector pero no score: examinar máximo dominante, vecino, profundidad, denominador y orden de operaciones.
- Si la diferencia es 0.1: comparar valor previo binario con valor Decimal y revisar la regla de desempate. No asumir automáticamente que se trata de redondeo.
- Si todos los impactos efectivos son N: confirmar el caso especial antes de usar la tabla.
- Si un supplemental cambia score: investigar una regresión; su valor no interviene en la puntuación.
