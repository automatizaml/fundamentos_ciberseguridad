# Laboratorio 04 — rotacion

[Índice](../README.md) · [Código](../codigo/rotacion.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [05](../05-journald.md), [08](../08-archivos.md), [17](../17-docker.md), [31](../31-alloy.md).

## Comprender el programa

rename cambia path, no descriptor; nuevo archivo obtiene otro inode; contexto temporal limpia todo.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/rotacion.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Rotacion -q
~~~

Salida observada:

~~~text
{'primero': 'evt-1', 'viejo': 'evt-2', 'nuevo': 'evt-3', 'inode_viejo': True, 'inode_nuevo': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
~~~

## Variación propia

Explica qué lee un tail por nombre frente a descriptor y por qué reapertura importa.

Métodos ejecutados: test_first, test_old_fd, test_new, test_inode, test_inode_new. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
