# 18. Correlación de logs de aplicación, proxy y host

[Índice](README.md) · [Código relacionado](codigo/correlacion.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Correlación reduce muchas señales a hipótesis verificables. En proxy y app, request_id debe ser generado/validado por componente confiable y propagado por operación, no controlado por cliente. Incluir tenant, fuente, ventana, actor opaco y versión de servicio cuando disponible. Una IP compartida no identifica al usuario. TLS, NAT, proxy y colas alteran contexto (M26). Debe existir binding de entidad y prueba negativa de cruce de tenants. 

Join del modelo: tenant igual, request_id no vacío e igual, |delta|≤max_seconds. Devuelve pares candidatos, no deduce quién causó evento ni vincula host por IP. Ejemplo proxy a rq1 12:00:01, app a rq1 12:00:04, ventana5→candidato; b rq1 misma hora→no. Si proxy no propaga ID, falla, no "buscar parecidos". Para FIM sin request_id, la relación por ventana y activo es hipótesis, comparar cambio aprobado. No juntar por timestamp/actor global. La relación de un evento app con otro no convierte los dos en incidentes separados.

Para hallar alcance, incluir intervalo más conservador por reloj y fuentes, versiones de políticas, evento de deployment, logs de seguridad y estado fuente. Formular alternativas: cambio legítimo, bug de autorización, actividad externa. Cada una requiere test o evidencia que la refute. Si falta fuente, registrar limitación y siguiente paso autorizado. No reconstruir secretos ni recuperar documentos de clientes para probar.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con correlacion.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R836 — [NIST SP 800-86 (2006)](https://csrc.nist.gov/pubs/sp/800/86/final). Forense y respuesta; guía histórica conceptual, no recetas actuales.
- R844 — [NIST SP 800-92 (2006)](https://csrc.nist.gov/pubs/sp/800/92/final). Gestión de logs, conceptos.
