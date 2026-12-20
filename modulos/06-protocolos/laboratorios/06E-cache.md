# 06-E — Caché DNS y migración de un servicio

[Índice](../README.md) · [Teoría](../05-dns-arquitectura.md) · [Código](../codigo/dns_cache.py)

**Tiempo:** 45–75 min. Reloj sintético inyectado y caché en memoria; sin resolución real.
```bash
python3 -B codigo/dns_cache.py
```
Salida: t0 TTL300; 120 TTL180; 299 TTL1; 300 None. Clave lógica (nombre, tipo, clase). El ejercicio usa entradas canonizadas manualmente, reloj monótono simulado; no implementa TTL negativos DNS, cadenas CNAME, stale ni validación.
1. A TTL300 y AAAA TTL60 del mismo nombre: ¿cuándo falta cada tipo? Extiende código en copia y registra.
2. Supón que autorización para cambiar RR A en t100; caché que lo obtuvo t0 sigue mostrando valor anterior hasta t300 en modelo simple. Un resolutor que cacheó t99 puede conservar antiguo hasta t399. Explica por qué "ya lo cambié" no significa propagación instantánea.
3. Caso capacidad 2: entradas A/B con vencimientos 10/30, agrega C vencimiento 15 a t0; sale A por política del modelo. TTL0 elimina/no conserva, no implica que todos recursivos lo traten exactamente igual.
4. Plan documental: bajar TTL con antelación, confirmar expiraciones según visibilidad, mantener IP/certificado anterior durante transición autorizada, monitorear errores, revertir si es necesario. No cambiar registro real.
5. Dibuja rol stub, recursivo, autoridad; distingue DNS de archivo hosts/namespace.
**Evidencia:** tabla de tiempos, dos casos adicionales, plan de migración ficticio.
