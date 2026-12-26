# Plan de adopción de seguridad para VPS de AutomatizaML

[Índice](../README.md). Diseño propuesto, no evaluación ni cambio de tus VPS ni de Firmatraza, Deepquery u Odoo. Recursos, número de servidores y EPS son **escenarios hipotéticos**, no inventario del usuario.

## A. Qué centralizar y qué no

| Fuente | Señal útil | Lo que no debe ir al SIEM | Justificación |
|---|---|---|---|
| Firmatraza (API) | evento autorización/decisión, referencia flujo y policy_version | RUT, OTP, magic link, PDF, cookies, IP sin necesidad | SIEM no reemplaza evidencia jurídica/documental |
| Nginx | request_id validado, status, método/ruta categórica, latencia | query string, cabecera auth, cuerpo | correlación proxy-app, no identidad por IP |
| Deepquery | recuperación, acción de herramienta, autorización, namespace opaco y versión | prompt, chunks, embedding, respuesta | evitar índice paralelo de documentos |
| Odoo | cambio rol/grupo, operación administrativa, estado backup | nómina, salarios, empleado, valores SQL | preservar confidencialidad multiempresa |
| Linux | canario agente, servicio, cambios config autorizada | logs personales completos, secretos, .env | salud e integridad sin volcar datos |
| Suricata | firma, flow metadata mínima, stats | payload/PCAP real, extracción ficheros | detección red no es auditoría negocio |

Separar log de auditoría de debug; propietario de aplicación decide texto permitido. Generar tenant/sensor de contexto autenticado, event_id estable, epoch/versión, timestamp UTC, received en colector, payload hash redacción. No usar SIEM para identificar documento sin expediente protegido. No exponer índice al usuario SaaS. Alertas y casos separados, persistir reference_id con control de acceso.

## B. Diseño de tres escenarios

**Fase inicial:** laboratorio en máquina propia capaz de correr VM(s) o VPS descartable con entorno privado. Nodo central de prueba (4 vCPU, 8 GiB como referencia inicial Quickstart 4.14, revisar versión efectiva), un agente de aula, motor Suricata offline en VM propia sin captura. No usar datos cliente. Un solo nodo, no alta disponibilidad.

**Piloto interno:** VPS seguridad independiente, agentes de staging de tres servicios en redes privadas o VPN con ACL; acceso admin vía identidad nominal y validación TLS. Pérdida de instancia security no corta ruta aplicación. Política de egress por destino; si Tailscale se usa, no abrir tráfico por toda tailnet, evaluar ACL/identidad y disponibilidad. No modificar tu Tailscale durante este curso. No introducir Suricata inline: empezar con visibilidad de metadata autorizada.

**Escalado:** separar procesos/nodos si CPU, heap, disco o disponibilidad lo justifican. Replicar índice en otro nodo/fallo independiente, según quorum y compatibilidad, backup en destino independiente; no asumir HA por tener dos VMs (e.g. dependencias DNS, CA, red, almacenamiento). Registrar RPO/RTO, ensayar restore, pérdida agente y ausencia de sensor. Para datos clientes potencialmente separados, evaluar índices/cluster por ámbito y DLS, equipo de operación, obligaciones de residencia.

## C. Cuánto puede costar en recursos (no cotización)

| Escenario | EPS × bytes | Días | Factor índice | Réplicas | Reserva | Raw GB | Capacidad GB estimada |
|---|---|---:|---:|---:|---:|---:|---:|
| aula | 2 × 800 | 7 | 1,2 | 0 | 20% | 0,97 | 1,45 |
| piloto | 10 × 800 | 14 | 1,2 | 0 | 25% | 9,68 | 15,48 |
| mayor telemetría | 50 × 1000 | 30 | 1,2 | 1 | 20% | 129,60 | 388,80 |

Cálculo decimal, no incluye OS/JVM, queues, merge temporal, backups, evidencia, snapshot. Aún necesita RAM según plataforma y carga. El factor medido puede ser < o >1,2. Ejercicio: cambia EVE de 0 a 200 EPS en el modelo; identifica por qué capturar flows sin filtro puede superar costo de alertas. La factura depende de proveedor/región y tráfico, no se estimó ni cotizó. Este es criterio de sizing, no recomendación de compra.

## D. Hoja de ruta de seis semanas, no calendario asumido

| Etapa | Objetivo | Evidencia de paso | Stop |
|---|---|---|---|
| 1 | inventario, riesgo, preguntas, fuentes y contrato | matriz de 5 hipótesis + datos excluidos + presupuesto | no hay dueño de fuente |
| 2 | Wazuh de aula, agente ficticio y canario JSONL | decoder + regla + índice + positivo/negativo | credenciales/listener público, logs de cliente |
| 3 | índice de aula, acceso y salud | query, negativo b, lag/drop, retención | rol sobreexpuesto o disco fuera de presupuesto |
| 4 | Suricata offline e integración | PCAP propio y SID local, Wazuh candidato | falla version/config o pérdida sin medir |
| 5 | piloto autorizado de un servicio en staging | EPS, bytes, CPU, lag, cobertura, backup/restore | desconocidos críticos, afectación app |
| 6 | revisión de go/no-go y expansión gradual | acta, gate, revisión de riesgos y límites | fallas de tenant, evidencia o RTO |

Cada etapa tiene owner, ventana, rollback, checkpoint, revisión independiente. Si una falla del agente impide negocio, separarlo; si plataforma bloquea ingestión, registrar hueco de evidencia. No instalar automáticamente sensores en servidores. No pasar a inline IPS sin ciclo independiente de evaluación y autorización. No considerar fase cerrada sólo por dashboard verde.

## E. Alertas iniciales y operación diaria

Cinco reglas realistas con condiciones y límites: (1) fuente esperada sin heartbeat + última canaria (visibilidad, no incidente); (2) denegaciones de auditoría por tenant/actor y ventana (posible abuso/bug recurrente); (3) change de permiso sin ticket de cambio correlacionado (revisión de autenticidad, no ejecución); (4) backup sin evidencia de restore dentro de objetivo (continuidad); (5) FIM de config crítica fuera de ventana (investigar despliegue). Regla EVE marcador aula verifica pipeline, no sustituye estos criterios. Cada detección tiene positivo/negativo, data source, owner, revisión.

Rutina operativa: inicio turno revisar fuentes, indexer y lag; atender casos por impacto/confianza; registrar hipótesis y decisión; revisar falsos positivos con evidencia; cambio de regla en control versionado; fin turno entregar pendientes, edades y zonas ciegas. Semanal: capacidad, permisos, retención y cambios; mensual: restore de aula y prueba canario, revisar riesgos. Sin operación 24/7 no prometer SLA 24/7. Centralizar alertas útiles, no todos los logs. Gate sigue pendiente hasta plataforma y alcance operativo.
