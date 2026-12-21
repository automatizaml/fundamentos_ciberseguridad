# Anexo A — Comandos realizados y salidas de aula

[Índice](../README.md)

CPython 3.12.16 desde raíz del módulo. Sólo fixtures, ASGI in-process y SQLite local. Los comandos de programas usan las dependencias indicadas en registro. Salida resumida donde extensa. No se publican credenciales. Los filtros pueden abarcar más de una clase y **no se suman** como métodos independientes.

| N.º | Comando | Resultado observado | Propósito |
|---:|---|---|---|
| 1 | `python3 -B codigo/identidad.py` | {'A': True, 'otro': True, 'baja': True, 'bot': 'servicio'} | demostración: identidad |
| 2 | `python3 -B -m unittest discover -s tests -k Identidad -v` | 5 métodos aprobados | regresión filtrada: identidad |
| 3 | `python3 -B codigo/politica.py` | {'leer_A': True, 'otro': False, 'firmado': False, 'scope': False, 'bot': False} | demostración: politica |
| 4 | `python3 -B -m unittest discover -s tests -k Politica -v` | 8 métodos aprobados | regresión filtrada: politica |
| 5 | `python3 -B codigo/api_aula.py` | {'estados': [401, 401, 200, 404, 404, 404, 404, 422, 413, 200, 200, 200, 403, 200, 200, 401], 'intacto': True, 'A': 'Informe A', 'B': 'Contrato B', 'rag_A': ['a1'], 'rag_B': ['b1'], 'cache': 'no-store', 'eventos': 14} | demostración: api_aula |
| 6 | `python3 -B -m unittest discover -s tests -k ASGI -v` | 8 métodos aprobados | regresión filtrada: api_aula |
| 7 | `python3 -B codigo/passwords.py` | {'valida': True, 'distinta': True, 'sales_distintas': True, 'bytes': 32} | demostración: passwords |
| 8 | `python3 -B -m unittest discover -s tests -k Password -v` | 6 métodos aprobados | regresión filtrada: passwords |
| 9 | `python3 -B codigo/cuotas.py` | {'A': [True, True, True, False], 'B': True, 'nueva': True} | demostración: cuotas |
| 10 | `python3 -B -m unittest discover -s tests -k Cuotas -v` | 3 métodos aprobados | regresión filtrada: cuotas |
| 11 | `python3 -B codigo/totp.py` | {'acepta': True, 'replay': False, 'siguiente': True} | demostración: totp |
| 12 | `python3 -B -m unittest discover -s tests -k TOTP -v` | 6 métodos aprobados | regresión filtrada: totp |
| 13 | `python3 -B codigo/recuperacion.py` | {'primero': True, 'repetido': False, 'desconocido': False} | demostración: recuperacion |
| 14 | `python3 -B -m unittest discover -s tests -k Recuperacion -v` | 4 métodos aprobados | regresión filtrada: recuperacion |
| 15 | `python3 -B codigo/passkey_modelo.py` | {'origen_distinto': False, 'valida': True, 'repetida': False} | demostración: passkey_modelo |
| 16 | `python3 -B -m unittest discover -s tests -k Passkey -v` | 4 métodos aprobados | regresión filtrada: passkey_modelo |
| 17 | `python3 -B codigo/sesion.py` | {'antiguo': None, 'nuevo': 'u1', 'idle': None} | demostración: sesion |
| 18 | `python3 -B -m unittest discover -s tests -k Sesion -v` | 8 métodos aprobados | regresión filtrada: sesion |
| 19 | `python3 -B codigo/stepup.py` | {'leer': True, 'firma_fresca': True, 'firma_antigua': False, 'baja': False} | demostración: stepup |
| 20 | `python3 -B -m unittest discover -s tests -k StepUp -v` | 6 métodos aprobados | regresión filtrada: stepup |
| 21 | `python3 -B codigo/identidad_federada.py` | {'primero': 'u1', 'segundo': 'u2', 'cruce': None, 'baja': None} | demostración: identidad_federada |
| 22 | `python3 -B -m unittest discover -s tests -k Federacion -v` | 4 métodos aprobados | regresión filtrada: identidad_federada |
| 23 | `python3 -B codigo/scopes.py` | {'concedidos': ['doc:read'], 'leer': True, 'editar': False} | demostración: scopes |
| 24 | `python3 -B -m unittest discover -s tests -k Scopes -v` | 4 métodos aprobados | regresión filtrada: scopes |
| 25 | `python3 -B codigo/pkce.py` | {'challenge_len': 43, 'verifier': True, 'otro': False, 'estado': False, 'permitido': True, 'replay': False} | demostración: pkce |
| 26 | `python3 -B -m unittest discover -s tests -k PKCE -v` | 9 métodos aprobados | regresión filtrada: pkce |
| 27 | `python3 -B codigo/codigo_oauth.py` | {'cliente_erroneo': False, 'canje': True, 'replay': False} | demostración: codigo_oauth |
| 28 | `python3 -B -m unittest discover -s tests -k Codigo -v` | 5 métodos aprobados | regresión filtrada: codigo_oauth |
| 29 | `python3 -B codigo/oidc.py` | {'id_valido': True, 'nonce_otro': True, 'access_no_id': True} | demostración: oidc |
| 30 | `python3 -B -m unittest discover -s tests -k OIDC -v` | 7 métodos aprobados | regresión filtrada: oidc |
| 31 | `python3 -B codigo/jwks.py` | {'solapamiento': [True, True], 'retirado': True, 'nuevo': True} | demostración: jwks |
| 32 | `python3 -B -m unittest discover -s tests -k JWKS -v` | 4 métodos aprobados | regresión filtrada: jwks |
| 33 | `python3 -B codigo/jwt_seguro.py` | {'valido': True, 'audiencia_otra': True, 'clave_desconocida': True, 'formato': True} | demostración: jwt_seguro |
| 34 | `python3 -B -m unittest discover -s tests -k JWT -v` | 15 métodos aprobados | regresión filtrada: jwt_seguro |
| 35 | `python3 -B codigo/introspeccion.py` | {'valida': {'active': True, 'sub': 'u1', 'aud': 'portal-api', 'client_id': 'portal', 'exp': 100}, 'otro': {'active': False}, 'expirada': {'active': False}, 'sin_auth': {'active': False}} | demostración: introspeccion |
| 36 | `python3 -B -m unittest discover -s tests -k Introspeccion -v` | 5 métodos aprobados | regresión filtrada: introspeccion |
| 37 | `python3 -B codigo/refresh.py` | {'cliente': 'INVALIDO', 'rotar': 'ROTADO', 'reuso': 'REUSO', 'familia': 'INVALIDO', 'filas': 2} | demostración: refresh |
| 38 | `python3 -B -m unittest discover -s tests -k Refresh -v` | 8 métodos aprobados | regresión filtrada: refresh |
| 39 | `python3 -B codigo/bff.py` | {'correcto': True, 'sin_csrf': False, 'origen': False, 'version': False} | demostración: bff |
| 40 | `python3 -B -m unittest discover -s tests -k BFF -v` | 4 métodos aprobados | regresión filtrada: bff |
| 41 | `python3 -B codigo/sender_modelo.py` | {'otra_clave': False, 'valida': True, 'replay': False} | demostración: sender_modelo |
| 42 | `python3 -B -m unittest discover -s tests -k Sender -v` | 3 métodos aprobados | regresión filtrada: sender_modelo |
| 43 | `python3 -B codigo/api_keys.py` | {'valido': True, 'otro_tenant': False, 'editar': False, 'revocada': False} | demostración: api_keys |
| 44 | `python3 -B -m unittest discover -s tests -k APIKey -v` | 5 métodos aprobados | regresión filtrada: api_keys |
| 45 | `python3 -B codigo/delegacion.py` | {'scope': ['rag:read'], 'exp': 100, 'actor': 'retriever', 'otro_tenant': True} | demostración: delegacion |
| 46 | `python3 -B -m unittest discover -s tests -k Delegacion -v` | 4 métodos aprobados | regresión filtrada: delegacion |
| 47 | `python3 -B codigo/webhook.py` | {'alterado': False, 'valido': True, 'repetido': False, 'vencido': False} | demostración: webhook |
| 48 | `python3 -B -m unittest discover -s tests -k Webhook -v` | 5 métodos aprobados | regresión filtrada: webhook |
| 49 | `python3 -B codigo/idempotencia.py` | {'primero': ('CREADO', 1), 'repetido': ('REPETIDO', 1), 'conflicto': ('CONFLICTO', None), 'efectos': 1} | demostración: idempotencia |
| 50 | `python3 -B -m unittest discover -s tests -k Idempotencia -v` | 5 métodos aprobados | regresión filtrada: idempotencia |
| 51 | `python3 -B codigo/provision.py` | {'inicial': True, 'token_obsoleto': False, 'nuevo': True, 'baja': False} | demostración: provision |
| 52 | `python3 -B -m unittest discover -s tests -k Provision -v` | 4 métodos aprobados | regresión filtrada: provision |
| 53 | `python3 -B codigo/rag_acl.py` | {'A': ['a1'], 'B': ['b1'], 'otro': [], 'vieja_version': []} | demostración: rag_acl |
| 54 | `python3 -B -m unittest discover -s tests -k RAG -v` | 6 métodos aprobados | regresión filtrada: rag_acl |
| 55 | `python3 -B codigo/rag_cache.py` | {'estable': True, 'otro_tenant': True, 'otro_sujeto': True, 'revocacion': True} | demostración: rag_cache |
| 56 | `python3 -B -m unittest discover -s tests -k Cache -v` | 4 métodos aprobados | regresión filtrada: rag_cache |
| 57 | `python3 -B codigo/herramientas.py` | {'lee': 'PERMITIDO_LECTURA', 'otro': 'DENEGADO', 'extra': 'ESQUEMA', 'mutacion': 'HERRAMIENTA'} | demostración: herramientas |
| 58 | `python3 -B -m unittest discover -s tests -k Herramienta -v` | 4 métodos aprobados | regresión filtrada: herramientas |
| 59 | `python3 -B codigo/aprobacion.py` | {'argumentos': False, 'aprobado': True, 'repetido': False} | demostración: aprobacion |
| 60 | `python3 -B -m unittest discover -s tests -k Aprobacion -v` | 12 métodos aprobados | regresión filtrada: aprobacion |
| 61 | `python3 -B codigo/limites_agente.py` | {'ok': True, 'exceso': False, 'negativo': False, 'restante': [2, 924, 7]} | demostración: limites_agente |
| 62 | `python3 -B -m unittest discover -s tests -k Presupuesto -v` | 4 métodos aprobados | regresión filtrada: limites_agente |
| 63 | `python3 -B codigo/auditoria.py` | {'evento': {'accion': 'rag', 'resultado': 'DENEGADO', 'actor': 'u1', 'tenant': 'A', 'correlacion': 7, 'politica': 1}, 'campo_no_confiable': None} | demostración: auditoria |
| 64 | `python3 -B -m unittest discover -s tests -k Auditoria -v` | 3 métodos aprobados | regresión filtrada: auditoria |
| 65 | `python3 -B codigo/integrador.py` | {'controles': {'identidad': 'PASA_LOCAL', 'password': 'PASA_LOCAL', 'cuotas': 'PASA_LOCAL', 'totp': 'PASA_LOCAL', 'recuperacion': 'PASA_LOCAL', 'firma_modelo': 'PASA_LOCAL', 'sesion': 'PASA_LOCAL', 'stepup_modelo': 'PASA_LOCAL', 'pkce'… | demostración: integrador |
| 66 | `python3 -B -m unittest discover -s tests -k Integrador -v` | 4 métodos aprobados | regresión filtrada: integrador |
| 67 | `python3 -B codigo/concurrencia_refresh.py` | {'estados': ['REUSO', 'ROTADO'], 'familia_revocada': True, 'sucesor': 'INVALIDO', 'tokens': 2} | demostración: concurrencia_refresh |
| 68 | `python3 -B -m unittest discover -s tests -k Concurrencia -v` | 4 métodos aprobados | regresión filtrada: concurrencia_refresh |
| 69 | `python3 -B codigo/autoridad_sqlite.py` | {'otro': False, 'firmado': False, 'permitido': True, 'version_antigua': False, 'baja': False, 'docs': [['A', 1, 2, 'A-v2'], ['A', 2, 1, 'A-final'], ['B', 1, 1, 'B-v1']]} | demostración: autoridad_sqlite |
| 70 | `python3 -B -m unittest discover -s tests -k AutoridadDB -v` | 7 métodos aprobados | regresión filtrada: autoridad_sqlite |
| 71 | `python3 -B codigo/aprobacion_sqlite.py` | {'cambio': False, 'version': False, 'sin_permiso': False, 'bien': True, 'repetida': False, 'efectos': 1} | demostración: aprobacion_sqlite |
| 72 | `python3 -B -m unittest discover -s tests -k AprobacionDB -v` | 7 métodos aprobados | regresión filtrada: aprobacion_sqlite |
