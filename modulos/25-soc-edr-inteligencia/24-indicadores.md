# Lección 24 — IOC, observables, IOA, TTP: tipos, semántica y caducidad

[Índice](README.md) · [Anterior](23-cti.md) · [Siguiente](25-confianza.md)

## Desarrollo técnico

Observable es dato observado (hash, dominio, IP, identificador de proceso, evento); indicador expresa condición/patrón que puede sugerir actividad; TTP describe patrón de comportamiento; IOA es término usado para señales de conducta, no estándar universal. Un IOC no es prueba de incidente, ni bloqueo automático. IP compartida CDN y dominios de hosting pueden servir usos benignos, cambian de dueño; hash exacto sensible a cambio de bytes e identifica contenido, no contexto. Distingue exacto, prefijo, dominio padre, subdominio, wildcard según semántica; no ampliar matches sin precisión. IPv4/IPv6 formas equivalentes, case de dominio y punto final, IDN/punycode deben tratarse según estándar y política.

indicadores.py canonicaliza hash hexadecimal 64 caracteres, dominio ASCII restrictivo lowercase sin punto final, IP con ipaddress. Usa lab.example sin resolver DNS. No URL/IDNA, comodines, subdominios, checks de todas restricciones; perfil local cerrado. Match exige kind, igualdad valor, not revoked y valid_from≤now<valid_until. TTL no prueba legitimidad; expiración significa no usar como indicador activo sin revalidación, conservar histórico protegido. Ejemplo 10..100, now50 match,100 fuera. Intel relevante debe asociar source, confidence, first_seen/last_seen, valid_from/valid_until, recency y marking. No convertir hit de IP compartida en bloqueo de cliente. Registrar negatives de scope y match obsoleto.

## Práctica y evidencia

- [Laboratorio 18: indicadores](laboratorios/18-indicadores.md) · [Código](codigo/indicadores.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R774, R760, R761 en el [catálogo de fuentes](../../docs/referencias.md).
