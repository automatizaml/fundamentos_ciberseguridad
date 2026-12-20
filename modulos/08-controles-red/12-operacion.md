# 8.12 — Operación y diagnóstico de controles por evidencia

[Índice](README.md) · [Anterior](11-ot.md)

**Objetivos:** correlacionar decisiones desde borde hasta recurso, diseñar validación positiva/negativa, detectar límites de medición y presentar propuesta reversible.

La arquitectura SAD recibe HTTPS por proxy, API interna y PostgreSQL, con gestión y backup separados. Si el cliente reporta «no funciona», evita inferir que es firewall por timeout. Si aparece HTTP 403, no demuestra la causa exacta (puede ser app, WAF, proxy o autorización). Un HTTP 200 indica respuesta según contrato HTTP, no necesariamente que haya firmado documento correcto. Una prueba de acceso debe asociarse a intento, tiempo, punto y resultado esperado.

## Secuencia de evidencia

1. Define operación y contrato: recurso, sujeto/tenant de prueba sintético, familia, tiempo, dirección, autorización y no efectos reales.
2. Confirma DNS y ruta conceptual según módulo 07; en laboratorio real autorizado, observar configuración y listener pertinentes. No cambiar ruta por sospecha.
3. Borde: política cloud/host, cadena/namespace, decisión, tupla antes/después de DNAT, retorno.
4. Túnel si aplica: negociación y tráfico, IP interior, ruta/AllowedIPs, política posterior a descifrado.
5. Proxy: host/URI, backend elegido, tiempo por tramo, resultado TLS; no exponer tokens ni payload.
6. PEP/app: identidad verificada, tenant/recurso, acción, postura, expiración, regla de autorización, resultado de negocio.
7. Dependencias DB/cache/backup: alcance y permisos, estado operación y posible idempotencia.
8. Contrastar negativo: un caso claramente no autorizado de datos artificiales debe ser rechazado en el nivel previsto, no por casualidad debida a caída de backend.

Una sola correlación no implica que relojes estén sincronizados. IDs deben generarse/validarse por componentes confiables; no tomar identificador arbitrario de usuario para agregar datos sin revisión. Logs pueden faltar por sampling, fallos de transporte o retención. Las métricas de conteo siguen siendo útiles si se documenta cobertura y unidad.

## Eventos minimizados

[eventos.py](codigo/eventos.py) usa cinco líneas JSON ficticias con id, ts entero, punto, decision y motivo categórico. Valida esquemas exactos, no acepta campos duplicados, valores fuera de dominio, metadatos largos ni más de 1000 líneas. Agrega contadores por punto/decisión/motivo y ordena evidencia por id/tiempo. No recibe logs reales ni demuestra integridad, sincronización ni autenticidad. Evitar registrar tokens, privados de VPN, header Authorization, cuerpo de documentos, query con datos personales, cookies o claves. Identificadores reales pueden ser datos personales; minimizar, limitar acceso/retención y evaluar base jurídica según caso. Los ejemplos se mantienen sintéticos.

| id | ts | punto | decisión | motivo |
|---|---:|---|---|---|
| s1 | 1 | edge | allow | regla |
| s1 | 2 | proxy | allow | ruta |
| s1 | 3 | pdp | deny | tenant |
| s2 | 4 | host | deny | default |
| s3 | 5 | proxy | deny | limite |

Para s1, si los eventos corresponden al mismo intento, el punto de decisión de recurso denegó por tenant aunque borde y proxy permitieron. No abrir reglas para ese caso. s2 se observa denegación host; no afirmar que no hubo otras decisiones. s3 limite: diferenciar número de peticiones, costo, identidad y saturación.

## Métricas y cambio controlado

- Cobertura positiva: flujos requeridos verificados / flujos requeridos definidos. Un 100% sin casos negativos no prueba aislamiento.
- Cobertura negativa: controles negativos observados / negativos de contrato. No confundir con porcentaje de ataques bloqueados.
- Reglas temporales vencidas, flujos sin dueño, divergencia runtime/permanent, porcentaje de recursos con identidad propia.
- Capacidad y disponibilidad: contadores de errores por motivo y ventana, tasa, p95 si se dispone de muestras, saturación, recuperación.

No comparar porcentajes de denominadores diferentes sin mostrar numerador. Un cambio mejora aislamiento si reduce flujos no autorizados sin romper requeridos, con resultado comprobado. Guía de presentación: diagrama, matriz, inventario de exposición, simulaciones y tests, hipótesis, limitaciones, propuesta, recuperación y responsable. En caso de operación de firma con timeout, no reintentar indiscriminadamente: consultar estado mediante ID idempotente y contrato. No modificar controles ni revocar credenciales reales en estas prácticas.

**Prácticas:** [08-J](laboratorios/08J-exposicion.md) y [08-K](laboratorios/08K-arquitectura.md). **Fuentes:** R95, R96, R101, R106–R111.
