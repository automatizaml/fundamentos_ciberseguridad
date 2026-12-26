# 27 · Grafo de dependencias, punto único de fallo y orden de recuperación

**Competencia:** representar relaciones de requisito para derivar vulnerabilidades sistémicas.

Un proceso depende de personas, información, servicios, infraestructuras y terceros. Un grafo dirigido tiene nodo para cada capacidad y arista de dependencia hacia la capacidad que debe estar disponible primero. El grafo puede contener condiciones AND (todas necesarias) y OR (alternativas). El laboratorio usa solo relaciones AND acíclicas y declara ese límite. Para un diseño real, una dependencia circular puede resolverse con arranque bootstrap documentado; no eliminarla de papel para que funcione el algoritmo.

~~~mermaid
flowchart TD
 N[Red y DNS] --> A[Identidad]
 N --> D[Base de datos]
 N --> O[Objetos]
 A --> P[API documental]
 D --> P
 O --> P
 P --> V[Validación flujo]
 V --> S[Servicio mínimo de firma]
~~~

¿Qué ocurre si el único gestor de identidad no puede recuperarse porque credenciales de emergencia están en el mismo gestor? Es un bloqueo circular humano/tecnológico. Debe existir procedimiento de emergencia controlado, auditado, probado, con custodia y revocación; no guardar credenciales en este repositorio.

## Orden topológico y ruta crítica

Supón red 0,5 h; identidad 1 h desde red; DB 2 h desde red; objetos 1,5 h desde red; API 0,5 h después de los tres; prueba 0,5 h después de API. Bajo disponibilidad de recursos paralelos, tiempos más tempranos:
- red termina 0,5;
- identidad 1,5, DB 2,5, objetos 2;
- API termina max(1,5,2,5,2)+0,5=3;
- validación 3,5 horas.

Ruta crítica red→DB→API→validación, 3,5 h. Acortar objetos a 0,1 h no reduce fin si DB sigue dominante; reducir DB en más de 0,5 h puede desplazar ruta crítica a objetos. El modelo no contempla tiempos de detección ni recursos limitados, a menos que se agreguen nodos y restricciones. Con un solo operador, varios pasos supuestamente paralelos pueden ser seriales; 6 h sería suma de duraciones del ejemplo. No presupongas que dos VPS implican dos operadores.

## Concentración

Cuenta servicios dependientes de cada nodo de manera transitiva; ese número es indicio de radio de impacto, no magnitud de pérdida. Asigna prioridades por BIA. Un proveedor compartido puede ser punto único de fallo para varios productos. Copias del mismo proveedor o cuenta podrían perder acceso simultáneamente.

**Práctica:** [grafo](laboratorios/L23-grafo.md). Calcula orden y ruta crítica, introduce ciclo y nodo ausente (rechazados), agrega dependencia humana. Compara tiempos paralelos y una estimación conservadora serial. Usa [dependencias](plantillas/09-dependencias.csv).
