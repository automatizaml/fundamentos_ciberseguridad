# 16. Línea base, deriva, excepciones y retest

## Objetivos

Comparar snapshots con identidad estable y cobertura explícita, separar cambio observado de ausencia de dato, gestionar excepciones con caducidad y proponer retest. No modificar activos productivos ni reglas.

## 1. Tres versiones distintas

Baseline aprobado: especificación de estado deseado por objeto/perfil y política. Snapshot observado: instancia de evidencia en fecha, método, cobertura y revisión. Corrección declarada: cambio registrado por responsable, aún no verificado. Diferenciar drift entre snapshots S1/S2 (cambio temporal observado) y desviación respecto de baseline (condición de política). Puede cambiar algo aprobado y no ser desviación; una desviación antigua persistente no aparecer como drift nueva.

Ejemplo:
| Servicio | Baseline | S1 | S2 |
|---|---|---|---|
| proxy | perímetro aprobado | perímetro aprobado | igual |
| api | interna | interna | publicación no aprobada |
| bd | interna | interna | sin observación |

Si API cambia, discrepancia documental vs baseline y deriva S1→S2. Si falta BD y el snapshot S2 no cubre VM2, «estado actual desconocido»; no retirado. Si baseline y S1/S2 muestran siempre condición incorrecta, no hay cambio pero hay desviación. Ambas métricas son necesarias. Una observación nueva en activo no cubierto antes no demuestra nuevo servicio; solo evidencia presente ahora.

## 2. Semántica de diferencias

Sea A y B mapas por clave de servicio (asset, namespace, servicio). Para b∈B no en A: nuevo observado solo si cobertura completa de ese asset en A; si no, previo desconocido. Para a∈A no en B: retiro observado solo si cobertura completa del asset en B; si no, actual desconocido. Común: comparar perfil; igual o cambiado. Retiro observado significa ausencia de entrada del perfil en snapshot completo; requiere otra evidencia para confirmar eliminación/fin de servicio.

[deriva.py](codigo/deriva.py) usa esta regla, valida revisiones e IDs compuestos y no fusiona por IP. Perfil es una cadena simbólica, no configuración real. El modelo asume clave con un solo perfil por servicio/namespace; una aplicación multiendpoint necesita clave por protocolo/interfaz/puerto/ruta. No interpreta si un cambio es inseguro. Las dos coberturas pueden variar y se declaran por snapshot. No se basa en recuento de filas.

## 3. Excepción temporal

Un servicio podría requerir exposición temporal por migración, obligación de negocio u otra condición autorizada. Una excepción debe registrar control y objeto exacto, razón, responsable, aprobación verificable, inicio/fin, mitigación, prueba, riesgo residual y revisión. No confundir registro documental con eficacia de control. Una vez vencida, no se renueva por omisión. Si objeto cambia de ID o nueva versión altera condiciones, revisar excepción. No cerrar desviación solo por excepción vigente; estado puede ser aceptado temporalmente, no corregido.

[metricas.py](codigo/metricas.py) estado_excepcion valida dueño, evidencia y corte con zona; vence de manera semiabierta (corte < vence). No autentica aprobador ni verifica mitigación, solo vigencia documental. No usa excepción para conceder acceso real.

## 4. Proceso de tratamiento

```mermaid
flowchart TD
 A[Snapshot y baseline] --> B[Comparar por ID y cobertura]
 B --> C{Diferencia respaldada}
 C -- Faltan datos --> D[Indeterminado, completar evidencia en alcance]
 C -- Sí --> E[Revisar si cambio autorizado]
 E --> F{Política y dueño}
 F -- Desviación --> G[Hallazgo y cambio aprobado]
 F -- Intención aprobada --> H[Actualizar baseline con historial]
 G --> I[Retest de control y funcionalidad]
 I --> J[Registrar nueva evidencia]
```

Un sistema de monitoreo de cambios podría generar alertas, pero una alerta no ejecuta remediación. Evita modificar firewall, container, ruta o cuenta hasta contar con autorización y plan. Retest compara misma propiedad, versión nueva, evidencia actual y casos base/negativos. Si queda desconocido, mantener abierto. Las plantillas del módulo 13 permiten documentar tratamiento, aquí añadimos [plantilla de deriva](plantillas/07-deriva.md) y excepción.

## 5. Control operativo

Ciclo recurrente: cambios autorizados alimentan baseline; inventario efectivo con corte definido; comparar; revisar discrepancias con responsable; corregir o aceptar; verificar y actualizar. Dejar huella de cada decisión. Un activo no identificado exige revisión de pertenencia, no prueba activa. Una política de auto-remediación debe diseñarse con controles adicionales, no incluida. El curso separa diagnóstico de operación, para evitar indisponibilidad de sistemas legítimos.

**Práctica:** [Laboratorio O](laboratorios/O-deriva.md). Genera diferencia, añade cobertura VM2 y compara ausencia/retirado observado. **Fuentes:** R192–R193, R206–R208. [Siguiente](17-metricas.md).
