# Laboratorio 33 — Gate 26/38 y expediente

[Índice](../README.md) · Lecciones: [43](../43-gate.md) · [48](../48-arquitectura-operacional.md) · [54](../54-verificacion-arquitectura.md) · [Programa](../codigo/integrador.py) · [Suite](../tests/test_modulo20.py)

## Objetivo y entorno

Identificar el invariante de gate 26/38 y expediente, observar un resultado positivo y uno negativo y explicar qué componente se ejecutó realmente. Ejecutar desde la raíz del módulo con CPython 3.12.16; los ejemplos RSA/ECDSA dependen de cryptography y PyJWT (cuando aplica); API y gate requieren además FastAPI y HTTPX. Todos los datos son de aula, sin red, sin credenciales reales. No levantar servicios ni apuntar a infraestructura del usuario.

## Lectura guiada

Demo ejecuta criterios de todos los programas clave y etiqueta 12 pendientes. Lee el programa antes de ejecutarlo. Identifica dato controlado por cliente frente a contexto de autoridad; cuando se trata de cálculo/estado local, identifica entrada, estado antes y salida. Marca qué campo selecciona sujeto/tenant/acción, si corresponde, y qué decisión se toma antes de cambiar estado. En programas de criptografía distingue generación efímera, biblioteca, perfil y validación. No confundir un estado de fixture con un protocolo desplegado.

## Ejecutar y comparar

~~~bash
python3 -B codigo/integrador.py
~~~

Resultado realmente observado:

~~~text
{'controles': {'identidad': 'PASA_LOCAL', 'password': 'PASA_LOCAL', 'cuotas': 'PASA_LOCAL', 'totp': 'PASA_LOCAL', 'recuperacion': 'PASA_LOCAL', 'firma_modelo': 'PASA_LOCAL', 'sesion': 'PASA_LOCAL', 'stepup_modelo': 'PASA_LOCAL', 'pkce': 'PASA_LOCAL', 'codigo_modelo': 'PASA_LOCAL', 'jwt': 'PASA_LOCAL', 'oidc_modelo': 'PASA_LOCAL', 'key_lifecycle': 'PASA_LOCAL', 'refresh_sqlite': 'PASA_LOCAL', 'api_key_modelo': 'PASA_LOCAL', 'politica': 'PASA_LOCAL', 'delegacion': 'PASA_LOCAL', 'webhook': 'PASA_LOCAL', 'rag_acl': 'PASA_LOCAL', 'rag_cache': 'PASA_LOCAL', 'herramientas': 'PASA_LOCAL', 'aprobacion': 'PASA_LOCAL', 'refresh_concurrente': 'PASA_LOCAL', 'autz_transaccion': 'PASA_LOCAL', 'aprobacion_transaccion': 'PASA_LOCAL', 'asgi': 'PASA_LOCAL', 'idp_oidc': 'NO_EJECUTADO', 'browser_bff': 'NO_EJECUTADO', 'webauthn_real': 'NO_EJECUTADO', 'mfa_provision_real': 'NO_EJECUTADO', 'sender_binding_real': 'NO_EJECUTADO', 'redis_concurrencia': 'NO_EJECUTADO', 'postgres_rls': 'NO_EJECUTADO', 'vector_store': 'NO_EJECUTADO', 'llm_real': 'NO_EJECUTADO', 'egreso_mcp': 'NO_EJECUTADO', 'kms_rotacion': 'NO_EJECUTADO', 'observabilidad_staging': 'NO_EJECUTADO'}, 'locales': 26, 'total': 38, 'gate': 'PENDIENTE'}
~~~

El resultado usa datos ficticios; los secretos aleatorios no forman parte de la salida. Compara cada campo con la lectura guiada, interpreta diferencia entre permiso/denegación y efecto. En caso de discrepancia revisa intérprete, dependencias, revisión de archivo y valor del parámetro. No desactives comprobaciones para obtener un resultado positivo.

## Caso dirigido y modificación

Identifica seis pendientes críticos para cada proyecto; no marcar supuestos como PASA.

Escribe primero expectativa explícita, después cambia sólo el dato de aula en copia local o añade un test nuevo. Registra el valor observado y explica qué condición causó la decisión. En caso de mutación, verifica estado anterior y posterior. Devuelve la copia a revisión original antes de repetir suite. No introducir credenciales, direcciones ni recursos de producción.

## Regresión ejecutada

~~~bash
python3 -B -m unittest discover -s tests -k Integrador -v
~~~

Resultado observado: 4 métodos de prueba de la selección aprobados; algunas clases comparten filtros de nombre, no se suman como pruebas independientes.

## Evidencia y criterio de aprobación

- Resultado positivo conforme al contrato y al menos un negativo sin efecto no autorizado.
- Explicación de los datos de autoridad y límite del programa.
- Evidencia redactada: comando, revisión, versión, resultado esperado/observado, límites. No registrar raw, key, token, password, código de recuperación, semilla ni contenido real.
- Recuperación: terminar el proceso, eliminar copias temporales propias (los programas temporales se autocontienen), restaurar el cambio de aula. Ningún código requiere infraestructura externa.
