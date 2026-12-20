# 8.1 — Principios de control de tráfico y defensa en profundidad

[Índice](README.md) · [Siguiente](02-firewall-reglas.md)

**Objetivos:** distinguir controles de red, transporte y aplicación; expresar una política con flujos, responsables y evidencia; separar una decisión de firewall de la seguridad del recurso.

En el módulo 07 resolvíamos por dónde viaja un paquete; aquí preguntamos si debería pasar, quién toma la decisión y cómo demostrar que también fracasan los intentos no permitidos. Una ruta válida no obliga a permitir tráfico. Una ruta inexistente tampoco constituye una política documentada: si mañana se instala una ruta, puede cambiar la exposición.

## Capas de control

| Control | Observa/decide | No demuestra |
|---|---|---|
| ACL stateless | Campos IP, protocolo, puerto, dirección de paso | Pertenencia a sesión legítima |
| Firewall stateful | Campos y estado de conexión/flujo | Permiso del usuario sobre un documento |
| Firewall host | Tráfico visible en contexto kernel/proceso | Cobertura del proveedor o contenedor |
| Firewall perimetral/cloud | Flujos de interfaz/subred/servicio virtual | Control lateral local al host |
| Reverse proxy | Host, URI, método, TLS terminado, backend | Autorización de objeto si la app no valida |
| WAF | Patrones y restricciones HTTP | Seguridad de toda la lógica de negocio |
| VPN | Túnel y pares autenticados | Autorización a todos los servicios de red |
| ZTNA | Acceso a recurso por identidad/contexto | Ausencia de fallos del recurso |
| IDS/IPS | Señales, detección o bloqueo | Ausencia de incidentes |

La palabra firewall abarca mecanismos muy diferentes. Un appliance de nueva generación puede incorporar inspección, identidad y protección de aplicaciones; su efectividad depende de funciones activadas, visibilidad del contenido y configuración. Existencia de una capacidad no prueba que esté aplicada. IDS/IPS se profundizarán en módulo 26.

## Arquitectura de referencia SAD

El caso Servicios y Archivo Digital es ficticio; direcciones privadas o de documentación, no servidores reales.

```mermaid
flowchart LR
 C[Cliente] -->|HTTPS 443| E[Firewall perimetral]
 E --> P[Proxy de ingreso]
 P -->|API TLS 8443| A[Aplicación]
 A -->|PostgreSQL TLS 5432| D[(Datos)]
 G[Canal de gestión] -->|Administración autorizada| A
 B[Backup] -->|Flujo específico| D
 I[Motor de política] -. decisión .-> A
```

Cada flecha expresa un flujo requerido, no configuración. Identificar origen, destino, protocolo, puerto, familia, dirección, propietario, motivo, vigencia, retorno, protección criptográfica cuando proceda y pruebas positiva/negativa.

| Zona | Red ficticia | Activo |
|---|---|---|
| Ingreso | 10.8.1.0/24 | Proxy |
| App | 10.8.2.0/24 | API |
| Datos | 10.8.3.0/24 | PostgreSQL |
| Gestión | 10.8.4.0/24 | Administración |
| Respaldo | 10.8.5.0/24 | Copias, recuperación |

También documentar IPv6, interfaces virtuales y salidas acotadas (DNS, sincronización, actualizaciones, correo transaccional). No omitir egress por simplificar el dibujo. Un origen de subred no expresa la identidad de cada workload. Limitar por credencial y permisos de DB reduce confianza implícita. Las redes de respaldo y gestión no se obtienen automáticamente por estar dentro de VPN.

## Denegar por defecto

La política de mínimo privilegio parte de requisitos de negocio. La ausencia de autorización implica denegar. Una excepción temporal requiere vencimiento, responsable y prueba de retirada. Una regla amplia any→any permitida por comodidad puede anular reglas posteriores específicas. El riesgo incluye disponibilidad: bloquear PMTUD, renovación de identidad o backup puede causar interrupción.

Drop suele descartar silenciosamente; reject genera respuesta adecuada al contexto (p. ej. ICMP o reset TCP). El silencio puede asociarse a timeout, pero también hay múltiples causas. Rechazo explícito puede ayudar a diagnóstico y altera lo que se observa desde fuera. No elegir por una supuesta invisibilidad, sino por política. Una ACL stateless puede necesitar retorno expreso; un firewall stateful reconoce flujo. Los módulos siguientes explican esos mecanismos.

A nivel de gobierno, distinguir política documentada, configuración instalada y evidencia de flujo. Una regla declarada puede no aplicar en el contexto real. Los cambios requieren snapshot o copia de configuración, consola fuera de banda, autorización, ventana, prueba y recuperación. No se aprende editando a ciegas el firewall de producción al que se está conectado por SSH.

## Evaluación de controles

| Esperado | Observado | Interpretación |
|---|---|---|
| Permitido | Permitido | Evidencia positiva; falta probar TLS, identidad y efecto |
| Denegado | Denegado | Evidencia negativa, identificar punto donde ocurrió |
| Permitido | Denegado | Regresión de disponibilidad; no abrir todo como remedio |
| Denegado | Permitido | Exposición imprevista; registrar y corregir |

No bastan tablas: conocer camino, NAT, interfaz, familia, backend, prioridad, estado y listener. Un timeout no demuestra firewall y una conexión no demuestra autorización. Los laboratorios usan modelos propios offline salvo HTTP loopback explícito; no prueban un VPS.

**Consolidación:** define tres flujos SAD con su justificación, dos negativos y el punto de aplicación. Explica por qué una sesión administrativa válida no debería permitir leer indiscriminadamente documentos. **Fuentes:** R95, R96, R90.
