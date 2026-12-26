# 8 talleres integradores

[Índice](../README.md). Todos sobre datos sintéticos; la parte Python es reproducible y probada por regresión. La parte nativa sólo plan de aula; no iniciar ninguna actividad real, no instalar en VPS de cliente, no usar captura, respuesta activa, red ni credenciales fuera de sandbox propio.

## 1. Construir contrato de auditoría (Firmatraza)

Mapear cinco etapas del flujo de firma. Crear versión de esquema, identidad de sensor vinculada, dos tenants a/b, motivo categórico, UTC y received. No incluir RUT/OTP/documento. Ejecutar eventos/ingesta/almacen. Casos: mismo ID y hash, mismo ID con otro hash, tenant declarado incompatible, JSON mal formado, allowed. Entregar diagrama, reconciliación, prueba de alcance y dos alternativas para un DENIED. Criterio: cinco nuevos/duplicados/conflictos/rechazos explicados, no forzar alerta para denied legítimo.

## 2. Dimensionar y simular outage

Estimar EPS, bytes, retención y factor en tres escenarios. Modelar buffer de 5, servicio2 y llegada9, después recuperación. Simular indisponibilidad del indexer de papel (no parar servicio real), calcular cuándo se llena buffer y cuándo se drena. Ejecutar cola, capacidad, tiempo, replay. Entregar tabla de backlog/lost/processed, lag y cálculo GB. Criterio: conservación exacta, unknown ante huecos y presupuesto con sensibilidad al doble EPS.

## 3. Wazuh en VM de aula (pendiente nativo)

Seguir guía J: matriz red privada, versiones y aprovisionamiento autorizado; agente descartable, JSON decoder, logtest 100260/100261 y control. FIM sólo carpeta propia. Revisar logs de canario y alerta indexada, negativo allowed. En ausencia motor ejecutar decodificador/reglas/ventanas/fim/salud y marcar nativo no ejecutado. Entregar fase1/2/3 de motor si disponible, o salida modelo con limitación, config hash y restore plan. Criterio: no declarar resultado de motor desde XML.

## 4. Suricata offline y EVE (pendiente nativo)

Seguir guía K. Generar dos datagramas en archivo nuevo, hash y disector offline opcional. Ejecutar parser, firma y EVE sobre fixture. Si motor disponible en sandbox, -T y -r con -S regla propia; verificar una alerta SID1000260, negativo de control, flow_id y stats. Entregar versión, regla/config hash, artefactos de aula, resultado del motor o NO_EJECUTADO explícito. Criterio: no enviar paquetes ni capturar tráfico; demostrar condición negativa, no sólo ausencia de evento.

## 5. Integración y correlación multifuente

EVE alerta de marcador (sintética o replay aula) se pasa a logtest local si disponible; 100262 esperado, flow negativo. Relacionar host y red con binding a/net/IP→asset, ventana5, repetir con tenant b y ventana4. Ejecutar correlacion/flujo/eve/alertas. Entregar expediente con evidencia, hipótesis alternativas y limitaciones TLS/NAT. Criterio: no relación b, no causalidad automática, versionar ambas reglas.

## 6. Índice, permisos, salud y retención (pendiente nativo)

Seguir guía L en cluster descartable (o sólo SQLite). Mapping strict, reproducir documento a/b, error de campo extra, query-denied, roles lectura a/b y writer-a. Revisar agregaciones, rango temporal y max(received) vs inventario, no confundir dashboard tenant con DLS. Ejecutar mapping/acceso/snapshot/retencion. Entregar matriz de pruebas, policy hold y plan restore. Criterio: cualquier fuga tenant es crítica, gate pendiente si falta rol real.

## 7. Operador SOC y actualización de reglas

Medir TP/FP/FN/TN y unknown, agrupar alertas, calcular impacto de threshold y de pérdida de sensor. Diseñar diff de rev1 a rev2 de marcador con positivo y negativo; gate release exige aprobación/rollback. Modelo ips.proposal revisa fail policy sólo tabletop. Entregar acta go/no-go, cobertura, dueño y riesgo de interrupción. Criterio: no activar IPS, no suprimir señal por volumen sin justificar.

## 8. Proyecto de adopción AutomatizaML

Unir Firmatraza, Deepquery, Odoo y VPS en mapa ficticio con fuentes, datos excluidos, identidad, permisos, tamaños y tiempos. Ejecutar integrador, gate, comparar resultados y completar plantillas. Proponer piloto sin clientes, luego pruebas de plataforma y continuidad. Entregar informe de arquitectura, presupuesto supuestos, tres escenarios de alerta, manejo de datos y responsabilidades. Criterio: separar PASA_LOCAL de NO_EJECUTADO, no homologar el curso con despliegue listo.
