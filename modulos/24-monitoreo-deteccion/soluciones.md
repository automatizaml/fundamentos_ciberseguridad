# Soluciones razonadas

[Índice](README.md) · [Evaluación](evaluacion.md).

1. Monitor mide variables, observabilidad investiga con señales, auditoría atribuye decisiones, detección formula hipótesis. VPS único falla monitor y app juntos; canal y evidencia independiente, collector escritor sin administración.
2. Contrato cerrado, timezone UTC, identidad fuente, ID estable, decisión y trace ID; rechazo campo extra/newline. HMAC tenant+actor con clave no impresa da referencia distinta; no anonimización.
3. A corregido [09:59:59.950,10:00:00.050], B [10:00:00.030,10:00:00.130], solape impide orden seguro. Monotónico duración local, UTC cronología con incertidumbre.
4. Inode viejo sigue descriptor, nuevo path otro inode. SQLite pendientes recuperados tras reopen, ACK y duplicate/conflict separados. Cadena SHA256 con checkpoint externo independiente simulado rechaza prefijos/reescritura. No reproduce fsync/HA/WORM.
5. Nginx 504 clase5xx, 900ms total y800 upstream del fixture, no causa exacta. DB delta20 calls,1600ms, media80ms, reset marcado. Windows evento requiere provider/channel y event id.
6. Counters total/error, gauge queue depth, histogram latency y counter audit decisions. 8 rutas×5 clases×4 instancias×3 env=480, 12 buckets+sum/count=6720. EPS×bytes×86400×días: unidad GB decimal. No request ID label.
7. Rate por serie luego sum by(job,env); ratio agregado (suma malas/suma total). p95 histogram_quantile con le; absent distinto de up=0. Cero denominator y series faltantes unknown. Modelo Python no PromQL.
8. 99% bueno con objetivo99.9 burn10; exige ambas ventanas y volumen. hold60 dispara desde t60 si true continuo, None reinicia modelo. Inhibición sólo env/service, no ocultar integridad.
9. Loki labels acotados, json y error parse contabilizado; proxy autentica y asigna tenant, variable no ACL. OTel root120ms, hijos paralelos suman150, no duración. Collector y sampling no sustituyen auditoría crítica.
10. Fallos 0,60,120 con éxito200 misma identidad match revisión. Otro tenant/ventana expirada no. FIM cambio requiere ticket/baseline confiable. Sigma perfil restringido no backend, Wazuh no ejecutado, ATT&CK cobertura necesita fuente/test.
11. TP1 FP1 FN1 TN2, precision/recall .5, FPR1/3. Expected4 unique2 fresh puede true, coverage .5. 100eps/500B/30d=129.6GB raw, .4×2=103.68GB sin overhead.
12. Diseñar controles seguridad por tenant y casos, monitor independiente, dueño, criterio, retest. Gate 31 PASA_LOCAL y 32 NO_EJECUTADO. PENDIENTE. No marcar producción como segura.
