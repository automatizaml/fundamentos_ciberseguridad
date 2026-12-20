# 02. CMDB, identidad estable y ciclo de vida de activos

## Objetivos

Diseñar claves consistentes, diferenciar inventario lógico y físico, evitar fusionar objetos por IP o nombre y aplicar estados de ciclo de vida.

## 1. Identidad, observación y etiqueta

Una CMDB (Configuration Management Database) guarda elementos de configuración y relaciones. Puede comenzar con esquema versionado, pero necesita identidad, integridad referencial, propietarios y actualización. Un recurso cloud se suele identificar por ámbito de proveedor, cuenta/proyecto, región y resource ID. En local se usa identificador asignado persistente. Al recrear instancia se genera otra identidad aunque mantenga nombre/IP. Mantener relación reemplaza/a, no sobrescribir historia.

[identidad.py](codigo/identidad.py) representa clave (proveedor, cuenta, región, recurso) y valida parámetros no vacíos. Dos claves iguales causan error antes de reconciliar. Nombre e IP son atributos, no clave. En el ejemplo A y B tienen resource VM1, nombre api y misma IP de documentación, pero cuentas distintas; se mantienen dos activos y una posible coincidencia. Redes aisladas reutilizan direcciones por VPC y namespace: una posible coincidencia no prueba conflicto de red. El criterio simplificado agrupa por ambiente; un diseño real incluye VRF, cuenta y red para saber si pertenecen al mismo dominio de enrutamiento.

## 2. Modelo relacional mínimo

| Entidad | Clave | Campos esenciales |
|---|---|---|
| Servicio | servicio_id | proceso, criticidad, dueño y datos |
| Activo | asset_id + origen único | ambiente, dueño técnico, ciclo |
| Despliegue | deploy_id | servicio, instancia, build/digest, fecha |
| Interfaz | interface_id | asset, namespace, red, direcciones, vigencia |
| Endpoint | endpoint_id | servicio, namespace, protocolo, bind/puerto |
| Observación | evidence_id | objeto, campo, valor, fuente, hora |
| Relación | relation_id | consumidor/proveedor, tipo, alcance |
| Excepción | exception_id | objeto/control, aprobación, vencimiento |
| Evaluación | eval_id | alcance, revisión, fecha, método |

Activos y servicios pueden ser muchos-a-muchos: VM1 aloja API y proxy; API puede estar replicada. No copiar criticidad del servicio a todo activo sin contextualizar: un servicio esencial puede depender de recursos con redundancia. El inventario documenta dependencia; continuidad requiere RTO/RPO y pruebas.

En esquema relacional, claves únicas del origen, claves foráneas y snapshots con historia. Evitar guardar contraseñas, archivos de entorno completos o secretos en CMDB. Registrar referencia del secreto, custodio y política, no valor.

## 3. Ciclo de vida

```mermaid
stateDiagram-v2
 [*] --> Propuesto
 Propuesto --> Autorizado: dueño y finalidad
 Autorizado --> Activo: evidencia inicial
 Activo --> Activo: nueva observación
 Activo --> EnRetiro: cambio aprobado
 EnRetiro --> Retirado: evidencia de cierre
 Retirado --> [*]
```

Un recurso observado sin aprobación se marca para revisión; no eliminar automáticamente, puede ser crítico. Un registro no observado puede ser agente caído, región no consultada, permiso insuficiente o retiro real; no marcar retirado sin evidencia. Un registro retirado conserva fecha/causa conforme política. Un nuevo activo con IP anterior no hereda autorización.

Ejemplo: VM1 rota a VM4, nombre servicio api permanece. Registrar relación de continuidad, VM1 en retiro, VM4 desplegada B2. No copiar como válido informe de VM1 aunque misma IP. La autorización de evaluación se revisa al cambiar identidad del objeto.

## 4. Gobernanza y ámbito

Dueño de negocio clasifica datos y criticidad, dueño técnico confirma versión/configuración, seguridad define controles, operaciones actualiza altas/bajas, revisor controla calidad. En pyme una persona puede acumular roles; no fingir independencia. Alta de VPS, migración, renovación de certificado, despliegue, nuevo tenant, integración/retiro: cada cambio afecta inventario.

Un escaneo de IP no identifica dueño, finalidad ni autorización y no es inventario completo. Las fuentes de verdad son inventario administrativo, manifiestos, registros de cambios, observaciones autorizadas. Los IDs de aula no identifican infraestructura real. No se accede al plano de control real.

**Práctica:** [Laboratorio A](laboratorios/A-identidad.md). Cambia alias sin cambiar clave, distingue cuentas, prueba duplicación. Completa plantilla [inventario](plantillas/01-inventario.csv). **Fuentes:** R206–R208. [Siguiente](03-observaciones.md).
