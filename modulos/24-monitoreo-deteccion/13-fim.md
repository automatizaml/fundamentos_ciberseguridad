# Lección 13 — File Integrity Monitoring: baseline, hashes, metadata y listas autorizadas

[Índice](README.md) · [Anterior](12-linux-audit.md) · [Siguiente](14-nginx.md)

## Desarrollo técnico

FIM compara estado con baseline de archivo lógico. Hash distinto indica diferencia bytes, no legitimidad. Owner/permisos/symlink relevantes aunque contenido igual. Cambios breves entre snapshots pueden perderse; host comprometido controla agente. FIM no sandbox/AV. Laboratorio dos archivos temporales SHA-256, modifica config y elimina política; ambos detectados. Rechaza symlinks y limita tamaño, no TOCTOU ni directorio adversario, sólo nombres fijos propios. En staging monitorizar lista crítica pequeña, baseline release firmado/verificado y cambio autorizado. No monitorizar llaves, filestore clientes o logs alta frecuencia. Metadatos modo, uid/gid, tipo, ruta, estado; no hash de secrets baja entropía.

Tras despliegue cambio debe corresponder commit/paquete/ventana/rol. Real-time notificación filesystem no garantiza no pérdida por saturación; rescan detecta estado persistente. Medir latencia, cobertura, cambios previstos y falsos positivos. Baseline nuevo con revisión independiente, no autoaceptar para callar alertas. Prueba fichero ausente y symlink sin leer destino.

## Práctica y evidencia

- [Laboratorio 11: fim](laboratorios/11-fim.md) · [Código](codigo/fim.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R750, R692, R693 en el [catálogo de fuentes](../../docs/referencias.md).
