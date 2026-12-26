# 18. Severidad técnica, impacto empresarial y prioridad

[Índice](README.md)

**Objetivo: usar conceptos sin mezclar CVSS y riesgo operativo.**

## Desarrollo

CVSS comunica severidad de vulnerabilidades de software; versión 4.0 oficial FIRST, desarrollada en M15. No usar número para puntuar incumplimiento documental, pérdida de backup o riesgo de proveedor sin vulnerabilidad CVSS aplicable. Impacto de negocio, exposición, criticidad, controles y confianza orientan prioridad de remediación. CVSS base alto puede tener exposición limitada; hallazgo de tenant crítico puede no tener CVE.

Modelo priority cualitativo: high+known+confirmed -> P1; high o unknown impacto, o exposición unknown -> P2_REVIEW; medium -> P2; low -> P3. Es política de aula explícita, no método universal. Unknown no significa seguro y no equivale a confirmar explotación. Prioridad cambia si evidencia/marco cambia, conservar historial. No usarlo como único criterio de escalamiento real. 

Ejemplo: carencia de prueba restore independiente afecta continuidad de firma, prioridad review alta por incertidumbre y dependencia. Acceso cruzado confirmado en staging ficticio, impacto alto y exposición conocida en scope, P1. Revisar si condición se refleja en producción sólo con autorización, no inferir.

## Práctica y referencias

Ejercicio: comparar tres casos, razonar exposición y confianza. Referencias FIRST CVSS v4, M15.

[Fuentes oficiales](referencia/fuentes.md).
