# Laboratorio 13 — PKCE S256, state y nonce

[Índice](../README.md) · Lecciones: [13](../13-pkce.md) · [44](../44-device-flow.md) · [Programa](../codigo/pkce.py) · [Suite](../tests/test_modulo20.py)

## Objetivo y entorno

Identificar el invariante de pkce s256, state y nonce, observar un resultado positivo y uno negativo y explicar qué componente se ejecutó realmente. Ejecutar desde la raíz del módulo con CPython 3.12.16; los ejemplos RSA/ECDSA dependen de cryptography y PyJWT (cuando aplica); API y gate requieren además FastAPI y HTTPX. Todos los datos son de aula, sin red, sin credenciales reales. No levantar servicios ni apuntar a infraestructura del usuario.

## Lectura guiada

S256 computa hash base64url; Flujo genera secretos y consume state. Lee el programa antes de ejecutarlo. Identifica dato controlado por cliente frente a contexto de autoridad; cuando se trata de cálculo/estado local, identifica entrada, estado antes y salida. Marca qué campo selecciona sujeto/tenant/acción, si corresponde, y qué decisión se toma antes de cambiar estado. En programas de criptografía distingue generación efímera, biblioteca, perfil y validación. No confundir un estado de fixture con un protocolo desplegado.

## Ejecutar y comparar

~~~bash
python3 -B codigo/pkce.py
~~~

Resultado realmente observado:

~~~text
{'challenge_len': 43, 'verifier': True, 'otro': False, 'estado': False, 'permitido': True, 'replay': False}
~~~

El resultado usa datos ficticios; los secretos aleatorios no forman parte de la salida. Compara cada campo con la lectura guiada, interpreta diferencia entre permiso/denegación y efecto. En caso de discrepancia revisa intérprete, dependencias, revisión de archivo y valor del parámetro. No desactives comprobaciones para obtener un resultado positivo.

## Caso dirigido y modificación

Ejecuta vector público, verifier distinto y otro issuer. No reutilices secretos ni conectes IdP.

Escribe primero expectativa explícita, después cambia sólo el dato de aula en copia local o añade un test nuevo. Registra el valor observado y explica qué condición causó la decisión. En caso de mutación, verifica estado anterior y posterior. Devuelve la copia a revisión original antes de repetir suite. No introducir credenciales, direcciones ni recursos de producción.

## Regresión ejecutada

~~~bash
python3 -B -m unittest discover -s tests -k PKCE -v
~~~

Resultado observado: 9 métodos de prueba de la selección aprobados; algunas clases comparten filtros de nombre, no se suman como pruebas independientes.

## Evidencia y criterio de aprobación

- Resultado positivo conforme al contrato y al menos un negativo sin efecto no autorizado.
- Explicación de los datos de autoridad y límite del programa.
- Evidencia redactada: comando, revisión, versión, resultado esperado/observado, límites. No registrar raw, key, token, password, código de recuperación, semilla ni contenido real.
- Recuperación: terminar el proceso, eliminar copias temporales propias (los programas temporales se autocontienen), restaurar el cambio de aula. Ningún código requiere infraestructura externa.
