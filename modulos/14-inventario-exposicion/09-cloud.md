# 09. VPS y cloud: inventario del plano de control y políticas perimetrales

## Objetivos

Registrar recursos, redes, rutas y reglas en modelo cloud, separar política stateful de ACL stateless, conservar cobertura por cuenta/región y distinguir intención de acceso de conectividad. No se consulta proveedor.

## 1. Responsabilidad y fuentes

En VPS, el proveedor controla parte de infraestructura física/virtual y algunas capas de red; el cliente configura SO, aplicación, claves, reglas y datos según contrato. Cloud administrado añade servicios con objetos no visibles como procesos host. Responsabilidad compartida no significa que todo lo no visible esté protegido. La evidencia del plano de control se obtiene de consola/API autorizada y exportación de metadatos mínimos; en curso es fixture, no hay credenciales ni llamadas cloud.

Inventario por cuenta/proyecto/región:
- Recurso ID, tipo, ambiente, dueño, ciclo y servicio relacionado.
- VPC/red, subred, interfaces y familias, dirección privada/pública asignada y ruta prevista.
- Balanceadores/gateways, reglas de red y grupo asociado, versiones.
- Volumen, snapshots, backup, destino y retención (no contenido).
- Roles de servicio, identidades y permisos; referencia a custodia de secreto.
- Dependencias excluidas y estado de cobertura.

Una región no consultada es desconocida. Un recurso migrado puede cambiar ID, red y políticas. Una IP pública no garantiza acceso (ruta y reglas), una IP privada puede ser accesible internamente o por servicio intermediario. No confundir dirección pública asignada y servicio intencionalmente público. Resolver la discrepancia a través de evidencia autorizada.

## 2. Caso conceptual AWS VPC

Se usa AWS como ejemplo documentado de semántica, no proveedor requerido. Security groups (SG) se asocian a recursos/interfaces, definen permisos de tráfico por protocolo/puerto/origen o destino. Son stateful: tráfico de respuesta de una conexión permitida se maneja según seguimiento, no exige regla simétrica como si fuera un flujo nuevo. En varios SG asociados, las reglas de permiso se combinan; no son lista ordenada deny/allow. NACL actúa a nivel de subred (stateless en el modelo de proveedor), contiene reglas allow/deny con orden y controla direcciones de tráfico; la respuesta requiere su tratamiento explícito. No generalizar a todos los proveedores; hay casos particulares de seguimiento, recursos y tráfico que no se filtra. La guía oficial contiene excepciones.

Modelo [cloud.py](codigo/cloud.py): solo zonas simbólicas publica-sim, gestión, app, datos; reglas con rango inclusivo de puertos y protocolo. SG unión de permisos, ausencia deniega si snapshot completo, de lo contrario desconocido. ACL orden ascendente, primera coincidencia; snapshot incompleto no permite inferir porque podría faltar una regla anterior. No modela respuestas, direcciones IP, connection tracking, referencias a SG ni reglas reales.

| Caso simulado | SG | ACL | Conclusión limitada |
|---|---|---|---|
| gestión → administración | permite | permite | ambas políticas de entrada permiten; falta retorno/ruta/host |
| público-sim → administración | deniega | permite | denegación en SG vigente |
| app → backend | sin foto | permite | desconocido |
| regla posterior permite, anterior deniega | n/a | deniega | precedencia ACL en ese modelo |

En snapshot parcial, una regla positiva observada de SG puede permitir en el modelo si pertenece a grupo aplicable y reglas solo allow; no demuestra conjunto completo de exposición. En ACL incompleta no sabemos precedencia. Una auditoría real debe comprobar asociación, dirección, familia y retorno. Los datos de esta práctica son simbólicos.

## 3. Planificación de una matriz perimetral

Antes de levantar un SaaS, define contratos por zona: cliente accede a proxy público aprobado, app accede a BD por red de datos, operación usa canal de gestión, procesos de backup a almacén asignado. No hay necesidad de publicar backend directo para que proxy lo use. Es un diseño conceptual; no crear redes, rutas ni reglas. Documentar excepciones justificadas y caducidad, no aceptar "temporal" sin plazo y responsable.

En VPS con firewall de proveedor y host, revisar ambas capas e IPv6. Redes overlay, túneles y VPN cambian población de orígenes; «privada» no equivale «solo un servicio». Las rutas pueden depender de tabla y política; ver módulo 07. Incluir plano de identidad y red de gestión, no solo tráfico web.

## 4. Costo y continuidad

Vincular recursos con servicio y dueño facilita saber qué se debe respaldar y qué gasto está justificado. Inventario de volúmenes y backups no prueba recuperación; test de restauración en módulo 27/30. No exponer snapshot ID o cuenta real en repositorio público. Un recurso sin etiqueta dueño se asigna a revisión, no se destruye. Antes de retirar IP o VM, identificar consumidores y proteger rollback. Conservar evidencia de retiro.

**Práctica:** [Laboratorio I](laboratorios/I-cloud.md). Compara SG allow, ausencia con cobertura parcial, ACL con prioridad y consulta por zona. **Fuentes:** R219–R220, R206. [Siguiente](10-capas.md).
