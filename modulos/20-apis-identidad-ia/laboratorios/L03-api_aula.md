# Laboratorio 03 — FastAPI ASGI: credencial y recurso

[Índice](../README.md) · Lecciones: [03](../03-contratos-api.md) · [27](../27-recurso-propiedad.md) · [42](../42-asgi.md) · [52](../52-api-inventario.md) · [Programa](../codigo/api_aula.py) · [Suite](../tests/test_modulo20.py)

## Objetivo y entorno

Identificar el invariante de fastapi asgi: credencial y recurso, observar un resultado positivo y uno negativo y explicar qué componente se ejecutó realmente. Ejecutar desde la raíz del módulo con CPython 3.12.16; los ejemplos RSA/ECDSA dependen de cryptography y PyJWT (cuando aplica); API y gate requieren además FastAPI y HTTPX. Todos los datos son de aula, sin red, sin credenciales reales. No levantar servicios ni apuntar a infraestructura del usuario.

## Lectura guiada

Auth valida token y principal; permiso evalúa política; body limita y rechaza campos; demostrar recorre 16 peticiones. Lee el programa antes de ejecutarlo. Identifica dato controlado por cliente frente a contexto de autoridad; cuando se trata de cálculo/estado local, identifica entrada, estado antes y salida. Marca qué campo selecciona sujeto/tenant/acción, si corresponde, y qué decisión se toma antes de cambiar estado. En programas de criptografía distingue generación efímera, biblioteca, perfil y validación. No confundir un estado de fixture con un protocolo desplegado.

## Ejecutar y comparar

~~~bash
python3 -B codigo/api_aula.py
~~~

Resultado realmente observado:

~~~text
{'estados': [401, 401, 200, 404, 404, 404, 404, 422, 413, 200, 200, 200, 403, 200, 200, 401], 'intacto': True, 'A': 'Informe A', 'B': 'Contrato B', 'rag_A': ['a1'], 'rag_B': ['b1'], 'cache': 'no-store', 'eventos': 14}
~~~

El resultado usa datos ficticios; los secretos aleatorios no forman parte de la salida. Compara cada campo con la lectura guiada, interpreta diferencia entre permiso/denegación y efecto. En caso de discrepancia revisa intérprete, dependencias, revisión de archivo y valor del parámetro. No desactives comprobaciones para obtener un resultado positivo.

## Caso dirigido y modificación

Compara snapshots A/B tras denegación y luego permiso. Añade un test de PATCH con sólo doc:read usando ASGITransport, sin arrancar un servidor.

Escribe primero expectativa explícita, después cambia sólo el dato de aula en copia local o añade un test nuevo. Registra el valor observado y explica qué condición causó la decisión. En caso de mutación, verifica estado anterior y posterior. Devuelve la copia a revisión original antes de repetir suite. No introducir credenciales, direcciones ni recursos de producción.

## Regresión ejecutada

~~~bash
python3 -B -m unittest discover -s tests -k ASGI -v
~~~

Resultado observado: 8 métodos de prueba de la selección aprobados; algunas clases comparten filtros de nombre, no se suman como pruebas independientes.

## Evidencia y criterio de aprobación

- Resultado positivo conforme al contrato y al menos un negativo sin efecto no autorizado.
- Explicación de los datos de autoridad y límite del programa.
- Evidencia redactada: comando, revisión, versión, resultado esperado/observado, límites. No registrar raw, key, token, password, código de recuperación, semilla ni contenido real.
- Recuperación: terminar el proceso, eliminar copias temporales propias (los programas temporales se autocontienen), restaurar el cambio de aula. Ningún código requiere infraestructura externa.
