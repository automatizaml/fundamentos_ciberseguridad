# Lección 40 — Seguridad y privacidad del SOC: acceso, segregación de tenants, secretos

[Índice](README.md) · [Anterior](39-dependencias.md) · [Siguiente](41-firmatraza.md)

## Desarrollo técnico

SOC agrega información muy sensible. Analista de infraestructura no necesita documentos, salarios, prompts ni credenciales; rol de auditoría puede requerir referencia a evento de negocio, no contenido. Separar colecciones por tenant y finalidad, autorizar scope en backend, no sólo filtros UI. Identidades nominativas/MFA resistente phishing cuando viable, acceso temporal, logging de consultas y export, aprobación separada para investigación sensible, cifrado tránsito/reposo, retención/disposición. No publicar logs a tercero ni usar una IA externa para analizar incidentes sin aprobación y tratamiento. TLP no reemplaza base legal ni contrato. Si un campo libre puede contener secreto, preferir contrato upstream con allowlist, no regex general.

privacidad.py proyecta siete campos (id,source,category,outcome,time,asset_ref,tenant_ref), excluye document/subject y campo inesperado. Es selección estructural de fixture, no valida contenido de campos ni anonimiza. En real domain/types/longitudes y actor/tenant derivados de fuente confiable; los refs pueden reidentificar y son datos protegidos según contexto. Auditoría de acceso al SIEM/EDR/CTI mismo. Separar administrador de plataforma y analista, roles por tenant, acceso de emergencia con registro y retest. Verificar salida de notificación no contiene PII, query ni links con token. Si un operador cambia política o elimina evidencia, detectar por fuente independiente. Revisión legal específica M31; no conclusión en aula.

## Práctica y evidencia

- [Laboratorio 31: privacidad](laboratorios/31-privacidad.md) · [Código](codigo/privacidad.py)
- [Laboratorio 19: tlp](laboratorios/19-tlp.md) · [Código](codigo/tlp.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R776, R786, R785, R757 en el [catálogo de fuentes](../../docs/referencias.md).
