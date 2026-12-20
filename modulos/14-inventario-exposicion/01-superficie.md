# 01. Inventario y superficie de exposición: qué estamos evaluando

## Objetivos medibles

Distinguir activo, servicio, endpoint, exposición, vulnerabilidad y riesgo; identificar qué evidencia permite afirmar disponibilidad de una interfaz para una población de usuarios. Prerrequisito: módulo 13, en particular autorización, oráculos y evidencia.

## 1. Un problema de control de gestión técnico

Una organización puede tener su presupuesto de infraestructura completo y desconocer qué ejecuta. Un VPS factura mensualmente, una imagen se reemplaza, una base administrada recibe cambios, un certificado rota, una cuenta de servicio obtiene permisos. Si solo existe una hoja con IPs, no hay correspondencia entre activo, proceso, aplicación, mantenimiento, datos y responsable. La ciberseguridad comienza por conocer estos elementos con un corte explícito.

El NIST CSF 2.0 sitúa la gestión de activos en Identify (ID.AM); CIS Controls v8.1 diferencia inventario y control de activos empresariales del inventario y control de software. Son referencias para diseñar controles, no certificaciones automáticas. El objetivo del módulo es conocer qué proteger, quién responde y cómo detectar deriva. Se usan exclusivamente fixtures propios: no se evalúa una infraestructura real ni se hace reconocimiento activo.

| Concepto | Ejemplo ficticio | Qué no demuestra |
|---|---|---|
| Activo lógico | Servicio PortalLab | cuántas máquinas lo ejecutan |
| Recurso | VM1 de cuenta LAB-A | aplicación desplegada |
| Instancia de proceso | API en build B1 | autorización de rutas |
| Socket | TCP loopback:puerto efímero | exposición pública |
| Endpoint lógico | HTTPS portal.lab.test/estado | que haya respuesta |
| Publicación | mapeo puerto host → contenedor | alcance efectivo |
| Exposición | posibilidad de acceso desde zona y condiciones | vulnerabilidad |
| Vulnerabilidad | desviación de seguridad confirmada | impacto local sin contexto |
| Riesgo | escenario, amenaza e impacto | certeza o probabilidad universal |

Un servicio puede tener varios endpoints y réplicas. TCP y UDP con el mismo número de puerto son objetos distintos. IP reutilizada puede corresponder a instancias sucesivas. Una identidad de servicio es un activo sin puerto. Almacenamiento administrado, colas o proveedores de IA generan superficie a través de IAM o contratos, aun sin listener local.

## 2. Una relación, no un atributo eterno

Representamos exposición por una tupla: (zona origen, destino lógico, familia IP, protocolo, puerto/interfaz, versión, condiciones, corte). Un servicio podría estar disponible desde una red de gestión, no desde clientes, y ser accesible por API gateway con autenticación. Separar red, aplicación e identidad.

```mermaid
flowchart LR
 B[Proceso de negocio] --> S[Servicio lógico]
 S --> A[Activo e instancia]
 A --> O[Proceso o contenedor]
 O --> L[Socket y namespace]
 L --> M[Publicación y ruta]
 M --> C[Políticas de acceso]
 C --> V[Exposición evaluada por zona]
```

El diagrama describe qué debe inventariarse, no una secuencia de acceso. El manifiesto declara puerto, proceso tal vez no abrió; puerto local existe, firewall puede bloquear; regla permite, puede faltar ruta; proxy publica, autorización de aplicación deniega. Una evidencia por plano puede faltar. También puede no aparecer en vista local porque vive en otro namespace o bajo balanceador. No inferir inexistencia.

Tres estados conservadores son suficientes para muchas decisiones: permite **en el modelo comprobado**, deniega **en las condiciones documentadas**, desconocido. El primero no prueba explotación; el segundo no significa invisibilidad desde todos los lugares; el tercero identifica evidencia faltante, no una vulnerabilidad confirmada. Toda afirmación lleva población y fecha.

## 3. Caso transversal y alcance

PortalLab ficticio documental tiene proxy, API, BD, almacenamiento y registro. VM1 representa proxy y API, VM2 BD, VM3 servicio pendiente de inventario. LAB-A y LAB-B son tenants ficticios. Se comprobará correspondencia de snapshots S1/S2 con política interna. Un cambio inesperado de intención de publicación se documenta como diferencia, y un dato de perímetro vencido impedirá concluir accesibilidad. No se conectan servicios públicos, escanean redes ni se interactúa con terceros.

Las fuentes autorizadas incluyen inventario administrativo, manifiestos, historial de cambios, plano de control documentado y observaciones acotadas del propio fixture. La salida de una herramienta de descubrimiento no es autoridad ni prueba completa. Una organización que disponga de datos de inventario obtenidos conforme RoE los debe reconciliar; no se enseñan sondeos de terceros. El módulo 15 profundizará en vulnerabilidades y aplicabilidad, no se comprueba explotabilidad aquí.

**Consolidación:** redacta tres afirmaciones separadas sobre configuración declarada, socket observado y política de acceso; indica evidencia faltante para concluir exposición. **Fuentes:** R206–R208 y R192/R193. [Siguiente](02-identidad.md).
