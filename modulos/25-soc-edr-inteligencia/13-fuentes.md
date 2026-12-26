# Lección 13 — Normalización endpoint Windows/Linux y sensibilidad de campos

[Índice](README.md) · [Anterior](12-procesos.md) · [Siguiente](14-archivo.md)

## Desarrollo técnico

En Sysmon EventID 1 proceso creado; EventID 3 conexión según config, 11 creación de archivo según cobertura. Security y Sysmon separan providers/channels. No prometer que todos están habilitados. Linux puede proveer auditd, osquery, journal o agente; process_ref y boot deben derivar de fuente/resolución adecuada. Normalizar no perder procedencia: conservar identificador original, fuente, parser versión, hora de origen/ingestión y referencia protegida. No registrar command line, env, archivos o contenido real por defecto. Un mismo ID numérico de distinto proveedor puede significar otra cosa.

normalizar.py compara dos perfiles inventados: Windows provider "Microsoft-Windows-Sysmon" + event_id1 y Linux kind process_start; ambos proyectan host/boot/guid/parent/pid/time. Es contrato sintético, no esquema Sysmon completo ni lector auditd. Rechaza campo extra, provider distinto y ausencia boot. El proceso real de ingestión convierte a formato estable, con mapeo versionado y pruebas de campos ausentes. Para combinar señales de diferentes sensores, no afirmar igualdad de IDs sin resolución corroborada. Un GUID puede no ser global entre vendors. En staging probar evento inocuo, recolectar sólo metadatos autorizados, verificar negativos y rechazo scope. El M24 cubre calidad, cursor y UTC; aquí prioriza utilidad de investigación y limitación de invasividad.

## Práctica y evidencia

- [Laboratorio 09: normalizar](laboratorios/09-normalizar.md) · [Código](codigo/normalizar.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R764, R769, R770, R785 en el [catálogo de fuentes](../../docs/referencias.md).
