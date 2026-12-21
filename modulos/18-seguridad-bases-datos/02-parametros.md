# 18.02 — Inyección SQL: límites entre gramática y valores

[Índice](README.md) · [Laboratorio B](laboratorios/B-parametros.md) · [Código](codigo/parametros.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio B.

## Modelo de la vulnerabilidad

Si un programa concatena datos de usuario con la estructura de una consulta, el parser puede interpretar partes de los datos como sintaxis. El problema no es la presencia de una comilla en sí misma; una persona puede tener una comilla en su apellido. Tampoco puede resolverse reemplazando manualmente caracteres. El método robusto separa el texto SQL fijo de sus valores, mediante la API del driver. La validación de tipo, longitud, rango y finalidad es una defensa complementaria; no reemplaza el enlace de parámetros.

La frontera existe en varios orígenes: HTTP, webhooks, archivos CSV, importación de datos, job de cola, campos persistidos, configuración y salida de un modelo de IA. Una inyección de segundo orden sucede conceptualmente cuando un valor almacenado como dato se recupera posteriormente y otra función lo trata como instrucciones. Por eso hay que revisar los *sinks* que ejecutan SQL a lo largo de todo el ciclo, no sólo el formulario original. Evitar enseñar o automatizar explotación: aquí interesa probar el contrato defensivo con valores legítimos difíciles.

### Taxonomía para evaluación defensiva

| Familia | Qué cambia o se observa | Control que se verifica |
|---|---|---|
| Alteración de gramática | La estructura prevista deja de ser fija | Parámetros para datos y composición cerrada |
| Errores del motor | Mensajes contienen detalles indebidos | Traducción de errores y registro seguro |
| Diferencias de respuestas o tiempos | Se infiere información mediante observaciones repetidas | Autorización, salida homogénea, cuotas y minimización |
| Múltiples instrucciones | Se amplía el conjunto de operaciones | API de ejecución acotada y privilegios |
| Segundo orden | Datos persistidos alcanzan un sink posterior | Trazabilidad hacia todos los consumidores |

Una prueba seria distingue entradas inválidas de entradas válidas que contienen puntuación. No basta con que todas se rechacen, porque un sistema empresarial debe admitir nombres reales. El fixture O'Reilly y Cía permite comprobar exactamente que la consulta produce la fila correcta y que B no la recibe. Una respuesta vacía por ámbito incorrecto no es evidencia de RLS real: SQLite sólo ejecuta el predicado suministrado.

### Comparación de interfaces

```python
# sqlite3: delimitadores qmark, valores separados
cursor.execute("SELECT id FROM documento WHERE tenant=? AND titulo=?",
               (tenant_autorizado, titulo))
# psycopg 3 (ejemplo de API; no ejecutado aquí):
cursor.execute("SELECT id FROM app.documento WHERE tenant=%s AND titulo=%s",
               (tenant_autorizado, titulo))
```

No aplicar comillas adicionales al marcador; el driver conoce su representación. Un único argumento exige una tupla de un elemento, por ejemplo (titulo,). No usar operadores de formato Python para interpolar el marcador. En PostgreSQL, tipos como UUID, fecha, decimal y binario se adaptan mediante el driver; usar tipos adecuados, no convertir todo en texto. NULL significa desconocido en SQL: una comparación con NULL no es verdadera; diseñar explícitamente el caso nulo. Una sentencia fija que selecciona todas las filas sigue siendo insegura si no existe autorización por recurso. Una prueba de parametrización no certifica confidencialidad.

**Practica:** busca un título apostrofado, verifica longitud y ámbito, y confirma cinco filas intactas. Revisa en tu código cada uso de execute, executemany, SQL textual, funciones de query builder, filtros de reportes y accesos indirectos desde jobs.

## Referencias

R293, R296, R297; consultar [fuentes primarias y versiones](../../docs/referencias.md).
