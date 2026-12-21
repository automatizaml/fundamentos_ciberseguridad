# 18.09 — Contexto de tenant, variables transaccionales y pooling

[Índice](README.md) · [Laboratorio I](laboratorios/I-pool.md) · [Código](codigo/pool.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio I.

El servidor web no tiene necesariamente una conexión dedicada para cada usuario; usa un pool. Reutilizar conexiones reduce tiempo de apertura, pero el estado de sesión puede persistir entre peticiones: rol efectivo, search_path, prepared statements, temporales y variables. El peligro es atribuir a B el estado dejado por A. Un pool correcto delimita una transacción por unidad de trabajo, retorna conexiones limpias, verifica rollback ante error y descarta conexiones cuyo estado es incierto.

En el patrón de roles por tenant, la credencial o identidad efectiva debe impedir escoger otros tenants arbitrariamente. Es fuerte frente a consultas defectuosas de un rol dedicado, aunque masifica roles/pools y operación. Si el runtime que ejecuta SQL tiene permisos para asumir todos los roles, no protege contra SQL arbitrario del propio runtime. La selección de rol debe ocurrir en una frontera controlada, no ser una preferencia de la petición.

Alternativa habitual con un usuario de servicio: la aplicación autentica, autoriza y coloca un identificador como ajuste de transacción mediante set_config('app.tenant', valor, true). La política lee current_setting con missing_ok y trata tanto ausencia como cadena vacía como NULL. La comparación con tenant se vuelve desconocida si falta el contexto, por tanto no autoriza. Abrir BEGIN, establecer el contexto en esa conexión, ejecutar consultas y confirmar o deshacer. No usar SET persistente para atributo de petición. Con autocommit, el ajuste LOCAL puede desaparecer antes de la consulta siguiente, por lo que no hay que mezclar autocommit con ese patrón.

**Límite esencial:** un GUC personalizado no autentica al usuario y puede ser modificable por el propio rol. RLS con una variable compartida es defensa contra omisiones accidentales de predicado cuando la aplicación es confiable y no permite SQL arbitrario; no es una frontera independiente frente a una cuenta runtime comprometida. Separar controles y elegir la frontera según amenaza.

PgBouncer tiene modos de pooling por sesión, transacción y sentencia. En transaction pooling, el servidor físico puede cambiar entre transacciones; no confiar en SET a nivel sesión, temporales persistentes, locks de sesión o prepared statements sin comprobar compatibilidad y configuración de versiones. Contexto y consultas deben estar dentro de la misma transacción. Un pool de driver puede coexistir con PgBouncer, pero sumar límites sin calcular conexiones globales crea saturación. pool máximo por proceso × procesos × réplicas más workers, migraciones y administración.

En pool.py (modelo), A y B usan el mismo objeto en secuencia, no conexión PG. La limpieza se produce en finally tanto al salir normalmente como ante error. El SQL nativo preparado comprueba contexto transaccional en una sola conexión, después de COMMIT y después de ROLLBACK; no ejercita PgBouncer real. En pruebas de integración reales, repetir alternancia A/B sobre pool de tamaño uno, agregar error, cancelación y rollback; luego repetir con múltiples conexiones y concurrencia apropiada. Verificar estado, no sólo mensaje de éxito.

## Referencias

R304, R306, R307; consultar [fuentes primarias y versiones](../../docs/referencias.md).
