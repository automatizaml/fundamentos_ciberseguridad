# 05. Del riesgo al objeto de prueba: activos, flujos y fronteras

## Objetivos

Delimitar un objeto de evaluación, mapear flujos de información y dependencias, elegir controles medibles por frontera. El inventario activo y exposición se profundizarán en el módulo 14.

## 1. Inventario no es lista de direcciones

Un activo tiene identidad de negocio, dueño, ambiente, versión, datos, servicios dependientes, criticidad, ciclo de vida y fuente de verdad. Un host puede ejecutar varias aplicaciones; una aplicación puede distribuirse en múltiples hosts y servicios; un tenant es una frontera lógica incluso con base compartida. El inventario acordado debe describir el objeto inequívocamente.

PortalLab ficticio:

| ID | Objeto | Zona | Datos | Dependencias | Objetivo |
|---|---|---|---|---|---|
| A1 | portal-lab / B1 | aplicación | expedientes sintéticos | A2, A3 | autorización y caché |
| A2 | SQLite en memoria | datos | LAB-A y LAB-B | proceso de prueba | aislamiento |
| A3 | registro de aula | observación | metadatos sintéticos | reloj fixture | trazabilidad |
| X1 | correo externo hipotético | tercero | no evaluados | contrato | excluido |
| X2 | producción hipotética | fuera de alcance | no evaluados | terceros | excluido |

Ningún ejemplo describe una plataforma real. Los IDs no apuntan a host o servicio público. La aplicación puede ser evaluada solo en su fixture, aunque conceptualmente exista un proveedor de correo. Se deja constancia de qué dependencias afectan la inferencia.

## 2. Modelar flujo normal

```mermaid
flowchart LR
 U[Identidad ficticia] -->|petición autorizada| P[PortalLab]
 subgraph A[Zona de aplicación]
 P
 end
 subgraph D[Zona de datos]
 S[SQLite fixture]
 end
 P -->|consulta con tenant derivado| S
 S -->|resultado sintético| P
 P -->|evento mínimo del caso| L[Registro de aula]
```

Para cada flujo: datos, origen, destino, operación permitida, identidad, transporte, control de acceso, integridad, confidencialidad y registro si aplica. La frontera no es solo una red: hay límites entre componentes, roles, procesos, claves y tenants. Un usuario con permiso de lectura no posee automáticamente permiso de edición o exportación. Una aplicación que acepta un recurso por ID debe determinar el tenant desde identidad confiable y verificar pertenencia del recurso y operación. En un sistema productivo no se debe confiar en un encabezado cliente que afirme pertenencia; el laboratorio HTTP usa roles ficticios únicamente.

## 3. Modelo de amenazas como generador de requisitos

Para identificar riesgos describimos propiedades que podrían fallar: identidad mal atribuida, integridad de estado, acción no registrada, pérdida de confidencialidad, indisponibilidad, privilegio excesivo. Una taxonomía como STRIDE puede organizar esas preguntas, pero no se convierte en receta ofensiva. Nos interesa el control que preserva la propiedad y una comprobación mínima.

- Identidad: ¿cómo liga la decisión al sujeto autenticado?
- Integridad: ¿la operación afecta exclusivamente versión y recurso autorizados?
- No repudio y trazabilidad: ¿se distingue identidad, acción, consentimiento y sello?
- Confidencialidad: ¿se separan datos por tenant y se evita caché inapropiada?
- Disponibilidad: ¿los límites protegen el proceso? En esta unidad se modelan presupuestos, no se hacen pruebas de carga.
- Privilegio: ¿el rol pertenece a la empresa y autoriza la operación específica?

En [amenazas.py](codigo/amenazas.py) se examina una lista de flujos sin conexiones. En el perfil de aula se exige registro y autorización al cruzar zonas, e integridad/confidencialidad para datos reservados. Una lista de controles declarados no demuestra implementación. El conjunto faltante es un resultado de revisión documental de ese perfil, no vulnerabilidad de red confirmada. La regla presente o ausente es observable y reproducible.

## 4. Priorización de cobertura

Clasificar por impacto de proceso y datos, exposición acordada, dependencia y confianza. Un control de autenticación compartido puede tener alcance transversal aunque el fixture examine un único componente. Se distingue población (todos los controles/activos elegibles) de muestra seleccionada. Es útil agrupar por estrato: interfaces que procesan datos reservados, administrativas, servicios internos y públicos. El presupuesto se asigna previamente; no se amplía porque se vea una señal de otras zonas.

Ejemplo: en una aplicación documental se prioriza aislamiento por tenant y conservación de evidencia sobre estética de errores. El criterio no implica que los demás controles estén satisfechos: aparecen como pendientes o no incluidos con justificación. Una matriz puede ponderar 3 al control de aislamiento, 2 al de integridad y 1 al de cabeceras. Las ponderaciones son decisiones de planificación, no puntuaciones de riesgo ni CVSS.

## 5. Diferencia entre mapa lógico y estado real

Los diagramas son modelos y pueden estar desactualizados. Contrastamos con configuración de fixtures y comportamiento. No convertir diagramas en comandos de descubrimiento. Si una conexión no está dibujada, investigar mediante documentación y entrevista dentro del alcance. Si está fuera, la limitación se registra. Una respuesta de un componente no prueba cómo se enruta tráfico por redes externas al fixture.

**Práctica:** [Laboratorio C](laboratorios/C-amenazas.md). Agrega un flujo simbólico de registro, marca clase de datos, especifica controles. Elimina un control de lista y describe una prueba del requisito, sin hacer conexión. Identifica qué datos no necesitas recolectar.

**Referencias:** R192–R195, R199. [Siguiente](06-diseno-pruebas.md).
