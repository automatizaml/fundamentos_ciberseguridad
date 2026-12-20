# 10. Alcance por capas: ruta, perímetro, host, traducción y bind

## Objetivos

Evaluar un contrato de exposición previamente autorizado, usar lógica triestado y preservar incertidumbre. Distinguir acceso de transporte y decisión de aplicación.

## 1. Modelo de composición

Un flujo documentado requiere que todas las condiciones relevantes permitan el comportamiento esperado. Para un caso unidireccional simplificado del aula:
ruta, filtro de perímetro, filtro host, traducción (identidad si no aplica NAT), bind de destino. L4 permite según modelo solo si todas permiten con evidencia vigente. Si cualquiera deniega, ese camino según modelo deniega; si ninguna deniega y hay dato desconocido, resultado desconocido. No inventar capa neutra sin evidencia (una traducción nula es una afirmación que debe estar justificada).

Sea e_i una condición en {P,D,?}. La conjunción de información tiene reglas:

| a | b | a AND b |
|---|---|---|
| P | P | P |
| P | ? | ? |
| ? | ? | ? |
| D | P | D |
| D | ? | D |
| D | D | D |

[capas.py](codigo/capas.py) exige cinco capas, acepta una lista parcial y trata faltantes como desconocidas. Cada dato necesita estado del enum, referencia de evidencia y vigencia. Un deny vencido no permite concluir denegación. Este esquema no calcula rutas, no simula firewall completo, no descubre caminos ni evalúa trayectorias alternativa: responde sobre el camino explícitamente documentado. En red real, hay rutas alternativas, dependencias y retorno; no declarar bloqueo universal de un destino porque un camino deniega.

## 2. Diferenciar tráfico de autorización

```mermaid
flowchart LR
 Z[Zona origen autorizada] --> R[Ruta]
 R --> P[Perímetro]
 P --> H[Política host]
 H --> T[Traducción]
 T --> B[Bind]
 B --> A[Decisión aplicación]
```

Si todas las capas de L4 permiten y la aplicación deniega, el servicio está expuesto a la zona según modelo L4 pero la operación de aplicación no está autorizada. Una respuesta 403 puede demostrar llegada a aplicación, no permiso de recurso ni ausencia de efecto. En el caso contrario, una operación que la aplicación permitiría no implica que pueda llegarle un cliente externo. Separar TLS e identidad: la negociación previa puede fallar, autenticación no es autorización. El código conserva salida l4 y aplicacion separadas; no calcula un resultado universal.

## 3. Distinciones técnicas

- Ruta: tabla/namespace/familia pertinentes, gateway, alcance y retorno. Sin ruta, filtro permisivo no crea conectividad.
- Perímetro: SG/ACL/firewall proveedor o red, zona origen y familia, cobertura.
- Host: filtrado efectivo en hook pertinente, diferenciando input y forwarding; para conntrack estado y dirección importan.
- Traducción: correspondencia entre endpoint publicado y destino interno; revisar donde se aplica política antes/después de traducción según arquitectura.
- Bind: proceso/namespace, familia/protocolo y dirección efectiva.
- Aplicación: TLS según caso, identidad, autenticación, autorización por recurso, lógica y efectos.

El orden del diagrama es conceptual; reglas de NAT y filtrado tienen orden real dependiente de arquitectura. No asumir que el host evalúa destino original o traducido sin evidencia. El laboratorio no instala reglas, NAT ni crea túneles. No se usa lógica para explorar caminos o dominios alternativos.

## 4. Ejemplo cuantitativo y evidencia

Para un servicio de aula, cinco capas con P, evidencia E1–E5 y vigentes. Resultado P. Aplicación D por política: red P, app D. Si E2 vencida, entrada ya no justifica P; L4 ?, aunque app D. Si host D vigente y perímetro desconocido, L4 D para ese camino. Si hay otros caminos fuera de cobertura, declararlos y no extrapolar.

En una organización, al evaluar políticas por zona, fija matriz esperada antes de ver resultados. Para un flujo crítico esperado denegado, si estado desconocido escalar revisión, no contarlo aprobado. Para un flujo permitido necesario, si capa deniega, podría ser incidencia/configuración; validar cambio autorizado. Si política esperada pública requiere acceso y resultado P, eso es exposición aprobada bajo condiciones, no hallazgo automático. Inventario también sirve a disponibilidad.

## 5. Contrato y control de cambio

Proponer modificación con dueño, versión, regla exacta y rollback, luego retest de flujo positivo y negativo. No usar resultados simbólicos para modificar infraestructura. Cuando falta capa, buscar evidencia documental del objeto propio en ventana acordada. No explorar un destino externo. Cada capa tiene evidencia y fecha; no sumar estados como puntaje de seguridad.

**Práctica:** [Laboratorio H](laboratorios/H-capas.md). Cambia estado y vigencia, preserva app separada. Escribe matriz con [plantilla](plantillas/03-exposicion.csv). **Fuentes:** R219–R220, R217, módulos 07–08. [Siguiente](11-proxies.md).
