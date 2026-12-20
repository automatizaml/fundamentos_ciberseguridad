# Lección 1.4 — Controles de seguridad y evidencias

[Anterior](03-activos-amenazas-riesgo.md) · [Inicio](README.md) · [Siguiente](05-marcos-y-gobernanza.md)

## 1. Del objetivo al control

Un requisito expresa qué debe cumplirse: «cada documento solo se entrega a sujetos autorizados». El control es la intervención que busca satisfacerlo. La evidencia es aquello que permite evaluar si el control existe y realmente funciona.

| Naturaleza | Ejemplo |
|---|---|
| Administrativa | Política con responsables de altas, cambios y bajas de cuentas |
| Técnica | Autorización por documento en el servidor |
| Física | Acceso restringido al recinto del equipo |

También clasificamos por propósito: preventivo (busca impedir), detectivo (observa y alerta), correctivo (reduce consecuencias o restaura), compensatorio (ofrece protección alternativa si no puede aplicar el control preferido). Un mismo control puede tener más de un propósito. Un registro protegido detecta y aporta evidencia para investigar; no necesariamente impide la operación registrada.

## 2. Mínimo privilegio y separación

El principio de mínimo privilegio consiste en conceder el conjunto de permisos necesario para la función, durante el tiempo necesario. No equivale a impedir todas las operaciones. Si la aplicación debe leer documentos, su identidad de servicio no debería poder administrar las cuentas del servidor salvo una justificación independiente.

La separación de funciones reduce la posibilidad de que una única persona o cuenta realice y apruebe toda operación crítica. Ejemplo: quien prepara una aplicación de nómina no debiera aprobar por sí solo el cierre y modificar a la vez el registro de auditoría.

Es útil modelar tres tipos de identidad para un portal:

| Identidad | Puede | No debería poder |
|---|---|---|
| Trabajador | Consultar documentos propios | Consultar documentos de otras personas |
| Servicio de aplicación | Leer datos requeridos por su función | Administrar el host o modificar la política de identidad |
| Administrador de seguridad | Gestionar configuración autorizada | Aprobar operaciones de negocio sin responsabilidad asignada |

Los permisos reales deben responder a requisitos y pruebas. Una lista de roles sirve de partida, no confirma que la configuración concuerde.

## 3. Defensa en profundidad y configuración segura por defecto

Una aplicación puede validar identidades, limitar accesos por recurso, segmentar el almacenamiento, registrar acciones y disponer de respaldo protegido. Cada capa pretende reducir un tipo de riesgo; ninguna permite ignorar las demás. Si una capa deja pasar una operación indebida, las siguientes pueden impedirla, detectarla o limitar su alcance, según diseño.

La configuración segura por defecto facilita que un sistema parta en un estado restrictivo y se amplíen permisos de forma explícita. Un servicio no utilizado no debe estar disponible sin necesidad y los cambios de configuración deben quedar documentados.

## 4. Diseño verificable: un contraejemplo

Supongamos que un portal usa un botón visible solo para administradores. El equipo concluye «la función ya está protegida». Esa conclusión confunde presentación y autorización. El navegador pertenece al usuario; el servidor debe comprobar la identidad y el permiso de cada operación sensible independientemente de cómo se originó la solicitud. Es posible que el control visual sea útil para la interfaz, pero no es el control de seguridad suficiente. No necesitamos probar servicios externos para comprender este defecto.

Diseña pruebas permitidas en un sistema ficticio:

1. Una cuenta con permiso sobre documento A obtiene A.
2. Una cuenta sin permiso no obtiene A.
3. Una solicitud sin identidad válida recibe la respuesta de rechazo prevista.
4. El registro registra la decisión con identificador de evento, sin revelar contenido del documento.
5. Repetimos las pruebas tras cambiar código o permisos.

Una prueba negativa debe distinguir «se rechazó correctamente» de «el servicio estaba caído». Incluye siempre una prueba positiva para verificar que el sistema funciona.

## 5. Evidencia y efectividad

La evidencia tiene entorno, fecha, autor o fuente, método y resultado. Una captura puede mostrar una pantalla de configuración; un registro de prueba muestra una operación observada. Ambos pueden ser útiles pero respaldan afirmaciones diferentes.

- **Diseño:** el control propuesto aborda el escenario.
- **Implementación:** existe configuración o código que implementa el control.
- **Operación:** el control funcionó en la prueba o período observado.
- **Límite:** qué quedó fuera de prueba y qué supuestos persisten.

Evita afirmar «seguridad 100 %». La seguridad es una evaluación limitada por alcance, supuestos y evidencia. Una comparación de hash válida solo muestra coincidencia según el algoritmo y valor de referencia, no ausencia de fallas en el sistema completo.

## 6. Ejercicio

Para el riesgo de pérdida de documentos, diseña un control preventivo, un detectivo y uno correctivo. Explica una falla que persiste incluso si cada uno está instalado. ¿Qué prueba realizarías para verificar recuperación, sin modificar los archivos originales?

**Fuentes:** [R02, R03 y R04](../../docs/referencias.md).
