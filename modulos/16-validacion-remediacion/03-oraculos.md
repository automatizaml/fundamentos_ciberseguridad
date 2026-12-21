# 16.03 — Contratos, oráculos y prueba de efectos laterales

[Índice](README.md) · [Laboratorio B](laboratorios/B-contratos.md)

**Objetivo:** convertir requisitos en aserciones independientes sobre respuesta, estado y auditoría.

Un oráculo es el mecanismo que decide si una observación satisface la propiedad. La ejecución y el oráculo deben ser conceptualmente separables: uno observa los datos, el otro establece qué debe ocurrir. El código de producción no debería definir por sí mismo los valores esperados del test. Un oráculo circular simplemente confirma que la implementación coincide consigo misma.

Para un caso de denegación de lectura definimos:

```text
contrato: estado 404, delta_documentos 0,
          delta_eventos 1, campos_respuesta = {error}
observación: estado 404, delta_documentos 1,
             delta_eventos 1, campos_respuesta = {error}
dictamen: FALLA (delta_documentos)
```

Los deltas se calculan comparando dos estados explícitos, no el campo "success" que entrega la aplicación. En el integrador se comprueba además cuál fila cambió, qué valores quedaron y qué contenido se devolvió. El número de filas por sí solo puede ocultar una sustitución errónea: una operación que cambia exactamente una fila podría haber cambiado la del tenant incorrecto. También se comprueba el evento de actor, tenant, operación, resultado y versión.

## Tres tipos de aserciones

1. Postcondición de respuesta: estructura y valores exactos. Un estado sin esquema es insuficiente; el objeto de error podría incluir datos que no deberían entregarse.
2. Invariante de estado: propiedades que se mantienen antes/después, como la igualdad lógica de filas del otro tenant.
3. Efecto de auditoría: registro esperado y ausencia de campos excluidos. Un log sin resultado o versión limita la correlación posterior.

Una aplicación de producción suele tener múltiples subsistemas: base de datos, cola, caché, correo, almacenamiento, etc. Un oráculo que mira solo una tabla no demuestra ausencia de efectos en las demás. El modelo aquí observa documentos y eventos SQLite en una misma conexión, por lo que su alcance es explícito.

## Prueba positiva, negativa y ausencia de evidencia

La prueba de autorización de un lector necesita un documento aprobado que puede leer; si siempre devuelve error, el negativo aislado parecería exitoso aunque no funcione ninguna lectura. Para probar efecto de una transición, se comprueba la versión anterior y nueva. Un 200 sin incremento de versión esperado no pasa. Para una observación ausente, `evaluar` devuelve NO_EJECUTADO, no FALLA ni PASA; ambas etiquetas requieren observación válida.

Los códigos 400, 404, 409 y 503 de aula se inspiran en semántica HTTP pero son números devueltos por una función local. El curso no los presenta como un servidor HTTP probado (R265). Si se agrega un adaptador HTTP en un futuro proyecto, deberá comprobar formato, autenticación, caché, encabezados, tiempo, transporte y errores reales separadamente.

**Ejercicio:** modifica exclusivamente una observación sintética para incumplir simultáneamente cambios y campos. Predice el listado de fallos de contratos.py; luego prueba. No modificar el contrato esperado para que pase.

Referencias: R256, R257, R260, R265.
