# 08-J — Inventario declarado y correlación de eventos

[Índice](../README.md) · [Teoría](../05-firewalls-plataformas.md), [Operación](../12-operacion.md) · [Inventario](../codigo/exposicion.py) · [Eventos](../codigo/eventos.py)

**Tiempo:** 90 min. Solo datos ficticios. Opcional consulta local propia de solo lectura autorizada; no capturar ni escanear.
```bash
python3 -B codigo/exposicion.py
python3 -B codigo/eventos.py
```
Inventario: db ::5432 publicada→revisar_publicacion_fuera_contrato; proxy wildcard 443→revisar_wildcard; API loopback→loopback_declarado; SSH gestión→gestion_declarada. No declarar vulnerabilidades confirmadas. Propón caso alias IPv6 y publicación contradictoria loopback; separa binding de ruta/política. Los puertos no prueban servicio.

Eventos: cinco registros, s1 permite edge y proxy, deniega PDP tenant; s2 deny host; s3 deny proxy límite. Agrega evento ficticio id s4 y contabiliza. Intenta campo extra de nombre token sin valor real y clave duplicada: ValueError. Explica por qué JSON bien formado no significa esquema/autenticidad correctos. Diseña política de minimización y retención. Consulta opcional ss -lnt propia o Get-NetTCPConnection propia, si existe y se autoriza; resultados no publicarlos, registra error si no se pudo. No ejecutar en producción. Evidencia: inventario, flujo de eventos, hipótesis y límites.
