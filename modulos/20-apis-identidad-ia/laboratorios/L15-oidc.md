# Laboratorio 15 — ID token y nonce

[Índice](../README.md) · Lecciones: [15](../15-oidc.md) · [Programa](../codigo/oidc.py) · [Suite](../tests/test_modulo20.py)

## Objetivo y entorno

Identificar el invariante de id token y nonce, observar un resultado positivo y uno negativo y explicar qué componente se ejecutó realmente. Ejecutar desde la raíz del módulo con CPython 3.12.16; los ejemplos RSA/ECDSA dependen de cryptography y PyJWT (cuando aplica); API y gate requieren además FastAPI y HTTPX. Todos los datos son de aula, sin red, sin credenciales reales. No levantar servicios ni apuntar a infraestructura del usuario.

## Lectura guiada

Emitir_id firma RSA; validar_id verifica perfil, nonce y tiempos. Lee el programa antes de ejecutarlo. Identifica dato controlado por cliente frente a contexto de autoridad; cuando se trata de cálculo/estado local, identifica entrada, estado antes y salida. Marca qué campo selecciona sujeto/tenant/acción, si corresponde, y qué decisión se toma antes de cambiar estado. En programas de criptografía distingue generación efímera, biblioteca, perfil y validación. No confundir un estado de fixture con un protocolo desplegado.

## Ejecutar y comparar

~~~bash
python3 -B codigo/oidc.py
~~~

Resultado realmente observado:

~~~text
{'id_valido': True, 'nonce_otro': True, 'access_no_id': True}
~~~

El resultado usa datos ficticios; los secretos aleatorios no forman parte de la salida. Compara cada campo con la lectura guiada, interpreta diferencia entre permiso/denegación y efecto. En caso de discrepancia revisa intérprete, dependencias, revisión de archivo y valor del parámetro. No desactives comprobaciones para obtener un resultado positivo.

## Caso dirigido y modificación

Verifica tipo access no ID, issuer/aud y auth_time incoherente. No imprimir token.

Escribe primero expectativa explícita, después cambia sólo el dato de aula en copia local o añade un test nuevo. Registra el valor observado y explica qué condición causó la decisión. En caso de mutación, verifica estado anterior y posterior. Devuelve la copia a revisión original antes de repetir suite. No introducir credenciales, direcciones ni recursos de producción.

## Regresión ejecutada

~~~bash
python3 -B -m unittest discover -s tests -k OIDC -v
~~~

Resultado observado: 7 métodos de prueba de la selección aprobados; algunas clases comparten filtros de nombre, no se suman como pruebas independientes.

## Evidencia y criterio de aprobación

- Resultado positivo conforme al contrato y al menos un negativo sin efecto no autorizado.
- Explicación de los datos de autoridad y límite del programa.
- Evidencia redactada: comando, revisión, versión, resultado esperado/observado, límites. No registrar raw, key, token, password, código de recuperación, semilla ni contenido real.
- Recuperación: terminar el proceso, eliminar copias temporales propias (los programas temporales se autocontienen), restaurar el cambio de aula. Ningún código requiere infraestructura externa.
