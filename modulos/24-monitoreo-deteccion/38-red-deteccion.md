# Lección 38 — IDS, Suricata, Zeek, flow logs y límites de visibilidad

[Índice](README.md) · [Anterior](37-deteccion-auth.md) · [Siguiente](39-calidad.md)

## Desarrollo técnico

IDS red observa tráfico/metadatos; cobertura punto observación, cifrado, pérdida/topología. Suricata EVE JSON tipos alert/flow/DNS según config; Zeek registros conexiones y análisis protocolos. No firewall, pasivo no bloquea. TLS cifra payload; metadata limitada, no interceptar terceros. Flow log cloud agregación/decisión según proveedor, no bytes completos ni identidad aplicación.

flujo.py matriz proxy→api:8443, api→db:5432, worker→storage:443. worker→db REVIEW, no ataque. Sentido/puerto, sin connection-state/retorno/NAT/protocolos; conexión esperada también puede acceder indebido. Deepquery parser egreso sólo storage/servicio, señal fuera matriz revisar identidad y cambio. M23 prevención; monitor no reemplaza. Staging red propia: registros sanitizados/captura aprobada, sensor placement, packet loss y privacidad. No escaneo/tráfico inducido/interceptación Internet. Validar schema, zona, dirección, bytes/duration y duplicación. Control salud y evento benigno; correlacionar app, no atribuir persona por IP. Regla alerta volumen vs decisión vs contexto.

## Práctica y evidencia

- [Laboratorio 27: flujo](laboratorios/27-flujo.md) · [Código](codigo/flujo.py)
- [Laboratorio 26: ventana](laboratorios/26-ventana.md) · [Código](codigo/ventana.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R753, R754, R752 en el [catálogo de fuentes](../../docs/referencias.md).
