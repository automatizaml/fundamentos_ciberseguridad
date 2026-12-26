# Lección 31 — CISA KEV, inventario de vulnerabilidades y priorización basada en afectación

[Índice](README.md) · [Anterior](30-misp.md) · [Siguiente](32-epss.md)

## Desarrollo técnico

CISA KEV cataloga vulnerabilidades con evidencia de explotación conocida según criterios de CISA; no lista universal, ausencia no implica no explotación. CVE describe identidad de vulnerabilidad, CVSS severidad técnica, KEV evidencia conocida, EPSS estima probabilidad explotación en próximos 30 días según modelo, no probabilidad individual de tu sistema. Antes de priorizar confirmar producto, edición, versión, configuración, alcance de exposición y controles, advisories oficiales. Una CVE conocida puede no afectar instancia específica; no inferir por nombre paquete ni instalar/ejecutar pruebas ofensivas. Usa inventario y verificación de versión/control. No leer feeds reales aquí. Plazo de KEV dirigido a organismos según marco aplicable; no atribuir obligación Chile sin análisis legal.

vuln.py regla didáctica: affected False→VERIFY_INVENTORY incluso si KEV/exposure/score altos; affected + KEV + exposed→URGENT_REVIEW; crítico con KEV o exposed o CVSS≥9→HIGH_REVIEW; EPS≥.5 schedule; resto normal. "affected false" en modelo representa no confirmada, no conclusión de no afectación. Decisión no instala parche. CVSS6 con KEV y exposición puede más urgente que CVSS10 no confirmada. Separa owner y mantenimiento: verificar fix, backup/rollback, test de aplicación, confirmar versión y remediación. Plan de parche M15/16 y continuidad M23. Si no se puede actualizar, compensación temporal y revisión fecha; no asumir firewall suficiente.

## Práctica y evidencia

- [Laboratorio 23: vuln](laboratorios/23-vuln.md) · [Código](codigo/vuln.py)
- [Laboratorio 11: baseline](laboratorios/11-baseline.md) · [Código](codigo/baseline.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R779, R778, R777, R757 en el [catálogo de fuentes](../../docs/referencias.md).
