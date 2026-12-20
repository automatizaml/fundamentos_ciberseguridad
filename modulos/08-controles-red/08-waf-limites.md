# 8.8 — WAF, controles de capa 7 y limitación de recursos

[Índice](README.md) · [Anterior](07-proxies.md) · [Siguiente](09-segmentacion-contenedores.md)

**Objetivos:** distinguir WAF, reverse proxy, firewall y autorización de aplicación; calcular token bucket, entender límites por cliente/tenant y capacidad.

Un firewall L3/L4 filtra flujo por metadata; un WAF inspecciona solicitudes/respuestas HTTP en el tramo en que puede ver contenido. Puede implementar reglas generales de detección, restricciones de tamaño, métodos, estructura, firmas, puntuaciones de anomalía o reglas específicas de aplicación. Un WAF no garantiza ausencia de inyecciones, fallos de autorización de objeto, fraude ni vulnerabilidades lógicas. Debe funcionar con una aplicación diseñada segura, validación de esquemas, parametrización de SQL, autorización por recurso y actualizaciones. No se enseñan técnicas de evasión ni se generan tráfico de ataque.

En TLS passthrough, un dispositivo que no termina/descifra TLS no conoce semántica HTTP del payload. La visibilidad depende del punto de aplicación, configuración y privacidad. Si la app recibe rutas de múltiples gateways, verificar que no hay un camino alternativo autorizado involuntariamente sin el control previsto. La misma política debe examinar familias, interfaces y endpoints de administración. Reglas pueden tener false positives (solicitud legítima bloqueada) y false negatives (problema no detectado); ajustar con muestras sintéticas, evidencia y propietario, no desactivar todo por un caso legítimo.

## Seguridad de recursos

Una petición HTTP de pocos bytes puede desencadenar trabajo caro: lectura de archivos, OCR, vectorización, generación IA, consultas a DB o firma. Controlar bytes, concurrencia, tiempo, tasa, cuota por tenant y costo de operación; 100 requests baratos no equivalen a 100 caros. Los límites deben proteger disponibilidad y equidad, no castigar a clientes compartiendo CGNAT. Si se usa la IP desde un proxy, confiar solo en metadata de borde validada. No usar IP como identidad legal/persona y no loguear contenidos.

**Token bucket**: capacidad B, tasa r unidades por segundo, tokens iniciales B. Para intervalo Δt, tokens nuevos = min(B, tokens previos + r·Δt). Un pedido con costo c se admite si tokens≥c y se resta c; de lo contrario se deniega sin consumir. Frente a una ventana fija, permite ráfaga limitada y reposición gradual. Leaky bucket y algoritmos de ventana deslizante tienen diferentes propiedades. Cada implementación aplica política y reloj propios; no asumir que limit_req de Nginx sea exactamente nuestro token bucket.

| t | Acción (B=3, r=1) | Tokens antes→después | Resultado |
|---:|---|---|---|
| 0 | pedido costo 1 | 3→2 | permite |
| 0 | costo 1 | 2→1 | permite |
| 0 | costo 1 | 1→0 | permite |
| 0 | costo 1 | 0→0 | deniega |
| 2 | costo 2 | 2→0 | permite |

Si el costo es 5 y capacidad 3, contrato inválido, no esperar indefinidamente. Un token bucket distribuido requiere sincronización/atomicidad del estado y política ante fallos; múltiples instancias independientes pueden multiplicar cuota efectiva. Las solicitudes denegadas no renuevan credenciales. Reintentos deben tener backoff y contrato de idempotencia; un 429 puede incluir Retry-After según RFC y semántica implementada. 503 puede indicar sobrecarga global; separar decisión por usuario y saturación de servicio.

[limite.py](codigo/limite.py) usa tiempo entero, tabla in-memory, clave acotada, expiración de clave inactiva posterior a tiempo de rellenar B, y máximo de claves. Si la tabla está llena, deniega nueva clave sin expulsar activas. Denegación puede refrescar último instante de esa clave: una clave activa puede ocupar un slot, limitación deliberada. No es thread-safe ni distribuido; no representa producción. Con reloj simulado validamos frontera, retorno, costo, saturación y retención sin enviar peticiones. Delimitar cardinalidad por identidad autenticada, no cadena arbitraria de usuario, y no persistir secretos.

## Diseño de prueba

En SAD, establecer contrato para subir documentos (tamaño y tipo permitidos, validar antivirus según riesgo, cuota, timeout y límites de concurrencia), lectura y firma (autorización y costo separados), ruta admin (identidad/mfa y posture). Elegir tres solicitudes legítimas sintéticas y tres negativas controladas. El WAF podría bloquear estructura inválida, no una lectura autorizada incorrectamente por ID de otro tenant. Escuchar eventos de denegación, probar false positive de tipo permitido en un fixture, tratar datos personales con minimización. En este módulo no se envía carga ni prueba WAF real.

**Práctica:** [08-H](laboratorios/08H-limite.md). **Fuentes:** R106, R109, R96, R69.
